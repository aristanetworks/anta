# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Module related to EVPN tests."""

# Pyright does not understand AntaTest.Input typing
# pyright: reportAttributeAccessIssue=false
from __future__ import annotations

import re
from dataclasses import dataclass, field
from ipaddress import IPv4Address
from typing import TYPE_CHECKING, Any, ClassVar

from pydantic import BaseModel, Field, field_validator

from anta.custom_types import VlanId, Vni
from anta.input_models.evpn import EVPNPath, EVPNRoute, EVPNType5Prefix
from anta.models import AntaCommand, AntaTemplate, AntaTest
from anta.result_manager.models import AntaTestStatus

if TYPE_CHECKING:
    from anta.result_manager.models import AtomicTestResult

_ENCAP_MINIMUM_FIELDS = 4
_ENCAP_GROUP_COLUMN = 3
_DECAP_COLUMNS = ("interface", "group", "source")
_DECAP_INTERFACE_PATTERN = re.compile(r"^(?:Ethernet|Et|Port-Channel|Po|Vlan|Loopback|Management|Tunnel)\S*$", re.IGNORECASE)
_MROUTE_GROUP_PATTERN = re.compile(r"^\s*(?P<group>\d{1,3}(?:\.\d{1,3}){3})\s*$")
_MROUTE_SOURCE_FIELD_COUNT = 3
_MROUTE_INCOMING_PATTERN = re.compile(r"^\s*Incoming interface:\s*(?P<interface>\S+)\s*$", re.IGNORECASE)
_MROUTE_JOINED_PATTERN = re.compile(r"^\s*Upstream joined state:\s*(?P<state>\S+)\s*$", re.IGNORECASE)
_MROUTE_INTERFACE_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9/_.:-]*\*?")
_SPMSI_VNI_PATTERN = re.compile(r"\bVNI:\s*(\d+)\b", re.IGNORECASE)
_SPMSI_GROUP_PATTERN = re.compile(r"\bGroup:\s*(\d{1,3}(?:\.\d{1,3}){3})\b", re.IGNORECASE)
_IPV4_ADDRESS_PATTERN = re.compile(r"\b(\d{1,3}(?:\.\d{1,3}){3})\b")


@dataclass
class _PIMRoute:
    """Parsed source-specific multicast route details."""

    group: IPv4Address
    source: IPv4Address
    incoming_interface: str | None = None
    outgoing_interfaces: set[str] = field(default_factory=set)
    joined_state: str | None = None


class VerifyEVPNType5Routes(AntaTest):
    """Verifies EVPN Type-5 routes for given IP prefixes and VNIs.

    It supports multiple levels of verification based on the provided input:

    1.  **Prefix/VNI only:** Verifies there is at least one 'active' and 'valid' path across all
        Route Distinguishers (RDs) learning the given prefix and VNI.
    2.  **Specific Routes (RD/Domain):** Verifies that routes matching the specified RDs and domains
        exist for the prefix/VNI. For each specified route, it checks if at least one of its paths
        is 'active' and 'valid'.
    3.  **Specific Paths (Nexthop/Route Targets):** Verifies that specific paths exist within a
        specified route (RD/Domain). For each specified path criteria (nexthop and optional route targets),
        it finds all matching paths received from the peer and checks if at least one of these
        matching paths is 'active' and 'valid'. The route targets check ensures all specified RTs
        are present in the path's extended communities (subset check).

    Expected Results
    ----------------
    * Success:
        - If only prefix/VNI is provided: The prefix/VNI exists in the EVPN table
          and has at least one active and valid path across all RDs.
        - If specific routes are provided: All specified routes (by RD/Domain) are found,
          and each has at least one active and valid path (if paths are not specified for the route).
        - If specific paths are provided: All specified routes are found, and for each specified path criteria (nexthop/RTs),
          at least one matching path exists and is active and valid.
    * Failure:
        - No EVPN Type-5 routes are found for the given prefix/VNI.
        - A specified route (RD/Domain) is not found.
        - No active and valid path is found when required (either globally for the prefix, per specified route, or per specified path criteria).
        - A specified path criteria (nexthop/RTs) does not match any received paths for the route.

    Examples
    --------
    ```yaml
    anta.tests.evpn:
      - VerifyEVPNType5Routes:
          prefixes:
            # At least one active/valid path across all RDs
            - address: 192.168.10.0/24
              vni: 10
            # Specific routes each has at least one active/valid path
            - address: 192.168.20.0/24
              vni: 20
              routes:
                - rd: "10.0.0.1:20"
                  domain: local
                - rd: "10.0.0.2:20"
                  domain: remote
            # At least one active/valid path matching the nexthop
            - address: 192.168.30.0/24
              vni: 30
              routes:
                - rd: "10.0.0.1:30"
                  domain: local
                  paths:
                    - nexthop: 10.1.1.1
            # At least one active/valid path matching nexthop and specific RTs
            - address: 192.168.40.0/24
              vni: 40
              routes:
                - rd: "10.0.0.1:40"
                  domain: local
                  paths:
                    - nexthop: 10.1.1.1
                      route_targets:
                        - "40:40"
    ```
    """

    categories: ClassVar[list[str]] = ["bgp"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaTemplate(template="show bgp evpn route-type ip-prefix {address} vni {vni}", revision=2)]

    class Input(AntaTest.Input):
        """Input model for the VerifyEVPNType5Routes test."""

        prefixes: list[EVPNType5Prefix]
        """List of EVPN Type-5 prefixes to verify."""

    def render(self, template: AntaTemplate) -> list[AntaCommand]:
        """Render the template for each EVPN Type-5 prefix in the input list."""
        return [template.render(address=str(prefix.address), vni=prefix.vni) for prefix in self.inputs.prefixes]

    # NOTE: The following static methods can be moved at the module level if needed for other EVPN tests
    @staticmethod
    def _get_all_paths(evpn_routes_data: dict[str, Any]) -> list[dict[str, Any]]:
        """Extract all 'evpnRoutePaths' from the entire 'evpnRoutes' dictionary."""
        all_paths = []
        for route_data in evpn_routes_data.values():
            all_paths.extend(route_data["evpnRoutePaths"])
        return all_paths

    @staticmethod
    def _find_route(evpn_routes_data: dict[str, Any], rd_to_find: str, domain_to_find: str) -> dict[str, Any] | None:
        """Find the specific route block for a given RD and domain."""
        for route_data in evpn_routes_data.values():
            if route_data["routeKeyDetail"].get("rd") == rd_to_find and route_data["routeKeyDetail"].get("domain") == domain_to_find:
                return route_data
        return None

    @staticmethod
    def _find_paths(paths: list[dict[str, Any]], nexthop: str, route_targets: list[str] | None = None) -> list[dict[str, Any]]:
        """Find all matching paths for a given nexthop and RTs."""
        route_targets = [f"Route-Target-AS:{rt}" for rt in route_targets] if route_targets is not None else []
        return [path for path in paths if path["nextHop"] == nexthop and set(route_targets).issubset(set(path["routeDetail"]["extCommunities"]))]

    @staticmethod
    def _has_active_valid_path(paths: list[dict[str, Any]]) -> bool:
        """Check if any path in the list is active and valid."""
        return any(path["routeType"]["active"] and path["routeType"]["valid"] for path in paths)

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyEVPNType5Routes."""
        self.result.is_success()

        for command, prefix_input in zip(self.instance_commands, self.inputs.prefixes, strict=False):
            # Verify that the prefix is in the BGP EVPN table
            evpn_routes_data = command.json_output.get("evpnRoutes")
            if not evpn_routes_data:
                self.result.is_failure(f"{prefix_input} - No EVPN Type-5 routes found")
                continue

            # Delegate verification logic for this prefix
            self._verify_routes_for_prefix(prefix_input, evpn_routes_data)

    def _verify_routes_for_prefix(self, prefix_input: EVPNType5Prefix, evpn_routes_data: dict[str, Any]) -> None:
        """Verify EVPN routes for an input prefix."""
        # Case: routes not provided for the prefix, check that at least one EVPN Type-5 route
        # has at least one active and valid path across all learned routes from all RDs combined
        if prefix_input.routes is None:
            all_paths = self._get_all_paths(evpn_routes_data)
            if not self._has_active_valid_path(all_paths):
                self.result.is_failure(f"{prefix_input} - No active and valid path found across all RDs")
            return

        # Case: routes *is* provided, check each specified route
        for route_input in prefix_input.routes:
            # Try to find a route with matching RD and domain
            route_data = self._find_route(evpn_routes_data, route_input.rd, route_input.domain)
            if route_data is None:
                self.result.is_failure(f"{prefix_input} {route_input} - Route not found")
                continue

            # Route found, now check its paths based on route_input criteria
            self._verify_paths_for_route(prefix_input, route_input, route_data)

    def _verify_paths_for_route(self, prefix_input: EVPNType5Prefix, route_input: EVPNRoute, route_data: dict[str, Any]) -> None:
        """Verify paths for a specific EVPN route (route_data) based on route_input criteria."""
        route_paths = route_data["evpnRoutePaths"]

        # Case: paths not provided for the route, check that at least one path is active/valid
        if route_input.paths is None:
            if not self._has_active_valid_path(route_paths):
                self.result.is_failure(f"{prefix_input} {route_input} - No active and valid path found")
            return

        # Case: paths *is* provided, check each specified path criteria
        for path_input in route_input.paths:
            self._verify_single_path(prefix_input, route_input, path_input, route_paths)

    def _verify_single_path(self, prefix_input: EVPNType5Prefix, route_input: EVPNRoute, path_input: EVPNPath, available_paths: list[dict[str, Any]]) -> None:
        """Verify if at least one active/valid path exists among available_paths matching the path_input criteria."""
        # Try to find all paths matching nexthop and RTs criteria from the available paths for this route
        matching_paths = self._find_paths(available_paths, path_input.nexthop, path_input.route_targets)
        if not matching_paths:
            self.result.is_failure(f"{prefix_input} {route_input} {path_input} - Path not found")
            return

        # Check that at least one matching path is active/valid
        if not self._has_active_valid_path(matching_paths):
            self.result.is_failure(f"{prefix_input} {route_input} {path_input} - No active and valid path found")


class VerifyEVPNSanity(AntaTest):
    """Verifies there are no EVPN sanity-check inconsistencies.

    Expected Results
    ----------------
    * Success: The test will pass if all EVPN sanity checks report `ok`.
      When `warning_as_failure: false` (default), checks reporting `warn` also pass,
      with their details included as messages.
    * Failure: The test will fail if any EVPN sanity check reports a status other than `ok` or `warn`,
      or reports `warn` when `warning_as_failure: true`.
    * Skipped: The test will be skipped if no EVPN sanity checks are detected.

    Examples
    --------
    ```yaml
    anta.tests.evpn:
      - VerifyEVPNSanity:
          warning_as_failure: true
    ```
    """

    categories: ClassVar[list[str]] = ["bgp"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show bgp evpn sanity detail", revision=1)]
    _atomic_support: ClassVar[bool] = True

    class Input(AntaTest.Input):
        """Input model for the VerifyEVPNSanity test."""

        warning_as_failure: bool = False
        """Treat checks reporting `warn` as failures. By default, these checks pass with warning messages."""

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyEVPNSanity."""
        command_output = self.instance_commands[0].json_output

        for category_name, category_data in command_output["categories"].items():
            for item in category_data["items"]:
                result = self.result.add(description=f"Category: {category_name} Item: {item['name']}", status=AntaTestStatus.SUCCESS)
                self._verify_check(item, result)

        if not self.result.atomic_results:
            self.result.is_skipped("No EVPN sanity checks detected")

    def _verify_check(self, item: dict[str, Any], result: AtomicTestResult) -> None:
        """Evaluate one EVPN sanity check and update its atomic result."""
        status = item["status"]
        reason = f" - {details}" if (details := item.get("reasonNotOk")) else ""
        match status, self.inputs.warning_as_failure:
            case "ok", _:
                return
            case "warn", False:
                result.is_success(f"Status: warn{reason}")
            case _:
                expected = "ok" if self.inputs.warning_as_failure else "ok, warn"
                result.is_failure(f"Invalid status - Expected: {expected} Actual: {status}{reason}")


class VerifyEVPNMulticastMapping(AntaTest):
    """Verifies the EVPN multicast encapsulation mapping and S-PMSI advertisement.

    Expected Results
    ----------------
    * Success: Every requested VLAN/group mapping and matching VNI/group S-PMSI advertisement is present.
    * Failure: A mapping or advertisement is missing or the command output cannot be interpreted.

    Examples
    --------
    ```yaml
    anta.tests.evpn:
      - VerifyEVPNMulticastMapping:
          mappings:
            - vlan: 100
              vni: 10100
              underlay_group: 239.0.0.100
    ```
    """

    categories: ClassVar[list[str]] = ["evpn", "multicast"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [
        AntaCommand(command="show multicast ipv4 evpn encap", ofmt="text"),
        AntaCommand(command="show bgp evpn route-type spmsi detail", ofmt="text"),
    ]

    class Input(AntaTest.Input):
        """Input model for the VerifyEVPNMulticastMapping test."""

        class Mapping(BaseModel):
            """Expected mapping between one VLAN, VNI, and underlay group."""

            vlan: VlanId
            """VLAN whose multicast encapsulation mapping is checked."""
            vni: Vni
            """VNI whose S-PMSI advertisement is checked."""
            underlay_group: IPv4Address
            """Underlay multicast group expected in both outputs."""

            @field_validator("underlay_group")
            @classmethod
            def validate_multicast_group(cls, value: IPv4Address) -> IPv4Address:
                """Reject non-multicast group addresses."""
                if not value.is_multicast:
                    msg = "Underlay group must be an IPv4 multicast address"
                    raise ValueError(msg)
                return value

        mappings: list[Mapping] = Field(min_length=1)
        """VLAN, VNI, and underlay-group mappings to verify."""

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyEVPNMulticastMapping."""
        self.result.is_success()
        encap_output = self.instance_commands[0].output
        spmsi_output = self.instance_commands[1].output
        if not isinstance(encap_output, str) or not encap_output.strip():
            self.result.is_failure("EVPN multicast encapsulation output is missing or empty")
            return
        if not isinstance(spmsi_output, str) or not spmsi_output.strip():
            self.result.is_failure("EVPN S-PMSI output is missing or empty")
            return

        encap_rows, error = self._parse_encap_output(encap_output)
        if error is not None:
            self.result.is_failure(error)
            return
        spmsi_rows, error = self._parse_spmsi_output(spmsi_output)
        if error is not None:
            self.result.is_failure(error)
            return
        self._verify_mappings(encap_rows, spmsi_rows)

    @staticmethod
    def _parse_encap_output(output: str) -> tuple[list[tuple[int, IPv4Address]], str | None]:
        """Parse VLAN and group fields from the EVPN encapsulation table."""
        rows: list[tuple[int, IPv4Address]] = []
        recognized_output = False
        for line_number, line in enumerate(output.splitlines(), start=1):
            fields = line.split()
            if not fields:
                continue
            if fields[0].casefold() in {"vlan", "vlanid"} and any("group" in field.casefold() for field in fields[1:]):
                recognized_output = True
                continue
            if not fields[0].isdigit():
                continue

            recognized_output = True
            if len(fields) < _ENCAP_MINIMUM_FIELDS:
                return [], f"Unable to parse EVPN multicast encapsulation output at line {line_number}"
            try:
                vlan = int(fields[0])
                group = IPv4Address(fields[_ENCAP_GROUP_COLUMN])
            except ValueError:
                return [], f"Unable to parse EVPN multicast encapsulation output at line {line_number}"
            rows.append((vlan, group))

        if not recognized_output:
            return [], "EVPN multicast encapsulation output format is not recognized"
        return rows, None

    @staticmethod
    def _parse_spmsi_tunnel_line(line: str) -> tuple[int, IPv4Address] | None:
        """Parse one advertised VNI and multicast group from an S-PMSI detail line."""
        vni_match = _SPMSI_VNI_PATTERN.search(line)
        if vni_match is None:
            return None

        group_match = _SPMSI_GROUP_PATTERN.search(line)
        group_value = group_match.group(1) if group_match is not None else None
        if group_value is None:
            marker = "tunnel id:"
            tunnel_id_position = line.casefold().find(marker)
            if tunnel_id_position < 0:
                return None
            tunnel_id = line[tunnel_id_position + len(marker) :]
            tunnel_addresses = _IPV4_ADDRESS_PATTERN.findall(tunnel_id)
            if not tunnel_addresses:
                return None
            # EOS encodes the local source and underlay group after Tunnel ID; the group is last.
            group_value = tunnel_addresses[-1]

        try:
            return int(vni_match.group(1)), IPv4Address(group_value)
        except ValueError:
            return None

    @classmethod
    def _parse_spmsi_output(cls, output: str) -> tuple[list[tuple[int, IPv4Address]], str | None]:
        """Parse advertised VNI and multicast group pairs from S-PMSI details."""
        rows: list[tuple[int, IPv4Address]] = []
        for line_number, line in enumerate(output.splitlines(), start=1):
            if "PMSI Tunnel:" not in line:
                continue
            row = cls._parse_spmsi_tunnel_line(line)
            if row is None:
                return [], f"Unable to parse EVPN S-PMSI output at line {line_number}"
            rows.append(row)

        if not rows:
            return [], "EVPN S-PMSI output contains no recognizable PMSI Tunnel details"
        return rows, None

    def _verify_mappings(self, encap_rows: list[tuple[int, IPv4Address]], spmsi_rows: list[tuple[int, IPv4Address]]) -> None:
        """Fail mappings which are missing from either device output."""
        for mapping in self.inputs.mappings:
            if (mapping.vlan, mapping.underlay_group) not in encap_rows:
                self.result.is_failure(f"VLAN {mapping.vlan} has no EVPN multicast encapsulation mapping to {mapping.underlay_group}")
            if (mapping.vni, mapping.underlay_group) not in spmsi_rows:
                self.result.is_failure(f"No EVPN S-PMSI advertisement for VNI {mapping.vni} and {mapping.underlay_group}")


class VerifyEVPNMulticastDecapRoute(AntaTest):
    """Verifies receiver-side EVPN decapsulation joins against underlay PIM routes.

    Every requested (S,G) entry must appear in the EVPN decapsulation table and in the
    underlay multicast routing table. The route must use an allowed incoming interface,
    include the expected VLAN as an outgoing interface, and report an up-joined state.
    These checks validate control-plane state; they do not prove packet delivery.

    Expected Results
    ----------------
    * Success: Every requested source/group tuple has a matching decapsulation join and PIM route.
    * Failure: A join, route, requested interface, VLAN outgoing interface, or joined state is missing or inconsistent.

    Examples
    --------
    ```yaml
    anta.tests.evpn:
      - VerifyEVPNMulticastDecapRoute:
          trees:
            - vlan: 100
              group: 239.0.0.100
              source: 192.0.2.10
              incoming_interfaces: [Ethernet1]
            - vlan: 100
              group: 239.0.0.100
              source: 192.0.2.11
              incoming_interfaces: [Ethernet2]
    ```
    """

    categories: ClassVar[list[str]] = ["evpn", "multicast", "pim"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [
        AntaCommand(command="show multicast ipv4 evpn decap joined", ofmt="text"),
        AntaCommand(command="show ip mroute detail", ofmt="text"),
    ]

    class Input(AntaTest.Input):
        """Input model for the VerifyEVPNMulticastDecapRoute test."""

        class Tree(BaseModel):
            """Expected receiver-side tree state for one source/group pair."""

            vlan: VlanId
            """VLAN expected in the multicast route's outgoing interface list."""
            group: IPv4Address
            """Underlay multicast group for the decapsulation join and PIM route."""
            source: IPv4Address
            """Source address for the requested (S,G) tuple."""
            incoming_interfaces: list[str] = Field(min_length=1)
            """Interfaces accepted as the decapsulation and route incoming interface."""

            @field_validator("group")
            @classmethod
            def validate_multicast_group(cls, value: IPv4Address) -> IPv4Address:
                """Reject non-multicast group addresses."""
                if not value.is_multicast:
                    msg = "Group must be an IPv4 multicast address"
                    raise ValueError(msg)
                return value

            @field_validator("incoming_interfaces")
            @classmethod
            def validate_incoming_interfaces(cls, values: list[str]) -> list[str]:
                """Reject empty interface names."""
                if any(not value.strip() for value in values):
                    msg = "Incoming interface names cannot be empty"
                    raise ValueError(msg)
                return [value.strip() for value in values]

        trees: list[Tree] = Field(min_length=1)
        """Source/group trees to correlate with receiver-side EVPN and PIM state."""

    @staticmethod
    def _normalize_interface(interface: str) -> str:
        """Normalize EOS's active outgoing-interface marker for comparisons."""
        return interface.rstrip("*").casefold()

    @staticmethod
    def _invalid_decap_line(fields: list[str], line_number: int) -> str | None:
        """Return an error when a malformed row starts with an interface name."""
        if _DECAP_INTERFACE_PATTERN.match(fields[0]):
            return f"Unable to parse EVPN decapsulation output at line {line_number}"
        return None

    @classmethod
    def _parse_decap_line(
        cls, fields: list[str], line_number: int
    ) -> tuple[tuple[str, IPv4Address, IPv4Address] | None, bool, str | None]:
        """Parse one decapsulation output row and report whether it was recognized."""
        if [field.casefold() for field in fields] == list(_DECAP_COLUMNS):
            return None, True, None
        if all(set(field) <= {"-"} for field in fields):
            return None, False, None
        if len(fields) != len(_DECAP_COLUMNS):
            return None, False, cls._invalid_decap_line(fields, line_number)

        try:
            group = IPv4Address(fields[1])
            source = IPv4Address(fields[2])
        except ValueError:
            return None, False, cls._invalid_decap_line(fields, line_number)
        return (cls._normalize_interface(fields[0]), group, source), True, None

    @classmethod
    def _parse_decap_output(cls, output: str) -> tuple[set[tuple[str, IPv4Address, IPv4Address]], str | None]:
        """Parse receiver interface, group, and source rows from EVPN decap output."""
        joins: set[tuple[str, IPv4Address, IPv4Address]] = set()
        recognized_output = False
        for line_number, line in enumerate(output.splitlines(), start=1):
            fields = line.split()
            if not fields:
                continue
            join, recognized_line, error = cls._parse_decap_line(fields, line_number)
            if error is not None:
                return joins, error
            if recognized_line:
                recognized_output = True
            if join is not None:
                joins.add(join)

        if not recognized_output:
            return joins, "EVPN decapsulation output format is not recognized"
        return joins, None

    @staticmethod
    def _parse_mroute_header(line: str, line_number: int) -> tuple[tuple[str, IPv4Address] | None, str | None]:
        """Parse a multicast group or source entry header."""
        match = _MROUTE_GROUP_PATTERN.match(line)
        if match:
            try:
                return ("group", IPv4Address(match.group("group"))), None
            except ValueError:
                return None, f"Unable to parse PIM multicast route output at line {line_number}"

        source_fields = line.split(",", maxsplit=_MROUTE_SOURCE_FIELD_COUNT - 1)
        if (
            len(source_fields) != _MROUTE_SOURCE_FIELD_COUNT
            or not line[:1].isspace()
            or not source_fields[1].strip()
            or not source_fields[2].lstrip().casefold().startswith("flags:")
        ):
            return None, None
        try:
            return ("source", IPv4Address(source_fields[0].strip())), None
        except ValueError:
            return None, f"Unable to parse PIM multicast route output at line {line_number}"

    @classmethod
    def _parse_mroute_detail(cls, line: str, route: _PIMRoute, *, reading_outgoing_interfaces: bool) -> bool:
        """Add route interface/state details and return whether OIF parsing continues."""
        match = _MROUTE_INCOMING_PATTERN.match(line)
        if match:
            route.incoming_interface = match.group("interface")
            return False

        if line.strip().casefold() == "outgoing interface list:":
            return True

        match = _MROUTE_JOINED_PATTERN.match(line)
        if match:
            route.joined_state = match.group("state")
            return False

        interface = line.strip()
        if reading_outgoing_interfaces and _MROUTE_INTERFACE_PATTERN.fullmatch(interface):
            route.outgoing_interfaces.add(cls._normalize_interface(interface))
        return reading_outgoing_interfaces

    @classmethod
    def _parse_mroute_output(cls, output: str) -> tuple[list[_PIMRoute], str | None]:
        """Parse source-specific routes and their interface/join state fields."""
        routes: list[_PIMRoute] = []
        current_group: IPv4Address | None = None
        current_route: _PIMRoute | None = None
        reading_outgoing_interfaces = False
        recognized_output = False
        for line_number, line in enumerate(output.splitlines(), start=1):
            entry, error = cls._parse_mroute_header(line, line_number)
            if error is not None:
                return routes, error
            if entry is None:
                if current_route is not None:
                    reading_outgoing_interfaces = cls._parse_mroute_detail(line, current_route, reading_outgoing_interfaces=reading_outgoing_interfaces)
                continue

            kind, address = entry
            recognized_output = True
            if kind == "group":
                current_group = address
                current_route = None
                reading_outgoing_interfaces = False
                continue
            if current_group is None:
                return routes, f"PIM multicast route source appears before its group at line {line_number}"
            current_route = _PIMRoute(group=current_group, source=address)
            routes.append(current_route)
            reading_outgoing_interfaces = False

        if not recognized_output:
            return routes, "PIM multicast route output format is not recognized"
        return routes, None

    @classmethod
    def _match_tree_routes(
        cls,
        tree: VerifyEVPNMulticastDecapRoute.Input.Tree,
        matching_joins: set[str],
        matching_routes: list[_PIMRoute],
    ) -> tuple[list[_PIMRoute], str | None]:
        """Select routes whose incoming interface is expected and joined by EVPN decap."""
        route_interfaces = {cls._normalize_interface(route.incoming_interface) for route in matching_routes if route.incoming_interface is not None}
        if not route_interfaces:
            return [], f"PIM multicast route for ({tree.source},{tree.group}) has no incoming interface"

        expected_interfaces = {cls._normalize_interface(interface) for interface in tree.incoming_interfaces}
        if not route_interfaces.intersection(expected_interfaces):
            return [], f"PIM multicast route for ({tree.source},{tree.group}) has no expected incoming interface"

        correlated_routes = [
            route
            for route in matching_routes
            if route.incoming_interface is not None
            and cls._normalize_interface(route.incoming_interface) in matching_joins
            and cls._normalize_interface(route.incoming_interface) in expected_interfaces
        ]
        if not correlated_routes:
            return [], f"EVPN decapsulation join for ({tree.source},{tree.group}) does not match the PIM route incoming interface"
        return correlated_routes, None

    @classmethod
    def _validate_tree_route(cls, route: _PIMRoute, tree: VerifyEVPNMulticastDecapRoute.Input.Tree) -> str | None:
        """Return the first missing VLAN or upstream join expectation for a route."""
        key = f"({tree.source},{tree.group})"
        expected_vlan_interface = cls._normalize_interface(f"Vlan{tree.vlan}")
        if expected_vlan_interface not in route.outgoing_interfaces:
            return f"PIM multicast route for {key} has no outgoing interface Vlan{tree.vlan}"
        if route.joined_state is None:
            return f"PIM multicast route for {key} has no upstream joined state"
        if route.joined_state.casefold() != "upjoined":
            return f"PIM multicast route for {key} has upstream joined state {route.joined_state} (expected upJoined)"
        return None

    @classmethod
    def _validate_tree(
        cls,
        tree: VerifyEVPNMulticastDecapRoute.Input.Tree,
        joins: set[tuple[str, IPv4Address, IPv4Address]],
        routes: list[_PIMRoute],
    ) -> str | None:
        """Check one requested (S,G) join and its matching PIM route."""
        key = f"({tree.source},{tree.group})"
        matching_joins = {interface for interface, group, source in joins if group == tree.group and source == tree.source}
        if not matching_joins:
            return f"No EVPN decapsulation join for {key}"

        expected_interfaces = {cls._normalize_interface(interface) for interface in tree.incoming_interfaces}
        if not matching_joins.intersection(expected_interfaces):
            return f"EVPN decapsulation join for {key} is not on an expected incoming interface"

        matching_routes = [route for route in routes if route.group == tree.group and route.source == tree.source]
        if not matching_routes:
            return f"No PIM multicast route for {key}"

        correlated_routes, error = cls._match_tree_routes(tree, matching_joins, matching_routes)
        if error is not None:
            return error
        failures = [cls._validate_tree_route(route, tree) for route in correlated_routes]
        return next((failure for failure in failures if failure is None), failures[0])

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyEVPNMulticastDecapRoute."""
        self.result.is_success()
        decap_output = self.instance_commands[0].output
        route_output = self.instance_commands[1].output
        if not isinstance(decap_output, str) or not decap_output.strip():
            self.result.is_failure("EVPN decapsulation output is missing or empty")
            return
        if not isinstance(route_output, str) or not route_output.strip():
            self.result.is_failure("PIM multicast route output is missing or empty")
            return

        joins, error = self._parse_decap_output(decap_output)
        if error is not None:
            self.result.is_failure(error)
            return
        routes, error = self._parse_mroute_output(route_output)
        if error is not None:
            self.result.is_failure(error)
            return
        for tree in self.inputs.trees:
            if (failure := self._validate_tree(tree, joins, routes)) is not None:
                self.result.is_failure(failure)
