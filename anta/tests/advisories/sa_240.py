# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""ANTA test for Arista Security Advisory 240."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, ClassVar

from anta._advisory.base import _PREVIEW_WARNING, _AntaAdvisoryTest
from anta._advisory.eos_versions import VersionRule
from anta._advisory.facts.eos import EosVersionFact
from anta._advisory.facts.models import FactsBase, fact_field, facts_dataclass
from anta._advisory.findings.assessment import assess_eos_scope
from anta._advisory.findings.models import AffectedEosRelease, AffectedResult, EosReleaseAssessment, VulnerabilityResult
from anta._advisory.findings.projection import project_vulnerability_result
from anta._advisory.models import _AdvisoryMetadata, _AdvisoryVulnerability, _AdvisoryVulnerabilitySeverity
from anta._advisory.remediation import FixedRelease, software_version_plan
from anta.decorators import preview_test_class

if TYPE_CHECKING:
    from anta._advisory.facts.models import Fact

# Include end-of-support trains. ADR-0003 keeps patches in unfixed trains open-ended.
AFFECTED_VERSION_MATRIX: tuple[VersionRule, ...] = (VersionRule(major=4, minor_lte=37),)
FIXED_RELEASES: tuple[FixedRelease, ...] = ()

ADVISORY = _AdvisoryMetadata(
    sa_number="0240",
    last_updated=date(2026, 12, 17),
    title="Security Advisory 0240",
    vulnerabilities=(
        _AdvisoryVulnerability(
            id="CVE-2026-139281",
            severity=_AdvisoryVulnerabilitySeverity.CRITICAL,
            description="Crafted IPv6 traffic can bypass Linux Netfilter connection tracking and stateful firewall rules.",
        ),
    ),
    url="https://www.arista.com/en/support/advisories-notices/security-advisory/25288-security-advisory-0240",
    description="An unauthenticated attacker can bypass stateful firewall rules on affected EOS releases using crafted IPv6 traffic.",
)
VULNERABILITY_ID = "CVE-2026-139281"


def _assess_sa240(version: Fact[EosVersionFact]) -> VulnerabilityResult:
    """Assess software exposure without requiring an IPv6 or firewall configuration."""
    eos_release = assess_eos_scope(VULNERABILITY_ID, version, AFFECTED_VERSION_MATRIX)
    if not isinstance(eos_release, EosReleaseAssessment):
        return eos_release
    return AffectedResult(
        vulnerability_id=VULNERABILITY_ID,
        conditions=(AffectedEosRelease(eos_release.fact),),
        remediation=software_version_plan(FIXED_RELEASES, current_version=eos_release.fact.value),
    )


@preview_test_class(warning_message=_PREVIEW_WARNING)
class SA240(_AntaAdvisoryTest):
    """Verify whether the device is impacted by Security Advisory 0240.

    Expected Results
    ----------------
    * Not Affected: EOS is outside the release trains covered by this advisory revision.
    * Affected: EOS is within the affected release trains, regardless of system configuration or workaround application.
    * Error: The EOS version cannot be determined reliably.

    Notes
    -----
    The advisory states that EOS is always vulnerable regardless of system configuration. IPv6 configuration, interface state,
    firewall configuration, reachability, and absence of exploitation indicators do not establish safety. All EOS platforms are in scope,
    including CloudEOS, AWE, cEOS-lab, and vEOS-lab. Non-EOS products in the advisory are outside this test's scope.

    Revision 1.1 publishes no fixed EOS release or hotfix. Software scope includes EOS 4.x through 4.37, including end-of-support trains.
    Following the advisory software-version policy, patches and hotfixes in those trains remain affected beyond the listed maxima until
    fixed releases are published. This conservative policy does not establish that every later patch contains the vulnerability.

    The nftables fragment-guard workaround and its event handler are not assessed. An in-scope release is reported as Affected regardless
    of workaround application; this coverage limit does not imply that the workaround is ineffective. Consult the advisory to apply and
    verify the rules across VRFs and review the connectivity impact of dropping legitimate IPv6 fragments, including atomic fragments.

    Examples
    --------
    ```yaml
    anta.tests.advisories:
      - SA240:
    ```
    """

    @facts_dataclass
    class Facts(FactsBase):
        """EOS version metadata required to assess exposure."""

        version: Fact[EosVersionFact] = fact_field(EosVersionFact)

    advisory: ClassVar[_AdvisoryMetadata] = ADVISORY
    description = "Verify whether the device is impacted by Security Advisory 0240."
    _atomic_support = True

    @_AntaAdvisoryTest.anta_test
    def test(self) -> None:
        """Collect version metadata, assess exposure, and project the single CVE result."""
        facts = self.Facts.collect(self)
        finding = _assess_sa240(facts.version)
        atomic = self.result.add(f"Verify {VULNERABILITY_ID}.", vulnerability_ids=(VULNERABILITY_ID,))
        project_vulnerability_result(atomic, finding)
