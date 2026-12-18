# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""SA231 version, exposure, hotfix applicability, and atomic-result contracts."""

from __future__ import annotations

from copy import deepcopy
from datetime import date
from typing import TYPE_CHECKING, Any

import pytest

from anta._advisory.eos_versions import AffectedStatus
from anta._advisory.facts.eos import EosVersionFact
from anta._advisory.facts.http import HttpServerServicesFact, HttpsTls13Fact
from anta._advisory.facts.models import FactProblemKind, FactSource, FactSourceKind, FeatureState, MitigationState
from anta._advisory.facts.software import SA231HotfixFact
from anta._advisory.findings.models import AffectedResult, ErrorResult, MitigatedResult, NotAffectedResult, VulnerabilityResult
from anta._advisory.optional_commands import OptionalAntaCommand
from anta._advisory.remediation import AnyOf, ChangeSoftwareVersion, FixedRelease, KnownFixedReleases, OperationalAction, RemediationPlan, SoftwareTarget
from anta._advisory.results import _AdvisoryAtomicTestResult
from anta._advisory.status import AdvisoryStatus
from anta._eos.version import EOSVersion, parse_eos_version
from anta.result_manager.models import AntaTestStatus
from anta.tests.advisories import _ADVISORY_TESTS, get_catalog
from anta.tests.advisories.sa_231 import (
    ADVISORY,
    FIXED_RELEASES,
    HOTFIX_VERSION_MATRIX,
    HTTP2_AFFECTED_VERSIONS,
    SA231,
    TLS_AFFECTED_VERSIONS,
    _assess_sa231_issue,
)
from tests.units.anta_tests import build_eos_platform, build_eos_version, test  # noqa: F401
from tests.units.anta_tests.advisories import OfflineAntaDevice
from tests.units.anta_tests.advisories.fact_builders import assert_version_statuses, eos_version_fact
from tests.units.anta_tests.advisories.sa231_data import HTTP_SERVER, eos_data

if TYPE_CHECKING:
    from tests.units.anta_tests import AntaUnitTestData, UnitTestResult

IDS = ("CVE-2026-123007", "CVE-2026-123633", "CVE-2026-118899")
SOURCE = FactSource("device metadata", FactSourceKind.DEVICE_METADATA)
NATIVE = FactSource("show management http-server", FactSourceKind.COMMAND)
HOTFIX_SOURCE = FactSource("show extensions", FactSourceKind.COMMAND)
EXPECTED_FIXED_RELEASES = (
    FixedRelease(EOSVersion(4, 36, 4, suffix="M")),
    FixedRelease(EOSVersion(4, 35, 8, suffix="M")),
    FixedRelease(EOSVersion(4, 34, 10, suffix="M")),
    FixedRelease(EOSVersion(4, 33, 12, suffix="M")),
)
PERMANENT = RemediationPlan(ChangeSoftwareVersion(SoftwareTarget.EOS, EOSVersion(4, 35, 6, suffix="M"), KnownFixedReleases(EXPECTED_FIXED_RELEASES)))
FEATURES = ("network services", "network services", "HTTPS with TLSv1.3")
PATCHED_MESSAGES = tuple(
    f"The device is affected but mitigated because the management HTTP server {feature} is enabled "
    "and EOS version '4.35.6M' is affected and SA231 SWIX hotfix is effective."
    for feature in FEATURES
)


def patched_expected() -> UnitTestResult:
    """Describe the three independently attributed native-fixture results."""
    return {
        "result": AntaTestStatus.SUCCESS,
        "messages": list(PATCHED_MESSAGES),
        "remediations": [PERMANENT],
        "atomic_results": [
            {"description": f"Verify {cve}.", "result": AntaTestStatus.SUCCESS, "messages": [message], "remediation": PERMANENT}
            for cve, message in zip(IDS, PATCHED_MESSAGES, strict=True)
        ],
    }


_DATA: AntaUnitTestData = {
    (SA231, "captured-4356m-hotfix"): {
        "version": build_eos_version("4.35.6M"),
        "eos_data": eos_data(HTTP_SERVER, installed=True),
        "expected": patched_expected(),
    },
}


def assess(version: str, *, tls: bool = False, enabled: bool = True, patched: bool = False) -> VulnerabilityResult:
    """Supply normalized facts independently of HTTP/SWIX parser behavior."""
    definition = HttpsTls13Fact if tls else HttpServerServicesFact
    feature = definition(FeatureState.ENABLED if enabled else FeatureState.DISABLED).available(NATIVE)
    patch = SA231HotfixFact(MitigationState.EFFECTIVE if patched else MitigationState.INEFFECTIVE).available(HOTFIX_SOURCE)
    return _assess_sa231_issue(IDS[-1] if tls else IDS[0], TLS_AFFECTED_VERSIONS if tls else HTTP2_AFFECTED_VERSIONS, eos_version_fact(version), feature, patch)


def test_affected_version_boundaries() -> None:
    """No published upper maximum implies a fixed next patch; lower bounds still apply."""
    for matrix, introduction in ((HTTP2_AFFECTED_VERSIONS, "4.33.2F"), (TLS_AFFECTED_VERSIONS, "4.32.0F")):
        assert_version_statuses(
            matrix,
            [
                ("4.31.99M", AffectedStatus.NOT_AFFECTED),
                (introduction, AffectedStatus.AFFECTED),
                ("4.35.99M", AffectedStatus.NOT_AFFECTED),
                ("4.37.1F", AffectedStatus.AFFECTED),
                ("4.38.0F", AffectedStatus.NOT_AFFECTED),
            ],
        )
    assert isinstance(assess("4.33.1F"), NotAffectedResult)
    assert isinstance(assess("4.33.1F", tls=True), AffectedResult)
    assert isinstance(assess("4.32.0F"), NotAffectedResult)


@pytest.mark.parametrize(
    ("version", "eligible"),
    [
        ("4.32.10M", False),
        ("4.33.0F", False),
        ("4.33.2F", False),
        ("4.33.3F", True),
        ("4.33.10.99M", True),
        ("4.33.11.2M", True),
        ("4.33.11.3M", False),
        ("4.34.8.99M", True),
        ("4.34.9.2M", True),
        ("4.34.9.3M", False),
        ("4.35.6M", True),
        ("4.35.7.2M", True),
        ("4.35.7.3M", False),
        ("4.35.8M", False),
        ("4.36.2.99F", True),
        ("4.36.3.2M", True),
        ("4.36.3.3M", False),
        ("4.37.0F", True),
        ("4.37.0.1F", False),
        ("4.37.1F", False),
    ],
)
def test_hotfix_scope_is_separate_from_affected_software(version: str, eligible: bool) -> None:
    """Keep SWIX compatibility bounded independently of affected version trains."""
    parsed = parse_eos_version(version).unwrap()
    assert any(rule.matches(parsed) for rule in HOTFIX_VERSION_MATRIX) is eligible
    finding = assess(version, tls=True, patched=True)
    expected = NotAffectedResult if version == "4.35.8M" else MitigatedResult if eligible else AffectedResult
    assert isinstance(finding, expected)


@pytest.mark.parametrize("tls", [False, True])
def test_disabled_feature_is_decisive_despite_missing_other_facts(tls: bool) -> None:
    """Preserve a decisive feature exclusion despite unrelated unavailable facts."""
    definition = HttpsTls13Fact if tls else HttpServerServicesFact
    finding = _assess_sa231_issue(
        IDS[-1] if tls else IDS[0],
        TLS_AFFECTED_VERSIONS if tls else HTTP2_AFFECTED_VERSIONS,
        EosVersionFact.unavailable(FactProblemKind.MISSING, SOURCE),
        definition(FeatureState.DISABLED).available(NATIVE),
        SA231HotfixFact.unavailable(FactProblemKind.COLLECTION_FAILED, HOTFIX_SOURCE),
    )
    assert isinstance(finding, NotAffectedResult)


def test_all_required_failures_are_preserved() -> None:
    """Report both missing feature evidence and failed applicable patch collection."""
    finding = _assess_sa231_issue(
        IDS[0],
        HTTP2_AFFECTED_VERSIONS,
        eos_version_fact("4.35.6M"),
        HttpServerServicesFact.unavailable(FactProblemKind.MALFORMED, NATIVE),
        SA231HotfixFact.unavailable(FactProblemKind.COLLECTION_FAILED, HOTFIX_SOURCE),
    )
    assert isinstance(finding, ErrorResult)
    assert tuple(item.definition for item in finding.problems) == (HttpServerServicesFact, SA231HotfixFact)


def test_missing_version_and_feature_are_both_retained() -> None:
    """Retain independent required failures when hotfix applicability is unknown."""
    finding = _assess_sa231_issue(
        IDS[0],
        HTTP2_AFFECTED_VERSIONS,
        EosVersionFact.unavailable(FactProblemKind.MISSING, SOURCE),
        HttpServerServicesFact.unavailable(FactProblemKind.MISSING, NATIVE),
        SA231HotfixFact.unavailable(FactProblemKind.MISSING, HOTFIX_SOURCE),
    )
    assert isinstance(finding, ErrorResult)
    assert tuple(item.definition for item in finding.problems) == (EosVersionFact, HttpServerServicesFact)


def test_outside_hotfix_scope_ignores_unavailable_patch_observation() -> None:
    """Avoid requiring a patch observation when the SWIX cannot apply."""
    finding = _assess_sa231_issue(
        IDS[-1],
        TLS_AFFECTED_VERSIONS,
        eos_version_fact("4.32.10M"),
        HttpsTls13Fact(FeatureState.ENABLED).available(NATIVE),
        SA231HotfixFact.unavailable(FactProblemKind.COLLECTION_FAILED, HOTFIX_SOURCE),
    )
    assert isinstance(finding, AffectedResult)


def test_unpatched_eligible_release_has_actionable_hotfix_alternative() -> None:
    """Offer the named hotfix with its service interruption warning."""
    finding = assess("4.35.6M")
    assert isinstance(finding, AffectedResult)
    action = finding.remediation.resolution
    assert isinstance(action, AnyOf)
    assert isinstance(action.items[1], OperationalAction)
    assert "sa231-SecurityAdvisory231_Hotfix.swix" in action.items[1].instruction
    assert "restarts nginx" in action.items[1].instruction


async def run_case(http: dict[str, Any], *, version: str = "4.35.6M", installed: bool = False, persistent: bool = True, platform: str | None = None) -> SA231:
    """Execute the actual ANTA test without touching a device."""
    device = OfflineAntaDevice("sa231-unit")
    device.version = build_eos_version(version)
    device.platform = build_eos_platform(platform)
    await device.refresh()
    instance = SA231(device=device, eos_data=eos_data(http, installed=installed, persistent=persistent))
    await instance.test()
    assert len(instance.result.atomic_results) == 3
    for atomic, cve in zip(instance.result.atomic_results, IDS, strict=True):
        assert isinstance(atomic, _AdvisoryAtomicTestResult)
        assert atomic.vulnerability_ids == (cve,)
    return instance


@pytest.mark.parametrize("platform", [None, "CloudEOS", "AWE-5000", "AWE-7200R", "cEOSLab", "vEOS-lab", "UNRECOGNIZED"])
async def test_all_eos_platforms_use_the_same_exposure_contract(platform: str | None) -> None:
    """Assess physical and virtual EOS platforms without a hardware exclusion."""
    instance = await run_case(HTTP_SERVER, platform=platform)
    assert instance.result.result is AntaTestStatus.FAILURE
    assert all(isinstance(atomic, _AdvisoryAtomicTestResult) and atomic.advisory_status is AdvisoryStatus.AFFECTED for atomic in instance.result.atomic_results)


@pytest.mark.parametrize(
    ("installed", "persistent", "expected"), [(False, True, AdvisoryStatus.AFFECTED), (True, False, AdvisoryStatus.AFFECTED), (True, True, AdvisoryStatus.MITIGATED)]
)
async def test_installed_and_persistent_are_both_required(installed: bool, persistent: bool, expected: AdvisoryStatus) -> None:
    """Require installation and boot persistence before crediting mitigation."""
    instance = await run_case(HTTP_SERVER, installed=installed, persistent=persistent)
    assert all(isinstance(atomic, _AdvisoryAtomicTestResult) and atomic.advisory_status is expected for atomic in instance.result.atomic_results)
    if expected is AdvisoryStatus.MITIGATED:
        assert tuple(atomic.messages[0] for atomic in instance.result.atomic_results) == PATCHED_MESSAGES


async def test_tls12_only_affects_http2_issues() -> None:
    """Exclude only the TLS issue when TLS 1.3 is disabled."""
    output = deepcopy(HTTP_SERVER)
    output["tlsProtocol"] = ["1.2"]
    instance = await run_case(output)
    assert [atomic.advisory_status if isinstance(atomic, _AdvisoryAtomicTestResult) else None for atomic in instance.result.atomic_results] == [
        AdvisoryStatus.AFFECTED,
        AdvisoryStatus.AFFECTED,
        AdvisoryStatus.NOT_AFFECTED,
    ]


async def test_missing_tls_is_an_error_only_for_tls_issue() -> None:
    """Keep TLS parsing failures isolated and report the missing command evidence."""
    output = deepcopy(HTTP_SERVER)
    del output["tlsProtocol"]
    instance = await run_case(output)
    assert [atomic.advisory_status if isinstance(atomic, _AdvisoryAtomicTestResult) else None for atomic in instance.result.atomic_results] == [
        AdvisoryStatus.AFFECTED,
        AdvisoryStatus.AFFECTED,
        AdvisoryStatus.ERROR,
    ]
    assert instance.result.atomic_results[-1].messages == [
        "The test could not determine the management HTTPS TLSv1.3 state because the 'show management http-server' output is incomplete."
    ]


async def test_acl_metadata_cannot_soften_any_result() -> None:
    """Ignore ACL restrictions when assessing the underlying vulnerabilities."""
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"].update(ipAccessGroup="deny-all", ipv6AccessGroup="deny-all")
    instance = await run_case(output)
    assert all(isinstance(atomic, _AdvisoryAtomicTestResult) and atomic.advisory_status is AdvisoryStatus.AFFECTED for atomic in instance.result.atomic_results)


async def test_http2_introduction_does_not_exclude_tls_cve() -> None:
    """Preserve the earlier TLS introduction independently of HTTP/2 scope."""
    instance = await run_case(HTTP_SERVER, version="4.32.10M", installed=True)
    assert [atomic.advisory_status if isinstance(atomic, _AdvisoryAtomicTestResult) else None for atomic in instance.result.atomic_results] == [
        AdvisoryStatus.NOT_AFFECTED,
        AdvisoryStatus.NOT_AFFECTED,
        AdvisoryStatus.AFFECTED,
    ]


def test_metadata_registration_and_native_commands() -> None:
    """Expose the advisory through the catalog with the verified native commands."""
    assert ADVISORY.sa_number == "0231"
    assert ADVISORY.last_updated == date(2026, 12, 17)
    assert tuple(v.id for v in ADVISORY.vulnerabilities) == IDS
    assert FIXED_RELEASES == EXPECTED_FIXED_RELEASES
    assert SA231 in _ADVISORY_TESTS
    assert any(definition.test is SA231 for definition in get_catalog().tests)
    assert all(isinstance(command, OptionalAntaCommand) for command in SA231.commands)
    assert [(c.command, c.revision) for c in SA231.commands if isinstance(c, OptionalAntaCommand)] == [
        ("show management http-server", 1),
        ("show management http-server", 1),
        ("show extensions", 2),
        ("show boot-extensions", 1),
    ]
    assert all(isinstance(c, OptionalAntaCommand) and c.ofmt == "json" and c.defer_errors for c in SA231.commands)


@pytest.mark.parametrize("tls", [False, True])
@pytest.mark.parametrize(
    ("version", "fixed"),
    [
        ("4.33.11.2M", False),
        ("4.33.11.3M", False),
        ("4.33.12M", True),
        ("4.33.12.1M", True),
        ("4.34.9.2M", False),
        ("4.34.10M", True),
        ("4.35.7.2M", False),
        ("4.35.8M", True),
        ("4.36.3.2M", False),
        ("4.36.4M", True),
        ("4.37.0F", False),
        ("4.37.1F", False),
    ],
)
def test_published_fixed_release_boundaries(version: str, fixed: bool, tls: bool) -> None:
    """Apply the published fixes independently of the SWIX applicability maxima."""
    finding = assess(version, tls=tls)
    assert isinstance(finding, NotAffectedResult if fixed else AffectedResult)


@pytest.mark.parametrize("version", ["4.33.12M", "4.34.10M", "4.35.8M", "4.36.4M"])
async def test_fixed_eos_is_decisive_despite_unavailable_observations(version: str) -> None:
    """Do not require HTTP, TLS, or SWIX evidence once EOS establishes all three fixes."""
    device = OfflineAntaDevice("sa231-fixed-release")
    device.version = build_eos_version(version)
    await device.refresh()
    instance = SA231(device=device, eos_data=[{}, {}, {}, {}])
    await instance.test()
    assert instance.result.result is AntaTestStatus.SUCCESS
    for atomic in instance.result.atomic_results:
        assert isinstance(atomic, _AdvisoryAtomicTestResult)
        assert atomic.advisory_status is AdvisoryStatus.NOT_AFFECTED
        assert atomic.messages == [f"The device is not affected because EOS version '{version}' is outside the affected releases."]
        assert atomic.remediation is None
