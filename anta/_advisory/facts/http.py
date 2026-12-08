# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Management HTTP listeners, TLS protocols, and configured service settings."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar

from anta._advisory.facts.models import (
    CommandsFactDefinition,
    Fact,
    FactProblemKind,
    FactSource,
    FactSourceKind,
    FeatureFact,
    FeatureName,
    FeatureRef,
    FeatureState,
    SubFeature,
)
from anta._advisory.optional_commands import OptionalAntaCommand, is_unsupported_optional_command

if TYPE_CHECKING:
    from anta.models import AntaCommand


_DEFAULT_SERVICE_SECTIONS = frozenset({"management api http-commands", "management http-server"})
_GLOBAL_INDENTATION = 3
_HTTP_SERVER_COMMAND = OptionalAntaCommand(command="show management http-server", revision=1, defer_errors=True)


def _http_output(command: AntaCommand) -> Mapping[str, object] | FactProblemKind:
    """Validate collection without turning missing observations into disablement."""
    if problem := _command_problem(command):
        return problem
    if command.output is None:
        return FactProblemKind.MISSING
    return command.output if isinstance(command.output, Mapping) else FactProblemKind.MALFORMED


def _running_listener(record: Mapping[str, object], name: str) -> bool | FactProblemKind:
    """Read whether the network listener is running, as required by SA231."""
    if name not in record:
        return FactProblemKind.MISSING
    listener = record[name]
    if not isinstance(listener, Mapping):
        return FactProblemKind.MALFORMED
    if "running" not in listener:
        return FactProblemKind.MISSING
    running = listener["running"]
    return running if isinstance(running, bool) else FactProblemKind.MALFORMED


def _any_http_state(states: tuple[bool | FactProblemKind, ...]) -> bool | FactProblemKind:
    """Preserve positive scope evidence despite unrelated malformed records."""
    if any(state is True for state in states):
        return True
    return next((state for state in states if isinstance(state, FactProblemKind)), False)


def _both_http_states(*, first: bool | FactProblemKind, second: bool | FactProblemKind) -> bool | FactProblemKind:
    """Preserve an independently decisive absent prerequisite."""
    if first is False or second is False:
        return False
    if isinstance(first, FactProblemKind):
        return first
    return second


def _http_services(record: Mapping[str, object]) -> bool | FactProblemKind:
    """Require an enabled service and a network listener in the same VRF."""
    services = record.get("services")
    service_state: bool | FactProblemKind
    if "services" not in record:
        service_state = FactProblemKind.MISSING
    elif not isinstance(services, list):
        service_state = FactProblemKind.MALFORMED
    elif any(isinstance(service, str) and service.strip() for service in services):
        service_state = True
    else:
        service_state = FactProblemKind.MALFORMED if services else False
    listener_state = _any_http_state(tuple(_running_listener(record, name) for name in ("httpServer", "httpsServer")))
    return _both_http_states(first=service_state, second=listener_state)


def _http_vrfs(output: Mapping[str, object], predicate: Callable[[Mapping[str, object]], bool | FactProblemKind]) -> bool | FactProblemKind:
    """Evaluate all VRFs; no empty or malformed record silently proves safety."""
    if "vrfs" not in output:
        return FactProblemKind.MISSING
    vrfs = output["vrfs"]
    if not isinstance(vrfs, Mapping):
        return FactProblemKind.MALFORMED
    states = tuple(
        predicate(record) if isinstance(name, str) and name and isinstance(record, Mapping) else FactProblemKind.MALFORMED for name, record in vrfs.items()
    )
    return _any_http_state(states)


def _tls13(output: Mapping[str, object]) -> bool | FactProblemKind:
    """Read the allowed protocol set, never infer defaults from missing data."""
    if "tlsProtocol" not in output:
        return FactProblemKind.MISSING
    protocols = output["tlsProtocol"]
    if not isinstance(protocols, list):
        return FactProblemKind.MALFORMED
    if "1.3" in protocols:
        return True
    if not all(isinstance(protocol, str) for protocol in protocols):
        return FactProblemKind.MALFORMED
    if not protocols or any(protocol not in {"1.0", "1.1", "1.2"} for protocol in protocols):
        return FactProblemKind.INVALID
    return False


@dataclass(frozen=True, slots=True)
class HttpServerServicesFact(FeatureFact, CommandsFactDefinition["HttpServerServicesFact"]):
    """A management HTTP service with a running network listener in any VRF."""

    feature: ClassVar[FeatureRef] = SubFeature(FeatureName.HTTP_SERVER, "network services")
    key: ClassVar[str] = "feature.management_http.network_services"
    label: ClassVar[str] = "management HTTP network-service state"
    commands: ClassVar[tuple[AntaCommand, ...]] = (_HTTP_SERVER_COMMAND,)

    @classmethod
    def parse(cls, commands: tuple[AntaCommand, ...]) -> Fact[HttpServerServicesFact]:
        """Normalize listener/service conjunctions within each VRF."""
        (command,) = commands
        source = FactSource(command.command, FactSourceKind.COMMAND)
        output = _http_output(command)
        state = output if isinstance(output, FactProblemKind) else _http_vrfs(output, _http_services)
        if isinstance(state, FactProblemKind):
            return cls.unavailable(state, source)
        return cls(FeatureState.ENABLED if state else FeatureState.DISABLED).available(source)


@dataclass(frozen=True, slots=True)
class HttpsTls13Fact(FeatureFact, CommandsFactDefinition["HttpsTls13Fact"]):
    """A running management HTTPS listener allowing TLSv1.3."""

    feature: ClassVar[FeatureRef] = SubFeature(FeatureName.HTTP_SERVER, "HTTPS with TLSv1.3")
    key: ClassVar[str] = "feature.management_http.https_tls13"
    label: ClassVar[str] = "management HTTPS TLSv1.3 state"
    commands: ClassVar[tuple[AntaCommand, ...]] = (_HTTP_SERVER_COMMAND,)

    @classmethod
    def parse(cls, commands: tuple[AntaCommand, ...]) -> Fact[HttpsTls13Fact]:
        """Keep HTTPS and TLS prerequisites independent of unrelated service data."""
        (command,) = commands
        source = FactSource(command.command, FactSourceKind.COMMAND)
        output = _http_output(command)
        state = (
            output
            if isinstance(output, FactProblemKind)
            else _both_http_states(first=_http_vrfs(output, lambda record: _running_listener(record, "httpsServer")), second=_tls13(output))
        )
        if isinstance(state, FactProblemKind):
            return cls.unavailable(state, source)
        return cls(FeatureState.ENABLED if state else FeatureState.DISABLED).available(source)


def _command_problem(command: AntaCommand) -> FactProblemKind | None:
    """Keep failed or unsupported collection distinct from observed disablement."""
    if is_unsupported_optional_command(command):
        return FactProblemKind.UNSUPPORTED
    return FactProblemKind.COLLECTION_FAILED if command.errors else None


def _default_services_line(line: str, indentation: int) -> FeatureState | FactProblemKind | None:
    """Distinguish a global setting from unrelated arguments containing its name."""
    tokens = line.split()
    if tokens[0] != "default-services" and tokens[:2] not in (["no", "default-services"], ["default", "default-services"]):
        return None
    if indentation != _GLOBAL_INDENTATION or line not in {"default-services", "no default-services"}:
        return FactProblemKind.INVALID
    return FeatureState.ENABLED if line == "default-services" else FeatureState.DISABLED


def _default_services_settings(output: object) -> tuple[FeatureState, ...] | FactProblemKind:
    """Read explicit global flags from both possible full-default carriers."""
    if not isinstance(output, str):
        return FactProblemKind.MISSING if output is None else FactProblemKind.MALFORMED
    sections: set[str] = set()
    settings: dict[str, FeatureState] = {}
    current: str | None = None
    for raw_line in output.splitlines():
        line = raw_line.strip()
        if not line or line == "!":
            continue
        indentation = len(raw_line) - len(raw_line.lstrip())
        if indentation == 0:
            if line not in _DEFAULT_SERVICE_SECTIONS or line in sections:
                return FactProblemKind.MALFORMED
            sections.add(line)
            current = line
            continue
        if current is None:
            return FactProblemKind.MALFORMED
        setting = _default_services_line(line, indentation)
        if isinstance(setting, FactProblemKind):
            return setting
        if setting is None:
            continue
        if current in settings:
            return FactProblemKind.MALFORMED
        settings[current] = setting
    return tuple(settings.values()) if settings else FactProblemKind.MISSING


@dataclass(frozen=True, slots=True)
class EapiEnabledFact(FeatureFact, CommandsFactDefinition["EapiEnabledFact"]):
    """Whether the eAPI service is configured as enabled."""

    feature: ClassVar[FeatureRef] = FeatureName.EAPI
    key: ClassVar[str] = "feature.eapi.enabled"
    label: ClassVar[str] = "eAPI service state"
    commands: ClassVar[tuple[AntaCommand, ...]] = (OptionalAntaCommand(command="show management api http-commands", revision=1, defer_errors=True),)

    @classmethod
    def parse(cls, commands: tuple[AntaCommand, ...]) -> Fact[EapiEnabledFact]:
        """Read the configured service flag without gating it on live listeners."""
        (command,) = commands
        source = FactSource(command.command, FactSourceKind.COMMAND)
        problem = _command_problem(command)
        if problem is not None:
            return cls.unavailable(problem, source)
        output = command.output
        if output is None:
            return cls.unavailable(FactProblemKind.MISSING, source)
        if not isinstance(output, dict):
            return cls.unavailable(FactProblemKind.MALFORMED, source)
        enabled = output.get("enabled")
        if enabled is None:
            return cls.unavailable(FactProblemKind.MISSING, source)
        if not isinstance(enabled, bool):
            return cls.unavailable(FactProblemKind.MALFORMED, source)
        return cls(FeatureState.ENABLED if enabled else FeatureState.DISABLED).available(source)


@dataclass(frozen=True, slots=True)
class HttpDefaultServicesFact(FeatureFact, CommandsFactDefinition["HttpDefaultServicesFact"]):
    """Explicit management HTTP default-service state from full-default configuration."""

    feature: ClassVar[FeatureRef] = SubFeature(FeatureName.HTTP_SERVER, "default services")
    key: ClassVar[str] = "feature.management_http.default_services"
    label: ClassVar[str] = "management HTTP default-service state"
    commands: ClassVar[tuple[AntaCommand, ...]] = (
        OptionalAntaCommand(
            command="show running-config all | section ^management (api http-commands|http-server)",
            ofmt="text",
            defer_errors=True,
        ),
    )

    @classmethod
    def parse(cls, commands: tuple[AntaCommand, ...]) -> Fact[HttpDefaultServicesFact]:
        """Resolve the actual carrier without interpreting an omitted flag as disabled."""
        (command,) = commands
        source = FactSource(command.command, FactSourceKind.COMMAND)
        problem = _command_problem(command)
        if problem is not None:
            return cls.unavailable(problem, source)
        settings = _default_services_settings(command.output)
        if isinstance(settings, FactProblemKind):
            return cls.unavailable(settings, source)
        if len(set(settings)) > 1:
            return cls.unavailable(FactProblemKind.CONTRADICTORY, source, observations=tuple(cls(state) for state in settings))
        return cls(settings[0]).available(source)
