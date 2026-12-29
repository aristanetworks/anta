# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Module related to multicast and IGMP tests."""

# Pyright does not understand AntaTest.Input typing
# pyright: reportAttributeAccessIssue=false
from __future__ import annotations

import re
from ipaddress import IPv4Address
from typing import TYPE_CHECKING, Any, ClassVar, Literal, Self

from pydantic import BaseModel, Field, field_validator, model_validator

from anta.custom_types import VlanId
from anta.models import AntaCommand, AntaTest

if TYPE_CHECKING:
    from anta.models import AntaTemplate

_IGMP_MEMBERSHIP_MINIMUM_FIELDS = 5
_IGMP_MEMBERSHIP_FILTER_MODES = {"IN": "INCLUDE", "INCLUDE": "INCLUDE", "EX": "EXCLUDE", "EXCLUDE": "EXCLUDE"}
_IGMP_SNOOPING_COMMAND = "show ip igmp snooping"


class VerifyIGMPSnoopingVlans(AntaTest):
    """Verifies the IGMP snooping status for the provided VLANs.

    Expected Results
    ----------------
    * Success: The test will pass if the IGMP snooping status matches the expected status for the provided VLANs.
    * Failure: The test will fail if the IGMP snooping status does not match the expected status for the provided VLANs.

    Examples
    --------
    ```yaml
    anta.tests.multicast:
      - VerifyIGMPSnoopingVlans:
          vlans:
            10: False
            12: False
    ```
    """

    categories: ClassVar[list[str]] = ["multicast"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command=_IGMP_SNOOPING_COMMAND, revision=1)]

    class Input(AntaTest.Input):
        """Input model for the VerifyIGMPSnoopingVlans test."""

        vlans: dict[VlanId, bool]
        """Dictionary with VLAN ID and whether IGMP snooping must be enabled (True) or disabled (False)."""

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIGMPSnoopingVlans."""
        command_output = self.instance_commands[0].json_output
        self.result.is_success()
        for vlan, enabled in self.inputs.vlans.items():
            if str(vlan) not in command_output["vlans"]:
                self.result.is_failure(f"Supplied vlan {vlan} is not present on the device")
                continue
            expected_state = "enabled" if enabled else "disabled"
            igmp_state = command_output["vlans"][str(vlan)]["igmpSnoopingState"]
            if igmp_state != expected_state:
                self.result.is_failure(f"VLAN{vlan} - Incorrect IGMP state - Expected: {expected_state} Actual: {igmp_state}")


class VerifyIGMPSnoopingVlanState(AntaTest):
    """Verifies the requested IGMP snooping and forwarding state for each VLAN.

    Expected Results
    ----------------
    * Success: Every requested VLAN and state value matches the device output.
    * Failure: A requested VLAN is missing or one of its requested state values is absent or incorrect.

    Examples
    --------
    ```yaml
    anta.tests.multicast:
      - VerifyIGMPSnoopingVlanState:
          vlans:
            102:
              snooping_enabled: True
              pruning_active: True
              evpn_proxy_active: True
              flooding_traffic: False
    ```
    """

    categories: ClassVar[list[str]] = ["multicast"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command=_IGMP_SNOOPING_COMMAND, revision=1)]

    class Input(AntaTest.Input):
        """Input model for the VerifyIGMPSnoopingVlanState test."""

        class VlanState(BaseModel):
            """Expected IGMP snooping state values for one VLAN."""

            snooping_enabled: bool | None = None
            """Whether IGMP snooping must be enabled on the VLAN."""
            pruning_active: bool | None = None
            """Whether IGMP pruning must be active on the VLAN."""
            evpn_proxy_active: bool | None = None
            """Whether EVPN proxy must be active on the VLAN."""
            flooding_traffic: bool | None = None
            """Whether multicast traffic flooding to the VLAN must be enabled."""

            @model_validator(mode="after")
            def validate_at_least_one_state(self) -> Self:
                """Require at least one requested state value."""
                if all(value is None for value in (self.snooping_enabled, self.pruning_active, self.evpn_proxy_active, self.flooding_traffic)):
                    msg = "Each VLAN must specify at least one expected state"
                    raise ValueError(msg)
                return self

        vlans: dict[VlanId, VlanState] = Field(min_length=1)
        """Expected IGMP and forwarding state keyed by VLAN ID."""

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIGMPSnoopingVlanState."""
        self.result.is_success()
        command_output = self.instance_commands[0].output
        if not isinstance(command_output, dict):
            self.result.is_failure("IGMP snooping output is missing or is not structured data")
            return

        vlan_outputs = command_output.get("vlans")
        if not isinstance(vlan_outputs, dict):
            self.result.is_failure("IGMP snooping output does not contain VLAN state data")
            return

        for vlan, expected in self.inputs.vlans.items():
            vlan_state = vlan_outputs.get(str(vlan))
            if not isinstance(vlan_state, dict):
                self.result.is_failure(f"VLAN {vlan} is missing from IGMP snooping state")
                continue
            self._verify_vlan_state(vlan, expected, vlan_state)

    def _verify_vlan_state(self, vlan: int, expected: Input.VlanState, actual: dict[str, Any]) -> None:
        """Compare only the IGMP fields requested for one VLAN."""
        if expected.snooping_enabled is not None:
            actual_snooping = actual.get("igmpSnoopingState")
            expected_snooping = "enabled" if expected.snooping_enabled else "disabled"
            if actual_snooping != expected_snooping:
                self.result.is_failure(f"VLAN {vlan}: IGMP snooping state - Expected: {expected_snooping} Actual: {actual_snooping}")

        expected_bool_fields = (
            (expected.pruning_active, "pruningActive", "IGMP pruning"),
            (expected.evpn_proxy_active, "evpnProxyActive", "EVPN proxy"),
            (expected.flooding_traffic, "floodingTraffic", "VLAN flooding"),
        )
        for expected_value, eos_field, label in expected_bool_fields:
            if expected_value is None:
                continue
            actual_value = actual.get(eos_field)
            if not isinstance(actual_value, bool):
                self.result.is_failure(f"VLAN {vlan}: {label} state is missing or invalid")
            elif actual_value is not expected_value:
                self.result.is_failure(f"VLAN {vlan}: {label} - Expected: {expected_value} Actual: {actual_value}")


class VerifyIGMPSnoopingGlobal(AntaTest):
    """Verifies the IGMP snooping global status.

    Expected Results
    ----------------
    * Success: The test will pass if the IGMP snooping global status matches the expected status.
    * Failure: The test will fail if the IGMP snooping global status does not match the expected status.

    Examples
    --------
    ```yaml
    anta.tests.multicast:
      - VerifyIGMPSnoopingGlobal:
          enabled: True
    ```
    """

    categories: ClassVar[list[str]] = ["multicast"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command=_IGMP_SNOOPING_COMMAND, revision=1)]

    class Input(AntaTest.Input):
        """Input model for the VerifyIGMPSnoopingGlobal test."""

        enabled: bool
        """Whether global IGMP snopping must be enabled (True) or disabled (False)."""

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIGMPSnoopingGlobal."""
        command_output = self.instance_commands[0].json_output
        self.result.is_success()
        igmp_state = command_output["igmpSnoopingState"]
        expected_state = "enabled" if self.inputs.enabled else "disabled"
        if igmp_state != expected_state:
            self.result.is_failure(f"IGMP state is not valid - Expected: {expected_state} Actual: {igmp_state}")


class VerifyIGMPSnoopingGroupMemberships(AntaTest):
    """Verifies IGMP group memberships on the requested VLANs and receiver interfaces.

    Expected Results
    ----------------
    * Success: Every requested membership, filter mode, and source is present on the expected VLAN and interface.
    * Failure: A requested membership or filter source is absent, or the command output cannot be interpreted.

    Examples
    --------
    ```yaml
    anta.tests.multicast:
      - VerifyIGMPSnoopingGroupMemberships:
          memberships:
            - vlan: 100
              group: 232.1.1.1
              interface: Ethernet1
              filter_mode: INCLUDE
              sources:
                - 192.0.2.10
    ```
    """

    categories: ClassVar[list[str]] = ["multicast", "igmp"]
    commands: ClassVar[list[AntaCommand | AntaTemplate]] = [AntaCommand(command="show ip igmp snooping groups detail", ofmt="text")]

    class Input(AntaTest.Input):
        """Input model for the VerifyIGMPSnoopingGroupMemberships test."""

        class Membership(BaseModel):
            """Expected IGMP membership on a VLAN and receiver interface."""

            vlan: VlanId
            """VLAN carrying the receiver membership."""
            group: IPv4Address
            """Multicast group address to verify."""
            interface: str = Field(min_length=1)
            """Receiver-facing interface where the membership must be present."""
            filter_mode: Literal["INCLUDE", "EXCLUDE"] | None = None
            """Optional expected IGMPv3 source filter mode."""
            sources: list[IPv4Address] = Field(default_factory=list)
            """Optional source addresses that must appear in the membership."""

            @field_validator("group")
            @classmethod
            def validate_multicast_group(cls, value: IPv4Address) -> IPv4Address:
                """Reject non-multicast group addresses."""
                if not value.is_multicast:
                    msg = "Group address must be an IPv4 multicast address"
                    raise ValueError(msg)
                return value

        memberships: list[Membership] = Field(min_length=1)
        """Membership expectations to verify."""

    @staticmethod
    def _normalize_interface(value: str) -> str:
        """Expand EOS short interface names and remove table markers."""
        interface = value.strip().strip(",;*")
        interface = re.sub(r"^Et(?=\d)", "Ethernet", interface)
        return re.sub(r"^Po(?=\d)", "Port-Channel", interface)

    @classmethod
    def _parse_membership_output(cls, output: str) -> tuple[list[tuple[int, IPv4Address, IPv4Address | None, str | None, set[str]]], str | None]:
        """Parse scoped IGMP group membership rows from EOS text output."""
        rows: list[tuple[int, IPv4Address, IPv4Address | None, str | None, set[str]]] = []
        recognized_output = False
        for line_number, line in enumerate(output.splitlines(), start=1):
            fields = line.split()
            if not fields:
                continue
            if fields[0].casefold() in {"vlan", "vlans"} and any("group" in field.casefold() for field in fields[1:]):
                recognized_output = True
                continue
            if set(line.strip()) <= {"-", "="}:
                recognized_output = True
                continue
            if not fields[0].isdigit():
                continue

            recognized_output = True
            row, error = cls._parse_membership_row(fields, line_number)
            if error is not None:
                return [], error
            if row is not None:
                rows.append(row)

        if not recognized_output:
            return [], "IGMP snooping groups output format is not recognized"
        return rows, None

    @classmethod
    def _parse_membership_row(
        cls, fields: list[str], line_number: int
    ) -> tuple[tuple[int, IPv4Address, IPv4Address | None, str | None, set[str]] | None, str | None]:
        """Parse one EOS membership row, ignoring wildcard Switch entries."""
        if len(fields) > 1 and fields[1] in {"*", "-"}:
            return None, None
        if len(fields) < _IGMP_MEMBERSHIP_MINIMUM_FIELDS:
            return None, f"Unable to parse IGMP snooping groups output at line {line_number}"

        try:
            vlan = int(fields[0])
            group = IPv4Address(fields[1])
            source = None if fields[2] in {"*", "-"} else IPv4Address(fields[2])
        except ValueError:
            return None, f"Unable to parse IGMP snooping groups output at line {line_number}"

        filter_mode = _IGMP_MEMBERSHIP_FILTER_MODES.get(fields[3].upper())
        if filter_mode is None and fields[3] not in {"-", "*"}:
            return None, f"Unable to parse IGMP filter mode at line {line_number}: {fields[3]}"

        interfaces = {cls._normalize_interface(interface) for field in fields[4:] for interface in field.split(",") if cls._normalize_interface(interface)}
        return (vlan, group, source, filter_mode, interfaces), None

    def _validate_membership(
        self,
        membership: Input.Membership,
        rows: list[tuple[int, IPv4Address, IPv4Address | None, str | None, set[str]]],
    ) -> list[str]:
        """Return diagnostics for missing scope, mode, or requested source state."""
        expected_interface = self._normalize_interface(membership.interface)
        scoped_rows = [row for row in rows if row[0] == membership.vlan and row[1] == membership.group and expected_interface in row[4]]
        if not scoped_rows:
            return [f"No local {membership.group} membership on VLAN {membership.vlan}/{membership.interface}"]

        matching_rows = [row for row in scoped_rows if membership.filter_mode is None or row[3] == membership.filter_mode]
        if membership.filter_mode is not None and not matching_rows:
            return [f"No {membership.filter_mode} membership for {membership.group} on VLAN {membership.vlan}/{membership.interface}"]

        missing_sources = [source for source in membership.sources if not any(row[2] == source for row in matching_rows)]
        return [
            f"No {membership.filter_mode or 'matching'} source {source} for {membership.group} on VLAN {membership.vlan}/{membership.interface}"
            for source in missing_sources
        ]

    @AntaTest.anta_test
    def test(self) -> None:
        """Main test function for VerifyIGMPSnoopingGroupMemberships."""
        self.result.is_success()
        output = self.instance_commands[0].output
        if not isinstance(output, str) or not output.strip():
            self.result.is_failure("IGMP snooping groups output is missing or empty")
            return

        membership_rows, error = self._parse_membership_output(output)
        if error is not None:
            self.result.is_failure(error)
            return

        for membership in self.inputs.memberships:
            for message in self._validate_membership(membership, membership_rows):
                self.result.is_failure(message)
