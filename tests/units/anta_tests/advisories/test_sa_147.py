# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
# ruff: noqa: D102, F811
"""Unit tests for Arista Security Advisory 147."""

from __future__ import annotations

import unittest
from typing import TYPE_CHECKING, Any, Literal, TypeAlias, cast
from unittest.mock import AsyncMock

import pytest

from anta._advisory.eos_versions import AffectedStatus, evaluate_version
from anta._advisory.facts.eos import EosVersionFact
from anta._advisory.facts.models import (
    AvailableFact,
    Fact,
    FactProblemKind,
    FactSource,
    FactSourceKind,
    MitigationState,
)
from anta._advisory.facts.software import OpenSshClientVersionFact, OpenSshServerVersionFact
from anta._advisory.facts.ssh import (
    SshServerFact,
    StrictHostKeyCheckingFact,
    _deserialize_ssh_config,
    _ssh_listener_enabled,
    _SshConfig,
    _SshVrfConfig,
    _strict_host_key_checking_enabled,
)
from anta._advisory.findings.models import (
    AffectedComponentVersion,
    AffectedResult,
    ErrorResult,
    InconclusiveResult,
    NotAffectedResult,
    UnobservableKind,
    VulnerabilityResult,
)
from anta._advisory.remediation import FixedRelease, RemediationPlan, render_remediation_plain, software_version_plan
from anta._advisory.results import _AdvisoryAtomicTestResult, _get_atomic_vulnerability_ids
from anta._eos.version import EOSVersion, parse_eos_version
from anta.result_manager.models import AntaTestStatus
from anta.tests.advisories.sa_147 import (
    ADVISORY,
    CVE_59995_59996_AFFECTED_VERSION_MATRIX,
    CVE_60001_AFFECTED_VERSION_MATRIX,
    CVE_60002_AFFECTED_VERSION_MATRIX,
    SA147,
    _assess_client_issue,
    _assess_server_issue,
    _is_openssh_before_10_4,
)
from tests.units.anta_tests import (
    build_eos_version,
    test,  # noqa: F401 - Pytest collects this imported test function.
)
from tests.units.anta_tests.advisories import OfflineAntaDevice

EXPECTED_CURRENT_EOS = EOSVersion(4, 35, 5, suffix="M")
EXPECTED_PENDING_REMEDIATION = software_version_plan((), current_version=EXPECTED_CURRENT_EOS)
EXPECTED_COMMON_FIXED_RELEASES = (
    FixedRelease(EOSVersion(4, 37, 0, suffix="F")),
    FixedRelease(EOSVersion(4, 36, 3, suffix="M")),
    FixedRelease(EOSVersion(4, 35, 7, suffix="M")),
    FixedRelease(EOSVersion(4, 34, 9, suffix="M")),
    FixedRelease(EOSVersion(4, 33, 11, suffix="M")),
)
EXPECTED_COMMON_REMEDIATION = software_version_plan(EXPECTED_COMMON_FIXED_RELEASES, current_version=EXPECTED_CURRENT_EOS)
EXPECTED_COMMON_REMEDIATION_4_35_6 = software_version_plan(EXPECTED_COMMON_FIXED_RELEASES, current_version=EOSVersion(4, 35, 6, suffix="M"))
EXPECTED_CVE_60001_FIXED_RELEASES = (*EXPECTED_COMMON_FIXED_RELEASES, FixedRelease(EOSVersion(4, 28, 15, suffix="M")))
EXPECTED_CVE_60001_REMEDIATION = software_version_plan(EXPECTED_CVE_60001_FIXED_RELEASES, current_version=EXPECTED_CURRENT_EOS)
EXPECTED_CVE_60001_REMEDIATION_4_35_6 = software_version_plan(EXPECTED_CVE_60001_FIXED_RELEASES, current_version=EOSVersion(4, 35, 6, suffix="M"))
EXPECTED_CVE_60002_REMEDIATION = software_version_plan(
    (
        FixedRelease(EOSVersion(4, 37, 0, suffix="F")),
        FixedRelease(EOSVersion(4, 36, 3, suffix="M")),
        FixedRelease(EOSVersion(4, 35, 6, suffix="M")),
        FixedRelease(EOSVersion(4, 34, 8, suffix="M")),
        FixedRelease(EOSVersion(4, 33, 11, suffix="M")),
        FixedRelease(EOSVersion(4, 28, 15, suffix="M")),
    ),
    current_version=EXPECTED_CURRENT_EOS,
)

if TYPE_CHECKING:
    from tests.units.anta_tests import AntaUnitTestData, AtomicResult, UnitTestResult


def version_output(
    *,
    eos: str = "4.35.5M",
    client: object = "9.9p1",
    server: object = "9.9p1",
) -> dict[str, Any]:
    """Return compact structured ``show version detail`` output."""
    packages: dict[str, object] = {}
    if client is not None:
        packages["openssh-clients"] = {"version": client}
    if server is not None:
        packages["openssh-server"] = {"version": server}
    return {"version": eos, "details": {"packages": packages}}


def sa147_eos_data(version: dict[str, Any], ssh_config: str) -> list[dict[str, Any] | str]:
    """Return production command data in required-fact declaration order."""
    return [version, version, ssh_config, ssh_config]


SOURCE = FactSource("unit test", FactSourceKind.DEVICE_METADATA)


def eos_version_fact(version: str | None) -> Fact[EosVersionFact]:
    """Build an EOS version fact for semantic assessment tests."""
    if version is None:
        return EosVersionFact.unavailable(FactProblemKind.MISSING, SOURCE)
    parsed_version = parse_eos_version(version).unwrap()
    return EosVersionFact.from_version(parsed_version).available(SOURCE)


def client_version_fact(version: str | None) -> Fact[OpenSshClientVersionFact]:
    """Build an OpenSSH client package-version fact for assessment tests."""
    if version is None:
        return OpenSshClientVersionFact.unavailable(FactProblemKind.MISSING, SOURCE)
    return OpenSshClientVersionFact(version).available(SOURCE)


def server_version_fact(version: str | None) -> Fact[OpenSshServerVersionFact]:
    """Build an OpenSSH server package-version fact for assessment tests."""
    if version is None:
        return OpenSshServerVersionFact.unavailable(FactProblemKind.MISSING, SOURCE)
    return OpenSshServerVersionFact(version).available(SOURCE)


def ssh_server_fact(config: str, *, unsupported: bool = False) -> Fact[SshServerFact]:
    """Parse the SSH server fact from test configuration or an unsupported command."""
    command = SshServerFact.commands[0].model_copy()
    command.output = None if unsupported else config
    command.errors = ["This command is not supported on this hardware platform"] if unsupported else []
    return SshServerFact.parse((command,))


ProductionStatus: TypeAlias = Literal[
    AntaTestStatus.SUCCESS,
    AntaTestStatus.FAILURE,
    AntaTestStatus.ERROR,
]
IssueExpectation: TypeAlias = tuple[str, ProductionStatus, RemediationPlan | None]


def expected_result(
    status: ProductionStatus,
    issues: tuple[IssueExpectation, ...],
) -> UnitTestResult:
    """Build parent and per-vulnerability expectations for one production case."""
    parent_remediations = list(dict.fromkeys(remediation for _, _, remediation in issues if remediation is not None))
    atomic_results: list[AtomicResult] = []
    for vulnerability, (message, issue_status, remediation) in zip(ADVISORY.vulnerabilities, issues, strict=True):
        atomic_result: AtomicResult = {
            "description": f"Verify {vulnerability.id}.",
            "result": issue_status,
            "messages": [message],
        }
        if remediation is not None:
            atomic_result["remediation"] = remediation
        atomic_results.append(atomic_result)
    return {
        "result": status,
        "messages": [message for message, _, _ in issues],
        "remediations": parent_remediations,
        "atomic_results": atomic_results,
    }


CLIENT_AFFECTED = "The device is affected because EOS version '4.35.5M' is affected and openssh-clients '9.9p1' is affected."
SERVER_AFFECTED = "The device is affected because EOS version '4.35.5M' is affected, openssh-server '9.9p1' is affected, and the SSH feature is enabled."
CLIENT_PACKAGE_ERROR = "The test could not determine the OpenSSH client version because the 'show version detail' output is incomplete."
SSH_STATE_ERROR = "The test could not determine the SSH server state because the 'show running-config section management ssh' output is invalid."
STRICT_CHECKING_ERROR = (
    "The test could not determine the SSH client strict host-key checking because the 'show running-config section management ssh' output is invalid."
)
EOS_4_35_6_NOT_AFFECTED = "The device is not affected because EOS version '4.35.6M' is outside the affected releases."
EOS_4_35_7_NOT_AFFECTED = "The device is not affected because EOS version '4.35.7M' is outside the affected releases."
EOS_VERSION_ERROR = "The test could not determine the EOS version because it is missing from device metadata."

_DATA: AntaUnitTestData = {
    (SA147, "failure-vulnerable-packages"): {
        "version": build_eos_version("4.35.5M"),
        "eos_data": sa147_eos_data(version_output(), ""),
        "expected": expected_result(
            AntaTestStatus.FAILURE,
            (
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (SERVER_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_CVE_60001_REMEDIATION),
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_CVE_60002_REMEDIATION),
            ),
        ),
    },
    (SA147, "success-fixed-upstream-packages"): {
        "version": build_eos_version("4.35.5M"),
        "eos_data": sa147_eos_data(version_output(client="10.4p1", server="10.4p1"), ""),
        "expected": expected_result(
            AntaTestStatus.SUCCESS,
            (
                (
                    "The device is not affected because openssh-clients '10.4p1' is fixed",
                    AntaTestStatus.SUCCESS,
                    None,
                ),
                (
                    "The device is not affected because openssh-clients '10.4p1' is fixed",
                    AntaTestStatus.SUCCESS,
                    None,
                ),
                (
                    "The device is not affected because openssh-server '10.4p1' is fixed",
                    AntaTestStatus.SUCCESS,
                    None,
                ),
                (
                    "The device is not affected because openssh-clients '10.4p1' is fixed",
                    AntaTestStatus.SUCCESS,
                    None,
                ),
            ),
        ),
    },
    (SA147, "failure-ssh-disabled-only-resolves-server-cve"): {
        "version": build_eos_version("4.35.5M"),
        "eos_data": sa147_eos_data(version_output(), "management ssh\n   shutdown"),
        "expected": expected_result(
            AntaTestStatus.FAILURE,
            (
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (
                    "The device is not affected because the SSH feature is disabled.",
                    AntaTestStatus.SUCCESS,
                    None,
                ),
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_CVE_60002_REMEDIATION),
            ),
        ),
    },
    (SA147, "failure-strict-host-key-checking-leaves-peer-trust-inconclusive"): {
        "version": build_eos_version("4.35.5M"),
        "eos_data": sa147_eos_data(version_output(), "management ssh\n   hostkey client strict-checking"),
        "expected": expected_result(
            AntaTestStatus.FAILURE,
            (
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (SERVER_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_CVE_60001_REMEDIATION),
                (
                    (
                        "The assessment is inconclusive and the device may be affected. Indications: EOS version '4.35.5M' is affected, "
                        "openssh-clients '9.9p1' is affected, and SSH client strict host-key checking is effective. Unresolved: SSH server "
                        "trustworthiness is external state."
                    ),
                    AntaTestStatus.FAILURE,
                    EXPECTED_CVE_60002_REMEDIATION,
                ),
            ),
        ),
    },
    (SA147, "failure-eos-boundary-differs-by-vulnerability"): {
        "version": build_eos_version("4.35.6M"),
        "eos_data": sa147_eos_data(version_output(eos="4.35.6M"), ""),
        "expected": expected_result(
            AntaTestStatus.FAILURE,
            (
                (
                    "The device is affected because EOS version '4.35.6M' is affected and openssh-clients '9.9p1' is affected.",
                    AntaTestStatus.FAILURE,
                    EXPECTED_COMMON_REMEDIATION_4_35_6,
                ),
                (
                    "The device is affected because EOS version '4.35.6M' is affected and openssh-clients '9.9p1' is affected.",
                    AntaTestStatus.FAILURE,
                    EXPECTED_COMMON_REMEDIATION_4_35_6,
                ),
                (
                    "The device is affected because EOS version '4.35.6M' is affected, openssh-server '9.9p1' is affected, and the SSH feature is enabled.",
                    AntaTestStatus.FAILURE,
                    EXPECTED_CVE_60001_REMEDIATION_4_35_6,
                ),
                (EOS_4_35_6_NOT_AFFECTED, AntaTestStatus.SUCCESS, None),
            ),
        ),
    },
    (SA147, "error-missing-eos-version"): {
        "version": None,
        "eos_data": sa147_eos_data(version_output(), ""),
        "expected": expected_result(
            AntaTestStatus.ERROR,
            (
                (EOS_VERSION_ERROR, AntaTestStatus.ERROR, None),
                (EOS_VERSION_ERROR, AntaTestStatus.ERROR, None),
                (EOS_VERSION_ERROR, AntaTestStatus.ERROR, None),
                (EOS_VERSION_ERROR, AntaTestStatus.ERROR, None),
            ),
        ),
    },
    (SA147, "error-missing-client-package-has-parent-precedence"): {
        "version": build_eos_version("4.35.5M"),
        "eos_data": sa147_eos_data(version_output(client=None, server="9.9p1"), ""),
        "expected": expected_result(
            AntaTestStatus.ERROR,
            (
                (
                    CLIENT_PACKAGE_ERROR,
                    AntaTestStatus.ERROR,
                    None,
                ),
                (
                    CLIENT_PACKAGE_ERROR,
                    AntaTestStatus.ERROR,
                    None,
                ),
                (SERVER_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_CVE_60001_REMEDIATION),
                (
                    CLIENT_PACKAGE_ERROR,
                    AntaTestStatus.ERROR,
                    None,
                ),
            ),
        ),
    },
    (SA147, "success-fixed-eos-ignores-unneeded-evidence"): {
        "version": build_eos_version("4.35.7M"),
        "eos_data": sa147_eos_data(version_output(eos="4.35.7M", client=None, server=None), "management ssh\n   shutdown"),
        "expected": expected_result(
            AntaTestStatus.SUCCESS,
            (
                (EOS_4_35_7_NOT_AFFECTED, AntaTestStatus.SUCCESS, None),
                (EOS_4_35_7_NOT_AFFECTED, AntaTestStatus.SUCCESS, None),
                (EOS_4_35_7_NOT_AFFECTED, AntaTestStatus.SUCCESS, None),
                (EOS_4_35_7_NOT_AFFECTED, AntaTestStatus.SUCCESS, None),
            ),
        ),
    },
    (SA147, "error-malformed-ssh-state-is-issue-specific"): {
        "version": build_eos_version("4.35.5M"),
        "eos_data": sa147_eos_data(version_output(), "unexpected output"),
        "expected": expected_result(
            AntaTestStatus.ERROR,
            (
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (CLIENT_AFFECTED, AntaTestStatus.FAILURE, EXPECTED_COMMON_REMEDIATION),
                (
                    SSH_STATE_ERROR,
                    AntaTestStatus.ERROR,
                    None,
                ),
                (
                    STRICT_CHECKING_ERROR,
                    AntaTestStatus.ERROR,
                    None,
                ),
            ),
        ),
    },
}


class TestSA147Evidence(unittest.TestCase):
    """Validate package and SSH configuration evidence helpers."""

    def test_openssh_boundaries(self) -> None:
        for version, expected in (
            ("9.9p1", True),
            ("10.3p99", True),
            ("10.4", False),
            ("10.4p1", False),
            ("11.0p1", False),
            ("OpenSSH_9.9", None),
            ("", None),
        ):
            with self.subTest(version=version):
                assert _is_openssh_before_10_4(version) is expected

    def test_extract_package_version(self) -> None:
        command = OpenSshClientVersionFact.commands[0].model_copy()
        command.output = version_output()
        parsed = OpenSshClientVersionFact.parse((command,))
        assert isinstance(parsed, AvailableFact)
        assert parsed.value == OpenSshClientVersionFact("9.9p1")
        assert parsed.source == FactSource(command.command, FactSourceKind.COMMAND)
        command.output = {}
        assert OpenSshClientVersionFact.parse((command,)) == OpenSshClientVersionFact.unavailable(
            FactProblemKind.MISSING, FactSource(command.command, FactSourceKind.COMMAND)
        )
        command.output = version_output(client=99)
        assert OpenSshClientVersionFact.parse((command,)) == OpenSshClientVersionFact.unavailable(
            FactProblemKind.MALFORMED, FactSource(command.command, FactSourceKind.COMMAND)
        )

    def test_ssh_default_and_explicit_states(self) -> None:
        for config, expected in (
            ("", True),
            ("management ssh\n   hostkey client strict-checking", True),
            ("management ssh\n   shutdown", False),
            ("management ssh\n   shutdown\n   vrf MGMT\n      no shutdown", True),
            ("management ssh\n   no shutdown\n   vrf MGMT\n      shutdown", True),
            ("management ssh\n   shutdown\n   vrf MGMT\n      shutdown", False),
            ("unexpected\n   shutdown", None),
            ("management ssh\nshutdown", None),
            ("management ssh\n      shutdown", None),
            ("management ssh\n   shutdown\n   no shutdown", None),
            ("management ssh\n   vrf MGMT\n      shutdown\n      no shutdown", None),
            ("management ssh\n   vrf MGMT\n   vrf MGMT", None),
        ):
            with self.subTest(config=config):
                parsed = _deserialize_ssh_config(config)
                assert (None if parsed is None else _ssh_listener_enabled(parsed)) is expected

    def test_strict_host_key_checking(self) -> None:
        for config, expected in (
            ("management ssh\n   hostkey client strict-checking", True),
            ("management ssh", False),
            ("management ssh\n   no hostkey client strict-checking", False),
            ("unexpected output", None),
            ("management ssh\n   hostkey client strict-checking\n   no hostkey client strict-checking", None),
        ):
            with self.subTest(config=config):
                parsed = _deserialize_ssh_config(config)
                assert (None if parsed is None else _strict_host_key_checking_enabled(parsed)) is expected

    def test_ssh_config_deserialization_is_fact_neutral(self) -> None:
        config = "management ssh\n   shutdown\n   shutdown\n   hostkey client strict-checking\n   vrf MGMT\n      no shutdown"

        parsed = _deserialize_ssh_config(config)

        assert parsed is not None
        assert parsed == _SshConfig(
            global_directives=("shutdown", "shutdown", "hostkey client strict-checking"),
            vrfs=(_SshVrfConfig(name="MGMT", directives=("no shutdown",)),),
        )
        assert _ssh_listener_enabled(parsed) is None
        assert _strict_host_key_checking_enabled(parsed) is True

        command = SshServerFact.commands[0].model_copy()
        command.output = config
        assert SshServerFact.parse((command,)) == SshServerFact.unavailable(
            FactProblemKind.MALFORMED,
            FactSource(command.command, FactSourceKind.COMMAND),
        )

        command = StrictHostKeyCheckingFact.commands[0].model_copy()
        command.output = config
        assert StrictHostKeyCheckingFact.parse((command,)) == StrictHostKeyCheckingFact(MitigationState.EFFECTIVE).available(
            FactSource(command.command, FactSourceKind.COMMAND)
        )

    def test_published_eos_affected_ranges(self) -> None:
        matrices = {
            "CVE-2026-59995 and CVE-2026-59996": (
                CVE_59995_59996_AFFECTED_VERSION_MATRIX,
                (
                    ("4.36.2F", True),
                    ("4.36.3F", False),
                    ("4.35.6M", True),
                    ("4.35.7M", False),
                    ("4.34.8M", True),
                    ("4.34.9M", False),
                    ("4.33.10M", True),
                    ("4.33.11M", False),
                    ("4.32.99M", True),
                    ("4.37.0F", False),
                ),
            ),
            "CVE-2026-60001": (
                CVE_60001_AFFECTED_VERSION_MATRIX,
                (
                    ("4.36.2F", True),
                    ("4.36.3M", False),
                    ("4.35.6M", True),
                    ("4.35.7M", False),
                    ("4.34.8M", True),
                    ("4.34.9M", False),
                    ("4.33.10M", True),
                    ("4.33.11M", False),
                    ("4.32.99M", True),
                    ("4.37.0F", False),
                ),
            ),
            "CVE-2026-60002": (
                CVE_60002_AFFECTED_VERSION_MATRIX,
                (
                    ("4.36.2F", True),
                    ("4.36.3F", False),
                    ("4.35.5M", True),
                    ("4.35.6M", False),
                    ("4.34.7.1M", True),
                    ("4.34.7.99M", True),
                    ("4.34.8M", False),
                    ("4.33.10M", True),
                    ("4.33.11M", False),
                    ("4.32.99M", True),
                    ("4.37.0F", False),
                ),
            ),
        }
        for vulnerabilities, (matrix, versions) in matrices.items():
            for version, expected in versions:
                with self.subTest(vulnerabilities=vulnerabilities, version=version):
                    parsed_version = parse_eos_version(version).unwrap()
                    evaluation = evaluate_version(parsed_version, matrix)
                    assert (evaluation.affected_status is AffectedStatus.AFFECTED) is expected


class TestSA147Assessment(unittest.TestCase):
    """Validate each vulnerability's semantic classification before projection."""

    def test_affected_client_component_is_an_affected_condition(self) -> None:
        result = _assess_client_issue(
            vulnerability_id="CVE-test",
            eos_version=eos_version_fact("4.35.5M"),
            affected_versions=CVE_59995_59996_AFFECTED_VERSION_MATRIX,
            package_version=client_version_fact("9.9p1"),
        )

        assert isinstance(result, AffectedResult)
        condition = result.conditions[0]
        assert isinstance(condition, AffectedComponentVersion)
        assert condition.fact.value == OpenSshClientVersionFact("9.9p1")
        assert result.remediation == EXPECTED_PENDING_REMEDIATION

    def test_client_issue_fixed_inconclusive_and_error_states(self) -> None:
        fixed = _assess_client_issue(
            vulnerability_id="CVE-test",
            eos_version=eos_version_fact("4.35.5M"),
            affected_versions=CVE_60002_AFFECTED_VERSION_MATRIX,
            package_version=client_version_fact("10.4p1"),
        )
        eos_fixed = _assess_client_issue(
            vulnerability_id="CVE-test",
            eos_version=eos_version_fact("4.35.6M"),
            affected_versions=CVE_60002_AFFECTED_VERSION_MATRIX,
            package_version=client_version_fact(None),
        )
        inconclusive = _assess_client_issue(
            vulnerability_id="CVE-test",
            eos_version=eos_version_fact("4.35.5M"),
            affected_versions=CVE_60002_AFFECTED_VERSION_MATRIX,
            package_version=client_version_fact("9.9p1"),
            mitigation=StrictHostKeyCheckingFact(MitigationState.EFFECTIVE).available(SOURCE),
        )
        missing_mitigation = _assess_client_issue(
            vulnerability_id="CVE-test",
            eos_version=eos_version_fact("4.35.5M"),
            affected_versions=CVE_60002_AFFECTED_VERSION_MATRIX,
            package_version=client_version_fact("9.9p1"),
            mitigation=StrictHostKeyCheckingFact.unavailable(FactProblemKind.MALFORMED, SOURCE),
        )
        missing_package = _assess_client_issue(
            vulnerability_id="CVE-test",
            eos_version=eos_version_fact("4.35.5M"),
            affected_versions=CVE_60002_AFFECTED_VERSION_MATRIX,
            package_version=client_version_fact(None),
        )

        assert isinstance(fixed, NotAffectedResult)
        assert isinstance(eos_fixed, NotAffectedResult)
        assert isinstance(inconclusive, InconclusiveResult)
        assert inconclusive.unresolved[0].kind is UnobservableKind.EXTERNAL_STATE
        assert inconclusive.unresolved[0].subject == "SSH server trustworthiness"
        assert inconclusive.remediation == EXPECTED_PENDING_REMEDIATION
        assert isinstance(missing_mitigation, ErrorResult)
        assert isinstance(missing_package, ErrorResult)

    def test_server_issue_states_and_safe_short_circuits(self) -> None:
        def assess(package: str | None, config: str, *, unsupported: bool = False) -> VulnerabilityResult:
            return _assess_server_issue(
                vulnerability_id="CVE-test",
                eos_version=eos_version_fact("4.35.5M"),
                affected_versions=CVE_60001_AFFECTED_VERSION_MATRIX,
                package_version=server_version_fact(package),
                ssh_server=ssh_server_fact(config, unsupported=unsupported),
            )

        assert isinstance(assess(None, "management ssh\n   shutdown"), NotAffectedResult)
        assert isinstance(assess("10.4p1", "", unsupported=True), NotAffectedResult)
        assert isinstance(assess("9.9p1", ""), AffectedResult)
        assert isinstance(assess("9.9p1", "", unsupported=True), ErrorResult)
        assert isinstance(assess("9.9p1", "unexpected output"), ErrorResult)


class TestSA147(unittest.IsolatedAsyncioTestCase):
    """Validate independent vulnerability projection and parent aggregation."""

    async def run_test(
        self,
        *,
        ssh_config: str = "",
        version: dict[str, Any] | None = None,
    ) -> SA147:
        """Run the ANTA test with synthetic EOS output in declaration order."""
        device = OfflineAntaDevice("unit-test")
        detail_output = version if version is not None else version_output()
        eos_version = detail_output.get("version")
        device.version = parse_eos_version(eos_version).unwrap() if isinstance(eos_version, str) else None
        await device.refresh()
        eos_data = sa147_eos_data(detail_output, ssh_config)
        test = cast("Any", SA147)(device=device, eos_data=eos_data)
        await test.test(eos_data=eos_data)
        return test

    async def test_error_atomic_results_preserve_vulnerability_associations(self) -> None:
        test = await self.run_test(version=version_output(client=None, server="9.9p1"))

        assert [_get_atomic_vulnerability_ids(result) for result in test.result.atomic_results] == [
            ("CVE-2026-59995",),
            ("CVE-2026-59996",),
            ("CVE-2026-60001",),
            ("CVE-2026-60002",),
        ]

    async def test_unsupported_optional_ssh_command_is_classified_per_issue(self) -> None:
        device = OfflineAntaDevice("unit-test")
        device.version = parse_eos_version("4.35.5M").unwrap()
        await device.refresh()
        eos_data = sa147_eos_data(version_output(), "")
        test = cast("Any", SA147)(device=device, eos_data=eos_data)
        for command in test.instance_commands[2:]:
            command.output = None
            command.errors = ["This command is not supported on this hardware platform"]
        test.collect = AsyncMock()
        await test.test()

        assert [result.result for result in test.result.atomic_results] == [
            AntaTestStatus.FAILURE,
            AntaTestStatus.FAILURE,
            AntaTestStatus.ERROR,
            AntaTestStatus.ERROR,
        ]
        assert test.result.result is AntaTestStatus.ERROR


@pytest.mark.parametrize("vulnerability_id", ["CVE-2026-59995", "CVE-2026-59996", "CVE-2026-60001", "CVE-2026-60002"])
@pytest.mark.parametrize(
    ("eos", "common_message", "cve_60002_message"),
    [
        (
            "4.36.2F",
            "Upgrade to EOS 4.37.0F or later in the 4.37 train or EOS 4.36.3M or later in the 4.36 train.",
            "Upgrade to EOS 4.37.0F or later in the 4.37 train or EOS 4.36.3M or later in the 4.36 train.",
        ),
        (
            "4.35.5M",
            "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, or EOS 4.35.7M or later in the 4.35 train.",
            "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, or EOS 4.35.6M or later in the 4.35 train.",
        ),
        (
            "4.34.7M",
            (
                "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, "
                "EOS 4.35.7M or later in the 4.35 train, or EOS 4.34.9M or later in the 4.34 train."
            ),
            (
                "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, "
                "EOS 4.35.6M or later in the 4.35 train, or EOS 4.34.8M or later in the 4.34 train."
            ),
        ),
        (
            "4.33.10M",
            (
                "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, "
                "EOS 4.35.7M or later in the 4.35 train, EOS 4.34.9M or later in the 4.34 train, or EOS 4.33.11M or later in the 4.33 train."
            ),
            (
                "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, "
                "EOS 4.35.6M or later in the 4.35 train, EOS 4.34.8M or later in the 4.34 train, or EOS 4.33.11M or later in the 4.33 train."
            ),
        ),
        (
            "4.32.99M",
            (
                "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, "
                "EOS 4.35.7M or later in the 4.35 train, EOS 4.34.9M or later in the 4.34 train, or EOS 4.33.11M or later in the 4.33 train."
            ),
            (
                "Upgrade to EOS 4.37.0F or later in the 4.37 train, EOS 4.36.3M or later in the 4.36 train, "
                "EOS 4.35.6M or later in the 4.35 train, EOS 4.34.8M or later in the 4.34 train, or EOS 4.33.11M or later in the 4.33 train."
            ),
        ),
    ],
    ids=["4.36.2F", "4.35.5M", "4.34.7M", "4.33.10M", "4.32.99M"],
)
async def test_published_upgrade_guidance_for_every_cve(eos: str, vulnerability_id: str, common_message: str, cve_60002_message: str) -> None:
    """Render exact published alternatives for each EOS and vulnerability without relying on result order."""
    device = OfflineAntaDevice("unit-test")
    device.version = parse_eos_version(eos).unwrap()
    await device.refresh()
    eos_data = sa147_eos_data(version_output(eos=eos), "")
    instance = cast("Any", SA147)(device=device, eos_data=eos_data)
    await instance.test(eos_data=eos_data)

    assert len(instance.result.atomic_results) == 4
    atomic_by_cve = {_get_atomic_vulnerability_ids(result): result for result in instance.result.atomic_results}
    atomic = atomic_by_cve[(vulnerability_id,)]
    assert isinstance(atomic, _AdvisoryAtomicTestResult)
    assert atomic.result is AntaTestStatus.FAILURE
    assert atomic.remediation is not None
    expected_message = cve_60002_message if vulnerability_id == "CVE-2026-60002" else common_message
    assert render_remediation_plain(atomic.remediation) == expected_message


@pytest.mark.parametrize(
    ("eos", "fixed"),
    [
        ("4.27.99M", False),
        ("4.28.14M", False),
        ("4.28.14.1M", False),
        ("4.28.15M", True),
        ("4.28.15.1M", True),
        ("4.28.16M", True),
        ("4.29.0F", False),
        ("4.32.99M", False),
    ],
)
@pytest.mark.parametrize("package", ["9.9p1", None])
async def test_4_28_backport_is_specific_to_server_and_ssh_client(eos: str, fixed: bool, package: str | None) -> None:
    """Honor the EOS backport even with older or unavailable packages; keep other CVEs and trains affected."""
    device = OfflineAntaDevice("unit-test")
    device.version = parse_eos_version(eos).unwrap()
    await device.refresh()
    eos_data = sa147_eos_data(version_output(eos=eos, client=package, server=package), "" if package else "unexpected output")
    instance = SA147(device=device, eos_data=eos_data)
    await instance.test()

    for atomic in instance.result.atomic_results:
        assert isinstance(atomic, _AdvisoryAtomicTestResult)
        vulnerability_ids = _get_atomic_vulnerability_ids(atomic)
        assert vulnerability_ids is not None
        vulnerability_id = vulnerability_ids[0]
        backported = vulnerability_id in {"CVE-2026-60001", "CVE-2026-60002"}
        if fixed and backported:
            assert atomic.result is AntaTestStatus.SUCCESS
            assert atomic.messages == [f"The device is not affected because EOS version '{eos}' is outside the affected releases."]
            assert atomic.remediation is None
        elif package is None:
            assert atomic.result is AntaTestStatus.ERROR
            assert "OpenSSH" in atomic.messages[0]
            assert atomic.remediation is None
        else:
            assert atomic.result is AntaTestStatus.FAILURE
            assert f"EOS version '{eos}' is affected" in atomic.messages[0]
            assert atomic.remediation is not None
            guidance = render_remediation_plain(atomic.remediation)
            assert ("EOS 4.28.15M" in guidance) is (backported and device.version.minor <= 28)
