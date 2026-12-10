# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Tests for anta.input_models.interfaces.py."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest
from pydantic import ValidationError

from anta.input_models.interfaces import InterfaceState, InterfaceTransceiver
from anta.tests.interfaces import (
    VerifyInterfaceIPv4,
    VerifyInterfacesBER,
    VerifyInterfacesCounterDetails,
    VerifyInterfacesEgressQueueDrops,
    VerifyInterfacesOpticsReceivePower,
    VerifyInterfacesOpticsTemperature,
    VerifyInterfacesSpeed,
    VerifyInterfacesStatus,
    VerifyInterfacesTransceiverType,
    VerifyLACPInterfacesStatus,
)

if TYPE_CHECKING:
    from anta.custom_types import EthernetInterface, Interface, ManagementInterface, PortChannelInterface, PositiveInteger


class TestInterfaceState:
    """Test anta.input_models.interfaces.InterfaceState."""

    @pytest.mark.parametrize(
        ("name", "portchannel", "description", "expected"),
        [
            pytest.param("Ethernet1", "Port-Channel42", None, "Interface: Ethernet1 Port-Channel: Port-Channel42", id="with-port-channel"),
            pytest.param("Ethernet1", None, None, "Interface: Ethernet1", id="name-only"),
            pytest.param("Ethernet1", None, "uplink", "Interface: Ethernet1 (uplink)", id="with-description"),
            pytest.param(
                "Ethernet1", "Port-Channel42", "uplink", "Interface: Ethernet1 (uplink) Port-Channel: Port-Channel42", id="with-description-and-port-channel"
            ),
        ],
    )
    def test_valid__str__(self, name: Interface, portchannel: PortChannelInterface | None, description: str | None, expected: str) -> None:
        """Test InterfaceState __str__ covers all optional field combinations."""
        assert str(InterfaceState(name=name, portchannel=portchannel, description=description)) == expected

    @pytest.mark.parametrize(
        ("name", "expected"),
        [
            pytest.param("Ethernet1", "Ethernet1", id="single-interface"),
            pytest.param("et1", "Ethernet1", id="single-abbreviation"),
            pytest.param("Port-Channel1", "Port-Channel1", id="hyphenated-prefix"),
            pytest.param("port-channel 5", "Port-Channel5", id="hyphenated-prefix-with-space"),
            pytest.param("Po 5", "Port-Channel5", id="abbreviated-prefix-with-space"),
            pytest.param("Port-Channel5", "Port-Channel5", id="hyphenated-prefix-without-space"),
        ],
    )
    def test_valid(self, name: str, expected: str) -> None:
        """Test InterfaceState keeps single normalized interface names for existing tests."""
        assert InterfaceState(name=name).name == expected

    @pytest.mark.parametrize(
        ("model_params", "error_match"),
        [
            pytest.param(
                {},
                r"Field required",
                id="missing-name",
            ),
            pytest.param(
                {"name": []},
                r"Expected str, got list",
                id="empty-name-list",
            ),
            pytest.param(
                {"name": ["Ethernet1", "Ethernet2"]},
                r"Expected str, got list",
                id="name-list",
            ),
            pytest.param(
                {"name": "Ethernet1", "interface_range": "Ethernet2-3", "media_type": "100GBASE-SR4"},
                r"Extra inputs are not permitted",
                id="extra-interface-range-field",
            ),
            pytest.param(
                {"name": "Ethernet1", "media_type": "100GBASE-SR4"},
                r"Extra inputs are not permitted",
                id="transceiver-field",
            ),
            pytest.param(
                {"name": "GigabitEthernet1"},
                r"String should match pattern",
                id="unsupported-interface-type",
            ),
            pytest.param(
                {"name": "abc"},
                r"Could not parse interface ID in interface",
                id="non-parseable-string",
            ),
        ],
    )
    def test_invalid(self, model_params: dict, error_match: str) -> None:
        """Test InterfaceState rejects missing required fields, unknown extra fields, and invalid EOS interface types."""
        with pytest.raises(ValidationError, match=error_match):
            InterfaceState.model_validate(model_params)


class TestVerifyInterfacesStatusInput:
    """Test anta.tests.interfaces.VerifyInterfacesStatus.Input."""

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1", "status": "up"}], id="valid"),
        ],
    )
    def test_valid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyInterfacesStatus.Input valid inputs."""
        VerifyInterfacesStatus.Input(interfaces=interfaces)

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1"}], id="invalid"),
        ],
    )
    def test_invalid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyInterfacesStatus.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfacesStatus.Input(interfaces=interfaces)


class TestVerifyLACPInterfacesStatusInput:
    """Test anta.tests.interfaces.VerifyLACPInterfacesStatus.Input."""

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1", "portchannel": "Port-Channel100"}], id="valid"),
        ],
    )
    def test_valid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyLACPInterfacesStatus.Input valid inputs."""
        VerifyLACPInterfacesStatus.Input(interfaces=interfaces)

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1"}], id="invalid"),
        ],
    )
    def test_invalid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyLACPInterfacesStatus.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyLACPInterfacesStatus.Input(interfaces=interfaces)


class TestVerifyInterfaceIPv4Input:
    """Test anta.tests.interfaces.VerifyInterfaceIPv4.Input."""

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1", "primary_ip": "172.30.11.1/31"}], id="valid"),
        ],
    )
    def test_valid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyInterfaceIPv4.Input valid inputs."""
        VerifyInterfaceIPv4.Input(interfaces=interfaces)

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1"}], id="invalid-no-primary-ip"),
        ],
    )
    def test_invalid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyInterfaceIPv4.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfaceIPv4.Input(interfaces=interfaces)


class TestVerifyInterfacesSpeedInput:
    """Test anta.tests.interfaces.VerifyInterfacesSpeed.Input."""

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1", "speed": 10}], id="valid-speed-is-given"),
        ],
    )
    def test_valid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyInterfacesSpeed.Input valid inputs."""
        VerifyInterfacesSpeed.Input(interfaces=interfaces)

    @pytest.mark.parametrize(
        ("interfaces"),
        [
            pytest.param([{"name": "Ethernet1"}], id="invalid-speed-is-not-given"),
        ],
    )
    def test_invalid(self, interfaces: list[InterfaceState]) -> None:
        """Test VerifyInterfacesSpeed.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfacesSpeed.Input(interfaces=interfaces)


class TestVerifyPhysicalInterfacesCounterDetailsInput:
    """Test anta.tests.interfaces.VerifyInterfacesCounterDetails.Input."""

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces", "link_status_changes_threshold"),
        [
            pytest.param(["Ethernet1"], ["Management1/1"], 10, id="valid-interfaces-is-given"),
        ],
    )
    def test_valid(
        self,
        interfaces: list[EthernetInterface | ManagementInterface],
        ignored_interfaces: list[EthernetInterface | ManagementInterface],
        link_status_changes_threshold: PositiveInteger,
    ) -> None:
        """Test VerifyInterfacesCounterDetails.Input valid inputs."""
        VerifyInterfacesCounterDetails.Input(
            interfaces=interfaces, ignored_interfaces=ignored_interfaces, link_status_changes_threshold=link_status_changes_threshold
        )

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces", "link_status_changes_threshold"),
        [
            pytest.param(["Ethernet1"], ["Ethernet1"], 10, id="invalid-interfaces"),
            pytest.param(["et1"], ["Ethernet1"], 10, id="invalid-interfaces-abbreviation"),
        ],
    )
    def test_invalid(
        self,
        interfaces: list[EthernetInterface | ManagementInterface],
        ignored_interfaces: list[EthernetInterface | ManagementInterface],
        link_status_changes_threshold: PositiveInteger,
    ) -> None:
        """Test VerifyInterfacesCounterDetails.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfacesCounterDetails.Input(
                interfaces=interfaces, ignored_interfaces=ignored_interfaces, link_status_changes_threshold=link_status_changes_threshold
            )


class TestVerifytInterfacesBERInput:
    """Test anta.tests.interfaces.VerifyInterfacesBER.Input."""

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces"),
        [
            pytest.param(["Ethernet1"], ["Ethernet1/1"], id="valid-interfaces-is-given"),
        ],
    )
    def test_valid(self, interfaces: list[EthernetInterface], ignored_interfaces: list[EthernetInterface]) -> None:
        """Test VerifyInterfacesBER.Input valid inputs."""
        VerifyInterfacesBER.Input(interfaces=interfaces, ignored_interfaces=ignored_interfaces)

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces"),
        [
            pytest.param(["Ethernet1/1"], ["Ethernet1/1"], id="invalid-interfaces"),
            pytest.param(["et1"], ["Ethernet1"], id="invalid-interfaces-abbreviation"),
        ],
    )
    def test_invalid(self, interfaces: list[EthernetInterface], ignored_interfaces: list[EthernetInterface]) -> None:
        """Test VerifyInterfacesBER.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfacesBER.Input(interfaces=interfaces, ignored_interfaces=ignored_interfaces)


class TestVerifyInterfacesOpticalReceivePowerInput:
    """Test anta.tests.interfaces.VerifyInterfacesOpticsReceivePower.Input."""

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces"),
        [
            pytest.param(["Ethernet1"], ["Ethernet1/1"], id="valid-interfaces-is-given"),
        ],
    )
    def test_valid(self, interfaces: list[EthernetInterface], ignored_interfaces: list[EthernetInterface]) -> None:
        """Test VerifyInterfacesOpticsReceivePower.Input valid inputs."""
        VerifyInterfacesOpticsReceivePower.Input(interfaces=interfaces, ignored_interfaces=ignored_interfaces)

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces"),
        [
            pytest.param(["Ethernet1/1"], ["Ethernet1/1"], id="invalid-interfaces"),
            pytest.param(["et1"], ["Ethernet1"], id="invalid-interfaces-abbreviation"),
        ],
    )
    def test_invalid(self, interfaces: list[EthernetInterface], ignored_interfaces: list[EthernetInterface]) -> None:
        """Test VerifyInterfacesOpticsReceivePower.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfacesOpticsReceivePower.Input(interfaces=interfaces, ignored_interfaces=ignored_interfaces)


class TestVerifyInterfacesEgressQueueDropsInput:
    """Test anta.tests.interfaces.VerifyInterfacesEgressQueueDrops.Input."""

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces"),
        [
            pytest.param(["Ethernet1"], ["Ethernet2"], id="valid-interfaces-is-given"),
        ],
    )
    def test_valid(
        self,
        interfaces: list[EthernetInterface],
        ignored_interfaces: list[EthernetInterface],
    ) -> None:
        """Test VerifyInterfacesEgressQueueDrops.Input valid inputs."""
        VerifyInterfacesEgressQueueDrops.Input(interfaces=interfaces, ignored_interfaces=ignored_interfaces)

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces"),
        [
            pytest.param(["Ethernet1"], ["Ethernet1"], id="invalid-interfaces"),
            pytest.param(["et1"], ["Ethernet1"], id="invalid-interfaces-abbreviation"),
        ],
    )
    def test_invalid(
        self,
        interfaces: list[EthernetInterface],
        ignored_interfaces: list[EthernetInterface],
    ) -> None:
        """Test VerifyInterfacesEgressQueueDrops.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfacesEgressQueueDrops.Input(interfaces=interfaces, ignored_interfaces=ignored_interfaces)


class TestInterfaceTransceiver:
    """Test anta.input_models.interfaces.InterfaceTransceiver."""

    @pytest.mark.parametrize(
        ("name", "normalized", "expected"),
        [
            pytest.param("Ethernet1", "Ethernet1", ["Ethernet1"], id="single-interface"),
            pytest.param("et1-3", "Ethernet1-3", ["Ethernet1", "Ethernet2", "Ethernet3"], id="abbreviated-range"),
            pytest.param("et1/1-Ethernet1/3", "Ethernet1/1-Ethernet1/3", ["Ethernet1/1", "Ethernet1/2", "Ethernet1/3"], id="full-port-endpoints"),
        ],
    )
    def test_expanded_interfaces(self, name: str, normalized: str, expected: list[str]) -> None:
        """Expand normalized names while retaining a compact range and its metadata."""
        inputs = {"name": name, "media_type": "100GBASE-SR4", "description": "uplink"}
        interface = InterfaceTransceiver.model_validate(inputs)
        assert interface.expanded_interfaces == expected
        assert interface.model_dump() == {**inputs, "name": normalized}

    @pytest.mark.parametrize(
        ("model_params", "error_match"),
        [
            pytest.param(
                {"name": "Ethernet1"},
                r"media_type\s+Field required",
                id="missing-media-type",
            ),
            pytest.param(
                {"name": "Ethernet1", "media_type": "100GBASE-SR4", "status": "up"},
                r"Extra inputs are not permitted",
                id="extra-interface-state-field",
            ),
        ],
    )
    def test_invalid(self, model_params: dict, error_match: str) -> None:
        """Require the transceiver fields and forbid unrelated interface state fields."""
        with pytest.raises(ValidationError, match=error_match):
            InterfaceTransceiver.model_validate(model_params)


class TestVerifyInterfacesTransceiverTypeInput:
    """Test anta.tests.interfaces.VerifyInterfacesTransceiverType.Input."""

    def test_expansion_preserves_inputs_and_metadata(self) -> None:
        """Expand entries lazily while preserving compact serialization, order and metadata."""
        interfaces = [
            {"name": "et1-2,4", "media_type": "100GBASE-SR4", "description": "uplink"},
            {"name": "Ethernet49/1-2", "media_type": "25GBASE-CR"},
            {"name": "eth50", "media_type": "100GBASE-CR4"},
        ]
        inputs = VerifyInterfacesTransceiverType.Input.model_validate({"interfaces": interfaces})
        assert all(isinstance(interface, InterfaceTransceiver) for interface in inputs.interfaces)
        normalized_interfaces = [
            {"name": "Ethernet1-2,4", "media_type": "100GBASE-SR4", "description": "uplink"},
            {"name": "Ethernet49/1-2", "media_type": "25GBASE-CR"},
            {"name": "Ethernet50", "media_type": "100GBASE-CR4"},
        ]
        assert inputs.model_dump(exclude_unset=True)["interfaces"] == normalized_interfaces

        expanded = inputs.expanded_interfaces
        assert [interface.model_dump() for interface in expanded] == [
            {"name": "Ethernet1", "media_type": "100GBASE-SR4", "description": "uplink"},
            {"name": "Ethernet2", "media_type": "100GBASE-SR4", "description": "uplink"},
            {"name": "Ethernet4", "media_type": "100GBASE-SR4", "description": "uplink"},
            {"name": "Ethernet49/1", "media_type": "25GBASE-CR", "description": None},
            {"name": "Ethernet49/2", "media_type": "25GBASE-CR", "description": None},
            {"name": "Ethernet50", "media_type": "100GBASE-CR4", "description": None},
        ]
        expanded[0].description = "changed"
        assert inputs.model_dump(exclude_unset=True)["interfaces"] == normalized_interfaces
        assert inputs.expanded_interfaces[0].description == "uplink"

    @pytest.mark.parametrize(
        ("names", "duplicate"),
        [
            pytest.param(["Ethernet1-3", "et1-3"], "Ethernet1", id="abbreviated-duplicate-range"),
            pytest.param(["Ethernet1-3", "eth3-5"], "Ethernet3", id="overlapping-ranges"),
            pytest.param(["Ethernet1/1-3,3-5"], "Ethernet1/3", id="overlap-within-one-entry"),
            pytest.param(["Ethernet49-52/1", "et50/1"], "Ethernet50/1", id="overlapping-module-range"),
            pytest.param(["Ethernet1/1-Ethernet1/3", "eth1/2"], "Ethernet1/2", id="overlapping-endpoint-range"),
        ],
    )
    def test_overlapping_interfaces(self, names: list[str], duplicate: str) -> None:
        """Reject duplicate normalized names during input validation."""
        interfaces = [{"name": name, "media_type": "100GBASE-SR4"} for name in names]
        with pytest.raises(ValidationError) as error:
            VerifyInterfacesTransceiverType.Input.model_validate({"interfaces": interfaces})
        assert f"Interface: {duplicate} - Specified more than once after range expansion" in str(error.value)

    def test_duplicate_with_different_media_types(self) -> None:
        """Reject conflicting expected media types for the same normalized interface."""
        interfaces = [
            {"name": "Ethernet1-3", "media_type": "100GBASE-SR4"},
            {"name": "et2", "media_type": "25GBASE-CR"},
        ]
        with pytest.raises(ValidationError, match="Interface: Ethernet2 - Specified more than once"):
            VerifyInterfacesTransceiverType.Input.model_validate({"interfaces": interfaces})


class TestVerifyInterfacesOpticsTemperatureInput:
    """Test anta.tests.interfaces.VerifyInterfacesOpticsTemperature.Input."""

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces", "max_transceiver_temperature"),
        [
            pytest.param(["Ethernet1"], ["Ethernet2"], 10.00, id="valid-interfaces-is-given"),
        ],
    )
    def test_valid(
        self,
        interfaces: list[EthernetInterface],
        ignored_interfaces: list[EthernetInterface],
        max_transceiver_temperature: float,
    ) -> None:
        """Test VerifyInterfacesOpticsTemperature.Input valid inputs."""
        VerifyInterfacesOpticsTemperature.Input(
            interfaces=interfaces, ignored_interfaces=ignored_interfaces, max_transceiver_temperature=max_transceiver_temperature
        )

    @pytest.mark.parametrize(
        ("interfaces", "ignored_interfaces", "max_transceiver_temperature"),
        [
            pytest.param(["Ethernet1"], ["Ethernet1"], 10.00, id="invalid-interfaces"),
            pytest.param(["et1"], ["Ethernet1"], 10, id="invalid-interfaces-abbreviation"),
        ],
    )
    def test_invalid(
        self,
        interfaces: list[EthernetInterface],
        ignored_interfaces: list[EthernetInterface],
        max_transceiver_temperature: float,
    ) -> None:
        """Test VerifyInterfacesOpticsTemperature.Input invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyInterfacesOpticsTemperature.Input(
                interfaces=interfaces, ignored_interfaces=ignored_interfaces, max_transceiver_temperature=max_transceiver_temperature
            )
