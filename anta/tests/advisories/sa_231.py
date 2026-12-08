# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""ANTA test for Arista Security Advisory 231."""

from __future__ import annotations

from datetime import date
from typing import ClassVar

from anta._advisory.base import _PREVIEW_WARNING, _AntaAdvisoryTest
from anta._advisory.eos_versions import VersionRule
from anta._advisory.facts.eos import EosVersionFact
from anta._advisory.facts.http import HttpServerServicesFact, HttpsTls13Fact
from anta._advisory.facts.models import Fact, FactProblemKind, FactsBase, FeatureState, MitigationState, UnavailableFact, fact_field, facts_dataclass
from anta._advisory.facts.software import SA231HotfixFact
from anta._advisory.findings.assessment import assess_eos_scope
from anta._advisory.findings.models import (
    AffectedEosRelease,
    AffectedResult,
    ErrorResult,
    MitigatedCondition,
    MitigatedResult,
    NotAffectedResult,
    VulnerabilityResult,
)
from anta._advisory.findings.projection import project_vulnerability_result
from anta._advisory.models import _AdvisoryMetadata, _AdvisoryVulnerability, _AdvisoryVulnerabilitySeverity
from anta._advisory.optional_commands import OptionalCommandsMixin
from anta._advisory.remediation import AnyOf, FixedRelease, OperationalAction, RemediationPlan, software_version_action, software_version_plan
from anta.decorators import preview_test_class

# ADR-0003: no fixed release has been published; preserve the introduction boundaries.
HTTP2_AFFECTED_VERSIONS = (
    VersionRule(major=4, minor=33, patch_gte=2),
    VersionRule(major=4, minor_gte=34, minor_lte=37),
)
TLS_AFFECTED_VERSIONS = (VersionRule(major=4, minor_gte=32, minor_lte=37),)
FIXED_RELEASES: tuple[FixedRelease, ...] = ()
HTTP2_FIXED_RELEASES = FIXED_RELEASES
TLS_FIXED_RELEASES = FIXED_RELEASES

# Unlike affected-software scope, SWIX applicability is bounded. Intersect the SA
# maxima with manifest.yaml (notably 4.33.{3-11}, rather than the SA's 4.33.2).
HOTFIX_VERSION_MATRIX = (
    VersionRule(major=4, minor=33, patch_gte=3, patch_lt=11),
    VersionRule(major=4, minor=33, patch_eq=11, hotfix_lte=2),
    VersionRule(major=4, minor=34, patch_lt=9),
    VersionRule(major=4, minor=34, patch_eq=9, hotfix_lte=2),
    VersionRule(major=4, minor=35, patch_lt=7),
    VersionRule(major=4, minor=35, patch_eq=7, hotfix_lte=2),
    VersionRule(major=4, minor=36, patch_lt=3),
    VersionRule(major=4, minor=36, patch_eq=3, hotfix_lte=2),
    VersionRule(major=4, minor=37, patch_eq=0, hotfix_eq=0),
)

ADVISORY = _AdvisoryMetadata(
    sa_number="0231",
    last_updated=date(2026, 12, 3),
    title="Security Advisory 0231",
    vulnerabilities=(
        _AdvisoryVulnerability(
            id="CVE-2026-123007",
            severity=_AdvisoryVulnerabilitySeverity.HIGH,
            description="An nginx HTTP/2 flow-control overflow may cause denial of service or remote code execution.",
        ),
        _AdvisoryVulnerability(
            id="CVE-2026-123633",
            severity=_AdvisoryVulnerabilitySeverity.HIGH,
            description="An nginx HTTP/2 use-after-free may cause denial of service or remote code execution.",
        ),
        _AdvisoryVulnerability(
            id="CVE-2026-118899",
            severity=_AdvisoryVulnerabilitySeverity.HIGH,
            description="A crafted TLS connection may cause an nginx worker to enter an infinite loop.",
        ),
    ),
    url="https://www.arista.com/en/support/advisories-notices/security-advisory/25277-security-advisory-0231",
    description="nginx HTTP/2 and TLS vulnerabilities affect EOS management HTTP services.",
)


def _assess_sa231_issue(
    vulnerability_id: str,
    affected_versions: tuple[VersionRule, ...],
    version: Fact[EosVersionFact],
    exposure: Fact[HttpServerServicesFact] | Fact[HttpsTls13Fact],
    hotfix: Fact[SA231HotfixFact],
) -> VulnerabilityResult:
    """Assess one issue without treating ACL restrictions as mitigation."""
    if not isinstance(exposure, UnavailableFact) and exposure.value.state is FeatureState.DISABLED:
        return NotAffectedResult(vulnerability_id=vulnerability_id, decisive=(exposure,))
    release = assess_eos_scope(vulnerability_id, version, affected_versions)
    if isinstance(release, NotAffectedResult):
        return release
    if not isinstance(exposure, UnavailableFact) and exposure.value.state is FeatureState.UNSUPPORTED:
        exposure = exposure.definition.unavailable(FactProblemKind.UNSUPPORTED, exposure.source)
    eligible = not isinstance(release, ErrorResult) and any(rule.matches(release.fact.value) for rule in HOTFIX_VERSION_MATRIX)
    problems = (
        *(release.problems if isinstance(release, ErrorResult) else ()),
        *((exposure,) if isinstance(exposure, UnavailableFact) else ()),
        *((hotfix,) if eligible and isinstance(hotfix, UnavailableFact) else ()),
    )
    if isinstance(release, ErrorResult) or isinstance(exposure, UnavailableFact) or (eligible and isinstance(hotfix, UnavailableFact)):
        return ErrorResult(vulnerability_id=vulnerability_id, problems=problems)
    remediation = software_version_plan(FIXED_RELEASES, current_version=release.fact.value)
    if eligible and not isinstance(hotfix, UnavailableFact) and hotfix.value.state is MitigationState.EFFECTIVE:
        return MitigatedResult(
            vulnerability_id=vulnerability_id,
            context=(exposure,),
            mitigated_conditions=(MitigatedCondition(AffectedEosRelease(release.fact), (hotfix,)),),
            remediation=remediation,
        )
    if eligible:
        remediation = RemediationPlan(
            AnyOf(
                (
                    software_version_action(FIXED_RELEASES, current_version=release.fact.value),
                    OperationalAction(
                        "Install sa231-SecurityAdvisory231_Hotfix.swix and make it boot-persistent, following the advisory; installation restarts nginx."
                    ),
                )
            )
        )
    return AffectedResult(
        vulnerability_id=vulnerability_id,
        conditions=(AffectedEosRelease(release.fact), exposure),
        remediation=remediation,
    )


@preview_test_class(warning_message=_PREVIEW_WARNING)
class SA231(OptionalCommandsMixin, _AntaAdvisoryTest):
    """Verify whether the device is impacted by Security Advisory 0231 (nginx).

    Expected Results
    ----------------
    * Not Affected: EOS is outside an issue's scope or a necessary HTTP/HTTPS/TLS prerequisite is absent.
    * Affected: Affected EOS satisfies an issue's feature conditions without a verified applicable persistent hotfix.
    * Mitigated: An applicable SA231 hotfix is installed without errors, present in storage, and enabled for boot.
    * Error: Required EOS metadata, HTTP state, or applicable hotfix evidence cannot be determined reliably.

    Notes
    -----
    All EOS platforms are in scope, including CloudEOS, AWE, cEOS-lab, and vEOS-lab. Other products in the advisory are outside this test's scope.
    Each of CVE-2026-123007, CVE-2026-123633, and CVE-2026-118899 receives its own atomic result.

    The HTTP/2 issues require an HTTP or HTTPS network listener and at least one service in the same VRF. Services are not limited to eAPI.
    The TLS issue requires a network HTTPS listener allowing TLSv1.3; it does not depend on the service name. Both checks use the observed
    running state, as specified by the advisory. Loopback-only HTTP and Unix sockets do not establish network exposure. An empty native VRF
    mapping proves no listeners, while missing or malformed required fields produce Error.
    TLS support is read from the explicit allowed protocol list; defaults are never guessed from omitted output.

    ACL restrictions and external reachability are not assessed and cannot soften Affected to Inconclusive or Mitigated.
    Collection is limited to structured show commands; no configuration, Bash, exploit traffic, or package installation is performed.

    Revision 1.0 publishes no fixed EOS release. Affected trains remain open-ended under the advisory version policy, preserving 4.33.2F
    for the HTTP/2 issues and 4.32 for the TLS issue. This does not establish that every later patch contains the vulnerability.
    Hotfix applicability is separately limited by both the SA's release maxima and the verified SWIX manifest. The manifest starts at
    4.33.3 despite the SA naming 4.33.2; hotfix presence is not credited on 4.32, 4.33.0 through 4.33.2, or beyond its supported releases.

    Examples
    --------
    ```yaml
    anta.tests.advisories:
      - SA231:
    ```
    """

    @facts_dataclass
    class Facts(FactsBase):
        """Software, HTTP feature prerequisites, and persistent SWIX evidence."""

        version: Fact[EosVersionFact] = fact_field(EosVersionFact)
        http: Fact[HttpServerServicesFact] = fact_field(HttpServerServicesFact)
        tls: Fact[HttpsTls13Fact] = fact_field(HttpsTls13Fact)
        hotfix: Fact[SA231HotfixFact] = fact_field(SA231HotfixFact)

    advisory: ClassVar[_AdvisoryMetadata] = ADVISORY
    description = "Verify whether the device is impacted by Security Advisory 0231."
    _atomic_support = True

    @_AntaAdvisoryTest.anta_test
    def test(self) -> None:
        """Assess and project each CVE independently from the shared observations."""
        facts = self.Facts.collect(self)
        for vulnerability in ADVISORY.vulnerabilities:
            tls_issue = vulnerability.id == "CVE-2026-118899"
            finding = _assess_sa231_issue(
                vulnerability.id,
                TLS_AFFECTED_VERSIONS if tls_issue else HTTP2_AFFECTED_VERSIONS,
                facts.version,
                facts.tls if tls_issue else facts.http,
                facts.hotfix,
            )
            atomic = self.result.add(f"Verify {vulnerability.id}.", vulnerability_ids=(vulnerability.id,))
            project_vulnerability_result(atomic, finding)
