# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Management HTTP and TLS prerequisites from native revision-1 observations."""

from __future__ import annotations

from copy import deepcopy
from typing import Any, cast

import pytest

from anta._advisory.facts.http import HttpServerServicesFact, HttpsTls13Fact
from anta._advisory.facts.models import AvailableFact, Fact, FactProblemKind, FeatureState, UnavailableFact
from tests.units.anta_tests.advisories.sa231_data import HTTP_SERVER

DEFINITIONS = (HttpServerServicesFact, HttpsTls13Fact)


def observe(
    definition: type[HttpServerServicesFact | HttpsTls13Fact], output: object, errors: list[str] | None = None
) -> Fact[HttpServerServicesFact] | Fact[HttpsTls13Fact]:
    """Exercise the production parser on a private native command wrapper."""
    command = definition.commands[0].model_copy()
    command.output = cast("dict[str, Any] | str | None", output)
    command.errors = errors or []
    return definition.parse((command,))


def observe_state(definition: type[HttpServerServicesFact | HttpsTls13Fact], output: object) -> FeatureState:
    """Require an available observation before checking its feature state."""
    fact = observe(definition, output)
    assert isinstance(fact, AvailableFact), fact
    return fact.value.state


@pytest.mark.parametrize("definition", DEFINITIONS)
def test_captured_http_output(definition: type[HttpServerServicesFact | HttpsTls13Fact]) -> None:
    """The lab observation establishes both necessary feature conditions."""
    fact = observe(definition, HTTP_SERVER)
    assert isinstance(fact, AvailableFact)
    assert fact.value.state is FeatureState.ENABLED
    assert fact.source.name == "show management http-server"


@pytest.mark.parametrize("definition", DEFINITIONS)
@pytest.mark.parametrize("vrf", ["default", "management", "tenant-a"])
@pytest.mark.parametrize("running", [False, True])
def test_running_state_determines_listener_exposure(definition: type[HttpServerServicesFact | HttpsTls13Fact], vrf: str, running: bool) -> None:
    """Follow the advisory's active-server prerequisite in every VRF."""
    output = deepcopy(HTTP_SERVER)
    record = output["vrfs"].pop("default")
    record["httpsServer"]["running"] = running
    output["vrfs"][vrf] = record
    assert observe_state(definition, output) is (FeatureState.ENABLED if running else FeatureState.DISABLED)


@pytest.mark.parametrize("definition", DEFINITIONS)
def test_still_running_listener_is_not_disabled(definition: type[HttpServerServicesFact | HttpsTls13Fact]) -> None:
    """A serving endpoint is not safe merely because configured enablement is false."""
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"]["httpsServer"]["configured"] = False
    assert observe_state(definition, output) is FeatureState.ENABLED


@pytest.mark.parametrize("definition", DEFINITIONS)
@pytest.mark.parametrize("tls", [None, ["1.2"], ["1.3"]])
def test_no_vrfs_is_disabled(definition: type[HttpServerServicesFact | HttpsTls13Fact], tls: list[str] | None) -> None:
    """The advisory's empty native server table establishes no network listeners."""
    output: dict[str, Any] = {"vrfs": {}}
    if tls is not None:
        output["tlsProtocol"] = tls
    assert observe_state(definition, output) is FeatureState.DISABLED


@pytest.mark.parametrize("service", ["http-commands", "openstack", "mcs", "future-service"])
def test_any_enabled_service_can_establish_http_exposure(service: str) -> None:
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"]["services"] = [service]
    assert observe_state(HttpServerServicesFact, output) is FeatureState.ENABLED


def test_http_only_exposes_http2_but_not_tls() -> None:
    output = deepcopy(HTTP_SERVER)
    record = output["vrfs"]["default"]
    record["httpServer"].update(configured=True, running=True)
    record["httpsServer"].update(configured=False, running=False)
    del output["tlsProtocol"]
    assert observe_state(HttpServerServicesFact, output) is FeatureState.ENABLED
    assert observe_state(HttpsTls13Fact, output) is FeatureState.DISABLED


def test_services_are_required_only_by_http2() -> None:
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"]["services"] = []
    assert observe_state(HttpServerServicesFact, output) is FeatureState.DISABLED
    assert observe_state(HttpsTls13Fact, output) is FeatureState.ENABLED
    del output["vrfs"]["default"]["services"]
    assert isinstance(observe(HttpServerServicesFact, output), UnavailableFact)
    assert observe_state(HttpsTls13Fact, output) is FeatureState.ENABLED


def test_services_and_listener_must_share_a_vrf() -> None:
    output = deepcopy(HTTP_SERVER)
    listener = output["vrfs"]["default"]
    service = deepcopy(listener)
    listener["services"] = []
    service["httpsServer"].update(configured=False, running=False)
    output["vrfs"]["service-only"] = service
    assert observe_state(HttpServerServicesFact, output) is FeatureState.DISABLED


@pytest.mark.parametrize("definition", DEFINITIONS)
def test_only_local_listeners_do_not_establish_network_exposure(definition: type[HttpServerServicesFact | HttpsTls13Fact]) -> None:
    output = deepcopy(HTTP_SERVER)
    record = output["vrfs"]["default"]
    record["httpsServer"].update(configured=False, running=False)
    record["localHttpServer"].update(configured=True, running=True)
    record["unixSocketServer"].update(configured=True, running=True)
    assert observe_state(definition, output) is FeatureState.DISABLED


@pytest.mark.parametrize("definition", DEFINITIONS)
@pytest.mark.parametrize("reverse", [False, True])
def test_positive_scope_survives_unrelated_bad_record(definition: type[HttpServerServicesFact | HttpsTls13Fact], reverse: bool) -> None:
    output = deepcopy(HTTP_SERVER)
    items = [("bad", None), *output["vrfs"].items()]
    output["vrfs"] = dict(reversed(items) if reverse else items)
    assert observe_state(definition, output) is FeatureState.ENABLED


@pytest.mark.parametrize("definition", DEFINITIONS)
def test_empty_good_vrf_cannot_hide_malformed_vrf(definition: type[HttpServerServicesFact | HttpsTls13Fact]) -> None:
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"]["httpsServer"].update(configured=False, running=False)
    output["vrfs"]["bad"] = None
    assert isinstance(observe(definition, output), UnavailableFact)


@pytest.mark.parametrize("protocols", [["1.3"], ["1.3", None]])
def test_explicit_tls13_is_enabled(protocols: list[Any]) -> None:
    output = deepcopy(HTTP_SERVER)
    output["tlsProtocol"] = protocols
    assert observe_state(HttpsTls13Fact, output) is FeatureState.ENABLED


@pytest.mark.parametrize("protocols", [["1.2"], ["1.0", "1.1", "1.2"]])
def test_explicit_other_protocols_disable_tls13_only(protocols: list[str]) -> None:
    output = deepcopy(HTTP_SERVER)
    output["tlsProtocol"] = protocols
    assert observe_state(HttpsTls13Fact, output) is FeatureState.DISABLED
    assert observe_state(HttpServerServicesFact, output) is FeatureState.ENABLED


@pytest.mark.parametrize(
    ("protocols", "problem"),
    [
        (None, FactProblemKind.MALFORMED),
        ("1.3", FactProblemKind.MALFORMED),
        ([], FactProblemKind.INVALID),
        (["unknown"], FactProblemKind.INVALID),
        (["TLSv1.3"], FactProblemKind.INVALID),
        ([1.2], FactProblemKind.MALFORMED),
    ],
)
def test_malformed_protocols_do_not_prove_tls_disabled(protocols: object, problem: FactProblemKind) -> None:
    output = deepcopy(HTTP_SERVER)
    output["tlsProtocol"] = protocols
    fact = observe(HttpsTls13Fact, output)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is problem
    assert observe_state(HttpServerServicesFact, output) is FeatureState.ENABLED


def test_missing_protocols_are_not_inferred_from_default_profile() -> None:
    output = deepcopy(HTTP_SERVER)
    del output["tlsProtocol"]
    fact = observe(HttpsTls13Fact, output)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is FactProblemKind.MISSING


@pytest.mark.parametrize("definition", DEFINITIONS)
@pytest.mark.parametrize(
    ("output", "problem"),
    [
        (None, FactProblemKind.MISSING),
        ([], FactProblemKind.MALFORMED),
        ({}, FactProblemKind.MISSING),
        ({"vrfs": None}, FactProblemKind.MALFORMED),
        ({"vrfs": {"": {}}}, FactProblemKind.MALFORMED),
    ],
)
def test_missing_and_malformed_native_observations(definition: type[HttpServerServicesFact | HttpsTls13Fact], output: object, problem: FactProblemKind) -> None:
    fact = observe(definition, output)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is problem


@pytest.mark.parametrize("definition", DEFINITIONS)
@pytest.mark.parametrize(
    ("errors", "problem"),
    [(["permission denied"], FactProblemKind.COLLECTION_FAILED), (["This command is not supported on this hardware platform"], FactProblemKind.UNSUPPORTED)],
)
def test_failed_collection_never_reuses_attached_output(
    definition: type[HttpServerServicesFact | HttpsTls13Fact], errors: list[str], problem: FactProblemKind
) -> None:
    fact = observe(definition, HTTP_SERVER, errors)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is problem


@pytest.mark.parametrize("definition", DEFINITIONS)
def test_required_running_boolean_is_not_guessed(definition: type[HttpServerServicesFact | HttpsTls13Fact]) -> None:
    output = deepcopy(HTTP_SERVER)
    record = output["vrfs"]["default"]
    record["httpsServer"]["configured"] = False
    record["httpsServer"]["running"] = "false"
    assert isinstance(observe(definition, output), UnavailableFact)


@pytest.mark.parametrize("definition", DEFINITIONS)
def test_configured_flag_is_not_required(definition: type[HttpServerServicesFact | HttpsTls13Fact]) -> None:
    """Read operational state without depending on unused configuration metadata."""
    output = deepcopy(HTTP_SERVER)
    del output["vrfs"]["default"]["httpsServer"]["configured"]
    assert observe_state(definition, output) is FeatureState.ENABLED


@pytest.mark.parametrize("definition", DEFINITIONS)
def test_missing_running_state_is_unavailable(definition: type[HttpServerServicesFact | HttpsTls13Fact]) -> None:
    """Do not infer running state from configured enablement."""
    output = deepcopy(HTTP_SERVER)
    del output["vrfs"]["default"]["httpsServer"]["running"]
    fact = observe(definition, output)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is FactProblemKind.MISSING


def test_absent_service_decides_http2_despite_missing_listener_state() -> None:
    """Exclude HTTP/2 exposure when a separate required prerequisite is absent."""
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"] = {"services": []}
    assert observe_state(HttpServerServicesFact, output) is FeatureState.DISABLED


def test_running_http_listener_survives_invalid_https_state() -> None:
    """Preserve proven HTTP/2 exposure while keeping TLS uncertainty separate."""
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"]["httpServer"]["running"] = True
    output["vrfs"]["default"]["httpsServer"] = None
    assert observe_state(HttpServerServicesFact, output) is FeatureState.ENABLED
    assert isinstance(observe(HttpsTls13Fact, output), UnavailableFact)


@pytest.mark.parametrize("services", [None, "http-commands", [""], ["   "], [None]])
def test_malformed_services_is_unavailable(services: object) -> None:
    """Reject malformed services metadata without affecting TLS evaluation."""
    output = deepcopy(HTTP_SERVER)
    output["vrfs"]["default"]["services"] = services
    fact = observe(HttpServerServicesFact, output)
    assert isinstance(fact, UnavailableFact)
    assert fact.problem is FactProblemKind.MALFORMED
    assert observe_state(HttpsTls13Fact, output) is FeatureState.ENABLED
