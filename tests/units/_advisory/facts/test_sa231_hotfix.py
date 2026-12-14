# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""SA231 hotfix identity, installation health, and boot persistence."""

from __future__ import annotations

from copy import deepcopy
from typing import Any, cast

import pytest

from anta._advisory.facts.models import AvailableFact, Fact, FactProblemKind, MitigationState, UnavailableFact
from anta._advisory.facts.software import SA231HotfixFact
from tests.units.anta_tests.advisories.sa231_data import BOOT_EXTENSIONS, EXTENSIONS, HOTFIX


def observe(extensions: object, boot: object, errors: tuple[list[str], list[str]] = ([], [])) -> Fact[SA231HotfixFact]:
    """Parse the real pair of native command declarations."""
    commands = tuple(command.model_copy() for command in SA231HotfixFact.commands)
    for command, output, problem in zip(commands, (extensions, boot), errors, strict=True):
        command.output = cast("dict[str, Any] | str | None", output)
        command.errors = problem
    return SA231HotfixFact.parse(commands)


def observe_state(extensions: object, boot: object, errors: tuple[list[str], list[str]] = ([], [])) -> MitigationState:
    """Require available evidence before checking mitigation state."""
    fact = observe(extensions, boot, errors)
    assert isinstance(fact, AvailableFact), fact
    return fact.value.state


def test_captured_hotfix_is_effective() -> None:
    fact = observe(EXTENSIONS, BOOT_EXTENSIONS)
    assert isinstance(fact, AvailableFact)
    assert fact.value.state is MitigationState.EFFECTIVE
    assert fact.source.name == "show boot-extensions"
    assert SA231HotfixFact.extension_name == HOTFIX


@pytest.mark.parametrize(
    "change",
    [{"status": "notInstalled"}, {"status": "forceInstalled"}, {"presence": "absent"}, {"error": True}],
)
def test_unhealthy_or_uninstalled_extension_is_not_effective(change: dict[str, Any]) -> None:
    extensions = deepcopy(EXTENSIONS)
    extensions["extensions"][HOTFIX].update(change)
    assert observe_state(extensions, BOOT_EXTENSIONS) is MitigationState.INEFFECTIVE


def test_installed_but_not_persistent_is_not_effective() -> None:
    assert observe_state(EXTENSIONS, {"extensions": []}) is MitigationState.INEFFECTIVE


def test_unrelated_patch_does_not_match() -> None:
    extensions = deepcopy(EXTENSIONS)
    extensions["extensions"]["unrelated.swix"] = extensions["extensions"].pop(HOTFIX)
    assert observe_state(extensions, BOOT_EXTENSIONS) is MitigationState.INEFFECTIVE


def test_absence_does_not_require_boot_observation() -> None:
    assert observe_state({"extensions": {}}, None, ([], ["permission denied"])) is MitigationState.INEFFECTIVE


@pytest.mark.parametrize("name", ["presence", "error"])
def test_missing_health_observation_is_error(name: str) -> None:
    extensions = deepcopy(EXTENSIONS)
    del extensions["extensions"][HOTFIX][name]
    fact = observe(extensions, BOOT_EXTENSIONS)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is FactProblemKind.MISSING


@pytest.mark.parametrize(("name", "value"), [("presence", False), ("error", "false"), ("status", 1)])
def test_malformed_metadata_is_error(name: str, value: object) -> None:
    extensions = deepcopy(EXTENSIONS)
    extensions["extensions"][HOTFIX][name] = value
    assert isinstance(observe(extensions, BOOT_EXTENSIONS), UnavailableFact)


def test_unknown_presence_is_invalid() -> None:
    """Reject unknown package presence without crediting boot persistence."""
    extensions = deepcopy(EXTENSIONS)
    extensions["extensions"][HOTFIX]["presence"] = "unknown"
    fact = observe(extensions, BOOT_EXTENSIONS)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is FactProblemKind.INVALID
    assert fact.source.name == "show extensions"


@pytest.mark.parametrize("index", [0, 1])
def test_failed_required_command_is_error(index: int) -> None:
    errors: tuple[list[str], list[str]] = (["permission denied"], []) if index == 0 else ([], ["permission denied"])
    fact = observe(EXTENSIONS, BOOT_EXTENSIONS, errors)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is FactProblemKind.COLLECTION_FAILED


@pytest.mark.parametrize("boot", [None, {}, {"extensions": None}, {"extensions": [False]}])
def test_invalid_boot_observation_cannot_establish_persistence(boot: object) -> None:
    assert isinstance(observe(EXTENSIONS, boot), UnavailableFact)
