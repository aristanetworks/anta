# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Module related to generic routing tests."""

# Pyright does not understand AntaTest.Input typing
# pyright: reportAttributeAccessIssue=false
from __future__ import annotations

from functools import cache
from ipaddress import IPv4Address, IPv4Interface
from typing import TYPE_CHECKING, Any, ClassVar, Literal

from pydantic import field_validator, model_validator

from anta.custom_types import PositiveInteger
from anta.decorators import deprecated_test_class
from anta.input_models.routing.generic import IPv4RouteEntry, RoutingTableSizeVRF
from anta.models import AntaCommand, AntaTemplate, AntaTest
from anta.result_manager.models import AntaTestStatus
from anta.tools import get_item, get_value

if TYPE_CHECKING:
    from typing import Self


class VerifyRoutingProtocolModel(AntaTest):
    """Verifies the configured routing protocol model.

    Expected Results
    ----------------
    * Success: The test will pass if the configured routing protocol model is the one we expect.
    * Failure: The test will fail if the configured routing protocol model is not the one we expect.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyRoutingProtocolModel:
            model: multi-agent
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show ip route summary", revision=3)]

    class Input(AntaTest.Input):
        """Input model for the VerifyRoutingProtocolModel test."""

        model: Literal["multi-agent", "ribd"] = "multi-agent"
        """Expected routing protocol model. Defaults to `multi-agent`."""

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyRoutingProtocolModel."""
        command_output = self.instance_commands[0].json_output
        configured_model = command_output["protoModelStatus"]["configuredProtoModel"]
        operating_model = command_output["protoModelStatus"]["operatingProtoModel"]
        if configured_model == operating_model == self.inputs.model:
            self.result.is_success()
        else:
            self.result.is_failure(f"Routing model is misconfigured - Expected: {self.inputs.model} Actual: {operating_model}")


class VerifyRoutingTableSize(AntaTest):
    """Verifies the size of the IP routing table.

    By default, verifies the total number of routes in the default VRF is between `minimum` and `maximum`.
    Additional VRFs and specific route sources (e.g. `bgp`, `ospf`) can be provided,
    with optional per-route source `minimum` and `maximum` overrides.

    Expected Results
    ----------------
    * Success: The test will pass if the routing table size of all route sources is between the provided minimum and maximum values.
    * Failure: The test will fail if the routing table size of a route source is not between the provided minimum and maximum values,
    or a specified VRF is not configured on the device.


    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyRoutingTableSize:
            minimum: 2
            maximum: 20
        - VerifyRoutingTableSize:
            minimum: 1
            maximum: 100
            vrfs:
              - vrf: default
              - vrf: MGMT
                route_sources:
                  - source: static
                    maximum: 10
              - vrf: EVPN_TENANT_A
                route_sources:
                  - source: bgp
                    minimum: 200
                    maximum: 1000
    ```
    """

    _ROUTE_SOURCES: ClassVar[dict[str, str]] = {
        "total_routes": "totalRoutes",
        "connected": "connected",
        "static": "static",
        "bgp": "bgpCounts.bgpTotal",
        "ospf": "ospfCounts.ospfTotal",
        "ospfv3": "ospfv3Counts.ospfv3Total",
        "isis": "isisCounts.isisTotal",
    }

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show ip route vrf all summary", revision=3)]
    _atomic_support: ClassVar[bool] = True

    class Input(AntaTest.Input):
        """Input model for the VerifyRoutingTableSize test."""

        minimum: PositiveInteger
        """Expected minimum number of routes. Inherited by `vrfs` entries that do not override it."""
        maximum: PositiveInteger
        """Expected maximum number of routes. Inherited by `vrfs` entries that do not override it."""
        vrfs: list[RoutingTableSizeVRF] | None = None
        """List of VRFs to verify. If not provided, total routes in VRF `default` are verified."""

        @model_validator(mode="before")
        @classmethod
        def inject_global_bounds(cls, data: Any) -> Any:  # noqa: ANN401
            """Inject global minimum/maximum into route sources and populate defaults for vrfs/route_sources."""
            if not isinstance(data, dict):
                return data

            global_min = data.get("minimum")
            global_max = data.get("maximum")

            # Let Pydantic handle the missing required field error cleanly
            if global_min is None or global_max is None:
                return data

            # Default to checking total routes in the default VRF
            if data.get("vrfs") is None:
                data["vrfs"] = [{"vrf": "default"}]

            vrf: dict[str, Any]
            for vrf in data["vrfs"]:
                if not isinstance(vrf, dict):
                    continue
                if "route_sources" not in vrf:
                    vrf["route_sources"] = [{"source": "total_routes"}]
                # Inherit global bounds into route sources that don't override them
                for route_source in vrf["route_sources"]:
                    if isinstance(route_source, dict):
                        route_source.setdefault("minimum", global_min)
                        route_source.setdefault("maximum", global_max)

            return data

        @model_validator(mode="after")
        def check_min_max(self) -> Self:
            """Validate that global minimum is not greater than maximum."""
            if self.minimum > self.maximum:
                msg = f"Minimum {self.minimum} is greater than maximum {self.maximum}"
                raise ValueError(msg)
            return self

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyRoutingTableSize."""
        self.result.is_success()
        command_output = self.instance_commands[0].json_output

        for vrf_entry in self.inputs.vrfs:
            vrf_data = command_output["vrfs"].get(vrf_entry.vrf)

            for route_source in vrf_entry.route_sources:
                result = self.result.add(description=f"{vrf_entry} {route_source}", status=AntaTestStatus.SUCCESS)

                if vrf_data is None:
                    result.is_failure("VRF not configured")
                    continue

                actual = int(get_value(vrf_data, self._ROUTE_SOURCES[route_source.source], default=0))

                if actual < route_source.minimum:
                    result.is_failure(f"Routes below minimum - Expected: >= {route_source.minimum} Actual: {actual}")
                if actual > route_source.maximum:
                    result.is_failure(f"Routes above maximum - Expected: <= {route_source.maximum} Actual: {actual}")


@deprecated_test_class(new_tests=["VerifyIPv4RoutePresencePerPrefix", "VerifyIPv4RoutePresencePerVRF"], removal_in_version="v2.0.0")
class VerifyRoutingTableEntry(AntaTest):
    """(Deprecated) Verifies that the provided routes are present in the routing table of a specified VRF.

    Expected Results
    ----------------
    * Success: The test will pass if the provided routes are present in the routing table.
    * Failure: The test will fail if one or many provided routes are missing from the routing table.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyRoutingTableEntry:
            vrf: default
            routes:
              - 10.1.0.1
              - 10.1.0.2
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [
        AntaTemplate(template="show ip route vrf {vrf} {route}", revision=4),
        AntaTemplate(template="show ip route vrf {vrf}", revision=4),
    ]

    class Input(AntaTest.Input):
        """Input model for the VerifyRoutingTableEntry test."""

        vrf: str = "default"
        """VRF context. Defaults to `default` VRF."""
        routes: list[IPv4Address]
        """List of routes to verify."""
        collect: Literal["one", "all"] = "one"
        """Route collect behavior: one=one route per command, all=all routes in vrf per command. Defaults to `one`"""

    def render(self, template: AntaTemplate) -> list[AntaCommand]:
        """Render the template for the input vrf."""
        if template == VerifyRoutingTableEntry.commands[0] and self.inputs.collect == "one":
            return [template.render(vrf=self.inputs.vrf, route=route) for route in self.inputs.routes]

        if template == VerifyRoutingTableEntry.commands[1] and self.inputs.collect == "all":
            return [template.render(vrf=self.inputs.vrf)]

        return []

    @staticmethod
    @cache
    def ip_interface_ip(route: str) -> IPv4Address:
        """Return the IP address of the provided ip route with mask."""
        return IPv4Interface(route).ip

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyRoutingTableEntry."""
        commands_output_route_ips = set()

        for command in self.instance_commands:
            command_output_vrf = command.json_output["vrfs"][self.inputs.vrf]
            commands_output_route_ips |= {self.ip_interface_ip(route) for route in command_output_vrf["routes"]}

        missing_routes = [str(route) for route in self.inputs.routes if route not in commands_output_route_ips]

        if not missing_routes:
            self.result.is_success()
        else:
            self.result.is_failure(f"The following route(s) are missing from the routing table of VRF {self.inputs.vrf}: {', '.join(missing_routes)}")


class VerifyIPv4RouteType(AntaTest):
    """Verifies the route-type of the IPv4 prefixes.

    This test performs the following checks for each IPv4 route:

      1. Verifies that the specified VRF is configured.
      2. Verifies that the specified IPv4 route exists in the configuration.
      3. Verifies that the specified IPv4 route is of the expected type.

    Expected Results
    ----------------
    * Success: If all of the following conditions are met:
        - All the specified VRFs are configured.
        - All the specified IPv4 routes are found.
        - All the specified IPv4 routes are of the expected type.
    * Failure: If any of the following occur:
        - A specified VRF is not configured.
        - A specified IPv4 route is not found.
        - Any specified IPv4 route is not of the expected type.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyIPv4RouteType:
            routes_entries:
              - prefix: 10.10.0.1/32
                vrf: default
                route_type: eBGP
              - prefix: 10.100.0.12/31
                vrf: default
                route_type: connected
              - prefix: 10.100.1.5/32
                vrf: default
                route_type: iBGP
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show ip route vrf all", revision=4)]

    class Input(AntaTest.Input):
        """Input model for the VerifyIPv4RouteType test."""

        routes_entries: list[IPv4RouteEntry]
        """List of IPv4 route(s)."""

        @field_validator("routes_entries")
        @classmethod
        def validate_routes_entries(cls, routes_entries: list[IPv4RouteEntry]) -> list[IPv4RouteEntry]:
            """Validate that 'route_type' field is provided in each BGP route entry."""
            for entry in routes_entries:
                if entry.route_type is None:
                    msg = f"{entry} 'route_type' field missing in the input"
                    raise ValueError(msg)
            return routes_entries

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIPv4RouteType."""
        self.result.is_success()
        output = self.instance_commands[0].json_output

        # Iterating over the all routes entries mentioned in the inputs.
        for entry in self.inputs.routes_entries:
            prefix = str(entry.prefix)
            vrf = entry.vrf
            expected_route_type = entry.route_type

            # Verifying that on device, expected VRF is configured.
            if (routes_details := get_value(output, f"vrfs.{vrf}.routes")) is None:
                self.result.is_failure(f"{entry} - VRF not configured")
                continue

            # Verifying that the expected IPv4 route is present or not on the device
            if (route_data := routes_details.get(prefix)) is None:
                self.result.is_failure(f"{entry} - Route not found")
                continue

            # Verifying that the specified IPv4 routes are of the expected type.
            if expected_route_type != (actual_route_type := route_data.get("routeType")):
                self.result.is_failure(f"{entry} - Incorrect route type - Expected: {expected_route_type} Actual: {actual_route_type}")


class VerifyIPv4RouteNextHops(AntaTest):
    """Verifies the next-hops of the IPv4 prefixes.

    This test performs the following checks for each IPv4 prefix:

      1. Verifies the specified IPv4 route exists in the routing table.
      2. For each specified next-hop:
          - Verifies a path with matching next-hop exists.
          - Supports `strict: True` to verify that routes must be learned exclusively via the exact next-hops specified.

    Expected Results
    ----------------
    * Success: The test will pass if routes exist with paths matching the expected next-hops.
    * Failure: The test will fail if:
        - A route entry is not found for given IPv4 prefixes.
        - A path with specified next-hop is not found.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyIPv4RouteNextHops:
            route_entries:
                - prefix: 10.10.0.1/32
                  vrf: default
                  strict: false
                  nexthops:
                    - 10.100.0.8
                    - 10.100.0.10
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show ip route vrf all", revision=4)]

    class Input(AntaTest.Input):
        """Input model for the VerifyIPv4RouteNextHops test."""

        route_entries: list[IPv4RouteEntry]
        """List of IPv4 route(s)."""

        @field_validator("route_entries")
        @classmethod
        def validate_route_entries(cls, route_entries: list[IPv4RouteEntry]) -> list[IPv4RouteEntry]:
            """Validate that 'nexthops' field is provided in each route entry."""
            for entry in route_entries:
                if entry.nexthops is None:
                    msg = f"{entry} 'nexthops' field missing in the input"
                    raise ValueError(msg)
            return route_entries

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIPv4RouteNextHops."""
        self.result.is_success()

        output = self.instance_commands[0].json_output

        for entry in self.inputs.route_entries:
            # Verify if the prefix exists in route table
            if (route_data := get_value(output, f"vrfs..{entry.vrf}..routes..{entry.prefix}", separator="..")) is None:
                self.result.is_failure(f"{entry} - prefix not found")
                continue

            # Verify the nexthop addresses
            actual_nexthops = sorted(["Directly connected" if (next_hop := route.get("nexthopAddr")) == "" else next_hop for route in route_data["vias"]])
            expected_nexthops = sorted([str(nexthop) for nexthop in entry.nexthops])

            if entry.strict and expected_nexthops != actual_nexthops:
                exp_nexthops = ", ".join(expected_nexthops)
                self.result.is_failure(f"{entry} - List of next-hops not matching - Expected: {exp_nexthops} Actual: {', '.join(actual_nexthops)}")
                continue

            for nexthop in entry.nexthops:
                if not get_item(route_data["vias"], "nexthopAddr", str(nexthop)):
                    self.result.is_failure(f"{entry} Nexthop: {nexthop} - Route not found")


class VerifyRoutingStatus(AntaTest):
    """Verifies the routing status for IPv4/IPv6 unicast, multicast, and IPv6 interfaces (RFC5549).

    Expected Results
    ----------------
    * Success: The test will pass if the routing status is correct.
    * Failure: The test will fail if the routing status doesn't match the expected configuration.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyRoutingStatus:
           ipv4_unicast: True
           ipv6_unicast: True
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show ip", revision=1)]

    class Input(AntaTest.Input):
        """Input model for the VerifyRoutingStatus test."""

        ipv4_unicast: bool = False
        """IPv4 unicast routing status."""
        ipv6_unicast: bool = False
        """IPv6 unicast routing status."""
        ipv4_multicast: bool = False
        """IPv4 multicast routing status."""
        ipv6_multicast: bool = False
        """IPv6 multicast routing status."""
        ipv6_interfaces: bool = False
        """IPv6 interface forwarding status."""

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyRoutingStatus."""
        self.result.is_success()
        command_output = self.instance_commands[0].json_output
        actual_routing_status: dict[str, Any] = {
            "ipv4_unicast": command_output["v4RoutingEnabled"],
            "ipv6_unicast": command_output["v6RoutingEnabled"],
            "ipv4_multicast": get_value(command_output, "multicastRouting.ipMulticastEnabled", default=False),
            "ipv6_multicast": get_value(command_output, "multicastRouting.ip6MulticastEnabled", default=False),
            "ipv6_interfaces": command_output.get("v6IntfForwarding", False),
        }

        for input_key, value in self.inputs:
            if input_key in actual_routing_status and value != actual_routing_status[input_key]:
                route_type = " ".join([{"ipv4": "IPv4", "ipv6": "IPv6"}.get(part, part) for part in input_key.split("_")])
                self.result.is_failure(f"{route_type} routing enabled status mismatch - Expected: {value} Actual: {actual_routing_status[input_key]}")


class VerifyIPv4RoutePresencePerPrefix(AntaTest):
    """Verifies that the provided IPv4 prefixes are present in the routing table.

    !!! note
        This test performs the same verifications as `VerifyIPv4RoutePresencePerVRF` but is more efficient for devices with large routing tables.

    !!! tip
        The optimal test depends on the routing table size and number of prefixes to verify. Benchmark both to find the best fit.

    Expected Results
    ----------------
    * Success: If all the specified IPv4 prefixes are found.
    * Failure: If any specified IPv4 prefix is not found in the routing table.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyIPv4RoutePresencePerPrefix:
            route_entries:
              - prefix: 10.10.0.1/32
                vrf: default
              - prefix: 10.100.0.12/31
                vrf: MGMT
              - prefix: 10.100.1.5/32
                vrf: data
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaTemplate(template="show ip route vrf {vrf} {prefix}", revision=4)]
    _atomic_support: ClassVar[bool] = True

    class Input(AntaTest.Input):
        """Input model for the VerifyIPv4RoutePresencePerPrefix test."""

        route_entries: list[IPv4RouteEntry]
        """List of IPv4 route entries to verify."""

    def render(self, template: AntaTemplate) -> list[AntaCommand]:
        """Render the template for each route entry in the input list."""
        return [template.render(vrf=entry.vrf, prefix=str(entry.prefix)) for entry in self.inputs.route_entries]

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIPv4RoutePresencePerPrefix."""
        self.result.is_success()

        # Iterating over the all routes entries mentioned in the inputs
        for command, entry in zip(self.instance_commands, self.inputs.route_entries, strict=False):
            # Atomic result
            result = self.result.add(description=f"{entry}", status=AntaTestStatus.SUCCESS)

            prefix = str(entry.prefix)
            vrf = entry.vrf
            routes_details = get_value(command.json_output, f"vrfs.{vrf}.routes", {})

            # Verifying that the expected IPv4 prefix is present or not in the routing table
            if prefix not in routes_details:
                result.is_failure("Route not found")


class VerifyIPv4RoutePresencePerVRF(AntaTest):
    """Verifies that the provided IPv4 prefixes are present in the routing table.

    !!! note
        This test performs the same verifications as `VerifyIPv4RoutePresencePerPrefix` but is more efficient for devices with small routing tables.

    !!! tip
        The optimal test depends on the routing table size and number of prefixes to verify. Benchmark both to find the best fit.

    Expected Results
    ----------------
    * Success: If all the specified IPv4 prefixes are found.
    * Failure: If any specified IPv4 prefixes is not found in the routing table.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyIPv4RoutePresencePerVRF:
            route_entries:
              - prefix: 10.10.0.1/32
                vrf: default
              - prefix: 10.100.0.12/31
                vrf: MGMT
              - prefix: 10.100.1.5/32
                vrf: data
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaTemplate(template="show ip route vrf {vrf}", revision=4)]
    _atomic_support: ClassVar[bool] = True

    class Input(AntaTest.Input):
        """Input model for the VerifyIPv4RoutePresencePerVRF test."""

        route_entries: list[IPv4RouteEntry]
        """List of IPv4 route entries to verify."""

    def render(self, template: AntaTemplate) -> list[AntaCommand]:
        """Render the template for each route entry in the input list."""
        vrfs = [entry.vrf for entry in self.inputs.route_entries]
        return [template.render(vrf=vrf) for vrf in dict.fromkeys(vrfs)]

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIPv4RoutePresencePerVRF."""
        self.result.is_success()
        command_output = {command.params.vrf: command.json_output for command in self.instance_commands}

        # Iterating over the all routes entries mentioned in the inputs
        for entry in self.inputs.route_entries:
            # Atomic result
            result = self.result.add(description=f"{entry}", status=AntaTestStatus.SUCCESS)

            vrf = entry.vrf
            prefix = str(entry.prefix)
            route_output = command_output[vrf]
            routes_details = get_value(route_output, f"vrfs.{vrf}.routes", {})

            # Verifying that the expected IPv4 prefix is present or not in the routing table
            if prefix not in routes_details:
                result.is_failure("Route not found")


class VerifyRouteMapSanity(AntaTest):
    """Verifies there are no route-map config-sanity inconsistencies.

    Expected Results
    ----------------
    * Success: The test will pass if the command reports no route-map configuration sanity issues.
    * Failure: The test will fail if any route-map is included in the configuration sanity output.

    Examples
    --------
    ```yaml
    anta.tests.routing:
      generic:
        - VerifyRouteMapSanity:
    ```
    """

    categories: ClassVar[list[str]] = ["routing"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show route-map config-sanity", revision=5)]
    _atomic_support: ClassVar[bool] = True

    _REFERENCE_TYPES: ClassVar[dict[str, str]] = {
        "accessList": "AccessList",
        "asPathList": "AS-path list",
        "prefixList": "Prefix-list",
        "ipv6PrefixList": "IPv6 prefix-list",
        "ipAddrDynamicPrefixList": "Dynamic prefix-list",
        "ipv6AddrDynamicPrefixList": "IPv6 dynamic prefix-list",
        "routerIdPrefixList": "Router-ID prefix-list",
        "routeTagSet": "Tag set",
        "aggregateAttributes": "Aggregate-attributes route-map",
        "community": "Community",
        "largeCommunity": "Large community",
        "extCommunity": "Extended community",
        "communityAddOrReplace": "Community",
        "communityDelete": "Community-list (delete)",
        "communityFilter": "Community-list (filter)",
        "extCommunityFilter": "Extended community-list (filter)",
        "largeCommunityFilter": "Large community-list (filter)",
        "name": "Sub-route-map",
    }

    def _get_match_reference_messages(self, match_rules: dict[str, Any]) -> list[str]:
        """Return failure messages for named match references retained by config-sanity.

        EOS removes valid named references from this diagnostic model. Community-list
        names are handled separately since their presence alone does not indicate a failure.
        """
        messages = [
            f"{self._REFERENCE_TYPES[rule]} {reference} is undefined"
            for rule in (
                "accessList",
                "asPathList",
                "prefixList",
                "ipv6PrefixList",
                "ipAddrDynamicPrefixList",
                "ipv6AddrDynamicPrefixList",
                "routerIdPrefixList",
                "routeTagSet",
            )
            if (reference := match_rules.get(rule))
        ]
        if reference := match_rules.get("aggregation", {}).get("aggregateAttributes"):
            messages.append(f"{self._REFERENCE_TYPES['aggregateAttributes']} {reference} is undefined")
        return messages

    def _get_reference_messages(self, entry: dict[str, Any]) -> list[str]:
        """Return failure messages for undefined references, ignored set entries, and continue targets."""
        messages: list[str] = []
        for rule_group in ("matchRules", "setRules", "subRouteMap"):
            for rule, debug_info in entry.get(rule_group, {}).get("debugInfo", {}).items():
                clause = {"matchRules": "Match ", "setRules": "Set "}.get(rule_group, "")
                reference_type = f"{clause}{self._REFERENCE_TYPES.get(rule, rule)}"
                if "undefined" in debug_info:
                    messages.append(f"{reference_type} {debug_info['undefined']} is undefined")
                if rule_group == "setRules" and "ignored" in debug_info:
                    messages.append(f"{reference_type} {debug_info['ignored']} is ignored")
        messages.extend(self._get_match_reference_messages(entry.get("matchRules", {})))
        if entry.get("continueClause"):
            target = entry.get("continueSeqno", "next sequence")
            messages.append(f"continue target {target} is undefined")
        return messages

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyRouteMapSanity."""
        command_output = self.instance_commands[0].json_output
        route_maps = command_output.get("routeMaps", {})
        if not route_maps:
            self.result.is_success()
            return

        for name, route_map in route_maps.items():
            # EOS only returns route-maps with sanity issues. Default to failure to avoid passing unsupported checks.
            result = self.result.add(description=f"Route-Map: {name}", status=AntaTestStatus.FAILURE)
            for sequence, entry in route_map.get("entries", {}).items():
                if not (messages := self._get_reference_messages(entry)):
                    result.is_failure(f"Sequence: {sequence} - Configuration sanity issue detected")
                    continue
                for message in messages:
                    result.is_failure(f"Sequence: {sequence} - {message}")
