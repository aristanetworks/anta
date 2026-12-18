# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Independent source, assessment, and projection contracts for SA240."""

from __future__ import annotations

from datetime import date
from functools import partial
from typing import TYPE_CHECKING

import pytest

from anta._advisory.eos_versions import AffectedStatus
from anta._advisory.facts.eos import EosVersionFact
from anta._advisory.facts.models import FactProblemKind, FactSource, FactSourceKind
from anta._advisory.findings.models import AffectedResult, ErrorResult, NotAffectedResult
from anta._advisory.models import _AdvisoryVulnerabilitySeverity
from anta._advisory.remediation import ChangeSoftwareVersion, NextPublishedFixedRelease, RemediationPlan, SoftwareTarget
from anta._advisory.results import _AdvisoryAtomicTestResult
from anta._advisory.status import AdvisoryStatus
from anta._eos.version import EOSVersion
from anta.result_manager.models import AntaTestStatus
from anta.tests.advisories import _ADVISORY_TESTS, get_catalog
from anta.tests.advisories.sa_240 import ADVISORY, AFFECTED_VERSION_MATRIX, FIXED_RELEASES, SA240, _assess_sa240
from tests.units.anta_tests import build_eos_platform, build_eos_version, test  # noqa: F401 - Pytest collects the imported test function.
from tests.units.anta_tests.advisories import OfflineAntaDevice, build_expected_advisory_result
from tests.units.anta_tests.advisories.fact_builders import assert_version_statuses, eos_version_fact

if TYPE_CHECKING:
    from tests.units.anta_tests import AntaUnitTestData

SOURCE = FactSource("device metadata", FactSourceKind.DEVICE_METADATA)
EXPECTED_REMEDIATION = RemediationPlan(ChangeSoftwareVersion(SoftwareTarget.EOS, EOSVersion(4, 35, 6, suffix="M"), NextPublishedFixedRelease()))
expected = partial(build_expected_advisory_result, "CVE-2026-139281")

_DATA: AntaUnitTestData = {
    (SA240, "affected-without-configuration-evidence"): {
        "version": build_eos_version("4.35.6M"),
        "platform": None,
        "eos_data": [],
        "expected": expected(AntaTestStatus.FAILURE, "The device is affected because EOS version '4.35.6M' is affected.", EXPECTED_REMEDIATION),
    },
    (SA240, "outside-revision-software-scope"): {
        "version": build_eos_version("4.38.0F"),
        "eos_data": [],
        "expected": expected(AntaTestStatus.SUCCESS, "The device is not affected because EOS version '4.38.0F' is outside the affected releases.", None),
    },
    (SA240, "missing-version"): {
        "version": None,
        "eos_data": [],
        "expected": expected(AntaTestStatus.ERROR, "The test could not determine the EOS version because it is missing from device metadata.", None),
    },
}


def test_version_boundaries() -> None:
    """Include EOL trains and keep unfixed patches open-ended under ADR-0003."""
    assert_version_statuses(
        AFFECTED_VERSION_MATRIX,
        (
            ("4.15.0F", AffectedStatus.AFFECTED),
            ("4.21.0F", AffectedStatus.AFFECTED),
            ("4.28.0F", AffectedStatus.AFFECTED),
            ("4.31.99M", AffectedStatus.AFFECTED),
            ("4.32.0F", AffectedStatus.AFFECTED),
            ("4.32.99M", AffectedStatus.AFFECTED),
            ("4.33.0F", AffectedStatus.AFFECTED),
            ("4.33.11.2M", AffectedStatus.AFFECTED),
            ("4.33.11.3M", AffectedStatus.AFFECTED),
            ("4.33.12M", AffectedStatus.AFFECTED),
            ("4.34.0F", AffectedStatus.AFFECTED),
            ("4.34.9.2M", AffectedStatus.AFFECTED),
            ("4.34.9.3M", AffectedStatus.AFFECTED),
            ("4.34.10M", AffectedStatus.AFFECTED),
            ("4.35.0F", AffectedStatus.AFFECTED),
            ("4.35.7.2M", AffectedStatus.AFFECTED),
            ("4.35.7.3M", AffectedStatus.AFFECTED),
            ("4.35.8M", AffectedStatus.AFFECTED),
            ("4.36.0F", AffectedStatus.AFFECTED),
            ("4.36.3.2M", AffectedStatus.AFFECTED),
            ("4.36.3.3M", AffectedStatus.AFFECTED),
            ("4.36.4M", AffectedStatus.AFFECTED),
            ("4.37.0F", AffectedStatus.AFFECTED),
            ("4.37.0.1F", AffectedStatus.AFFECTED),
            ("4.37.1F", AffectedStatus.AFFECTED),
            # Synthetic scope controls; these are not asserted to exist or contain a fix.
            ("4.38.0F", AffectedStatus.NOT_AFFECTED),
            ("5.0.0F", AffectedStatus.NOT_AFFECTED),
        ),
    )


@pytest.mark.parametrize("version", ["4.15.0F", "4.32.99M", "4.33.11.3M", "4.34.10M", "4.35.8M", "4.36.4M", "4.37.1F"])
def test_unfixed_releases_remain_affected(version: str) -> None:
    """Do not invent a fixed release beyond a published affected maximum."""
    finding = _assess_sa240(eos_version_fact(version))
    assert isinstance(finding, AffectedResult)
    assert finding.vulnerability_id == "CVE-2026-139281"
    expected_version = build_eos_version(version)
    assert expected_version is not None
    assert finding.remediation == RemediationPlan(ChangeSoftwareVersion(SoftwareTarget.EOS, expected_version, NextPublishedFixedRelease()))


@pytest.mark.parametrize("version", ["4.38.0F", "5.0.0F"])
def test_unlisted_trains_are_outside_revision_scope(version: str) -> None:
    """Keep synthetic unlisted trains outside the published revision's software scope."""
    finding = _assess_sa240(eos_version_fact(version))
    assert isinstance(finding, NotAffectedResult)
    assert finding.vulnerability_id == "CVE-2026-139281"


@pytest.mark.parametrize("problem", [FactProblemKind.MISSING, FactProblemKind.INVALID])
def test_unavailable_version_is_error(problem: FactProblemKind) -> None:
    """Preserve the version problem and metadata source without claiming safety."""
    version = EosVersionFact.unavailable(problem, SOURCE)
    finding = _assess_sa240(version)
    assert isinstance(finding, ErrorResult)
    assert finding.vulnerability_id == "CVE-2026-139281"
    assert finding.problems == (version,)


@pytest.mark.parametrize("model", [None, "UNRECOGNIZED", "DCS-7150S-24", "CloudEOS", "AWE-5000", "AWE-7200R", "cEOSLab", "vEOS-lab"])
async def test_eos_platforms_have_no_configuration_or_hardware_gate(model: str | None) -> None:
    """Assess EOS on physical, virtual, and unidentified platforms without show-command collection."""
    device = OfflineAntaDevice("sa240-unit")
    device.version = build_eos_version("4.35.6M")
    device.platform = build_eos_platform(model)
    await device.refresh()
    instance = SA240(device=device, eos_data=[])
    await instance.test()
    assert instance.result.result is AntaTestStatus.FAILURE
    assert len(instance.result.atomic_results) == 1
    atomic = instance.result.atomic_results[0]
    assert isinstance(atomic, _AdvisoryAtomicTestResult)
    assert atomic.vulnerability_ids == ("CVE-2026-139281",)
    assert atomic.advisory_status is AdvisoryStatus.AFFECTED
    assert atomic.remediation == EXPECTED_REMEDIATION


def test_metadata_registration_and_collection_contract() -> None:
    """Register the published critical CVE and require only existing EOS metadata."""
    assert ADVISORY.sa_number == "0240"
    assert ADVISORY.last_updated == date(2026, 12, 17)
    assert ADVISORY.url == "https://www.arista.com/en/support/advisories-notices/security-advisory/25288-security-advisory-0240"
    assert len(ADVISORY.vulnerabilities) == 1
    assert ADVISORY.vulnerabilities[0].id == "CVE-2026-139281"
    assert ADVISORY.vulnerabilities[0].severity is _AdvisoryVulnerabilitySeverity.CRITICAL
    assert FIXED_RELEASES == ()
    assert SA240.commands == []
    assert SA240 in _ADVISORY_TESTS
    assert any(definition.test is SA240 for definition in get_catalog().tests)
