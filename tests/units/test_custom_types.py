# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Tests for `anta.custom_types`.

The intention is only to test here what is not used already in other places.

TODO: Expand later.
"""

from __future__ import annotations

import re

import pytest
from pydantic import TypeAdapter, ValidationError

from anta.custom_types import (
    REGEXP_ETHERNET_INTERFACE,
    REGEXP_INTERFACE_ID,
    REGEXP_PATH_MARKERS,
    REGEXP_PORT_CHANNEL_INTERFACE,
    REGEXP_TYPE_EOS_INTERFACE,
    REGEXP_TYPE_HOSTNAME,
    REGEXP_TYPE_VXLAN_SRC_INTERFACE,
    EthernetInterfaceRange,
    aaa_group_prefix,
    bgp_multiprotocol_capabilities_abbreviations,
    convert_reload_cause,
    expand_interface_range,
    interface_autocomplete,
    interface_case_sensitivity,
    snmp_v3_prefix,
    validate_regex,
)

# ------------------------------------------------------------------------------
# TEST custom_types.py regular expressions
# ------------------------------------------------------------------------------


def test_regexp_path_markers() -> None:
    """Test REGEXP_PATH_MARKERS."""
    # Test strings that should match the pattern
    assert re.search(REGEXP_PATH_MARKERS, "show/bgp/interfaces") is not None
    assert re.search(REGEXP_PATH_MARKERS, "show\\bgp") is not None
    assert re.search(REGEXP_PATH_MARKERS, "show bgp") is not None

    # Test strings that should not match the pattern
    assert re.search(REGEXP_PATH_MARKERS, "aaaa") is None
    assert re.search(REGEXP_PATH_MARKERS, "11111") is None
    assert re.search(REGEXP_PATH_MARKERS, ".[]?<>") is None


def test_regexp_type_interface_id() -> None:
    """Test REGEXP_INTERFACE_ID."""
    intf_id_re = re.compile(f"{REGEXP_INTERFACE_ID}")

    # Test strings that should match the pattern
    assert intf_id_re.search("123") is not None
    assert intf_id_re.search("123/456") is not None
    assert intf_id_re.search("123.456") is not None
    assert intf_id_re.search("123/456.789") is not None


def test_regexp_type_eos_interface() -> None:
    """Test REGEXP_TYPE_EOS_INTERFACE."""
    # Test strings that should match the pattern
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Ethernet0") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Vlan100") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Port-Channel1/0") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Loopback0.1") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Management0/0/0") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Tunnel1") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Vxlan1") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Fabric1") is not None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Dps1") is not None

    # Test strings that should not match the pattern
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Ethernet") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Vlan") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Port-Channel") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Loopback.") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Management/") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Tunnel") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Vxlan") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Fabric") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Dps") is None

    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Ethernet1/a") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Port-Channel-100") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Loopback.10") is None
    assert re.match(REGEXP_TYPE_EOS_INTERFACE, "Management/10") is None


def test_regexp_type_vxlan_src_interface() -> None:
    """Test REGEXP_TYPE_VXLAN_SRC_INTERFACE."""
    # Test strings that should match the pattern
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback0") is not None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback1") is not None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback99") is not None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback100") is not None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback8190") is not None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Dps1") is not None

    # Test strings that should not match the pattern
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback") is None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback8192") is None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback9001") is None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Loopback9000") is None
    assert re.match(REGEXP_TYPE_VXLAN_SRC_INTERFACE, "Dps2") is None


def test_regexp_port_channel_interface() -> None:
    """Test REGEXP_PORT_CHANNEL_INTERFACE."""
    # Test strings that should match the pattern
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel5") is not None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel100") is not None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel999") is not None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel1000") is not None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel1000.1") is not None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel123456") is not None

    # Test strings that should not match the pattern
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port_Channel") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port_Channel1000") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port_Channel5/1") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel-100") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel1000.1.1") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel1.") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel 1") is None
    assert re.match(REGEXP_PORT_CHANNEL_INTERFACE, "Port-Channel1234567") is None


def test_regexp_ethernet_interface() -> None:
    """Test REGEXP_ETHERNET_INTERFACE."""
    # Test strings that should match the pattern
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet5") is not None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet100") is not None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet999") is not None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1000") is not None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1/1") is not None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1/1/1") is not None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1000.1") is not None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1/1.1") is not None

    # Test strings that should not match the pattern
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet") is None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1/1/1/1") is None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1.1.1") is None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1/1.1.1") is None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "ethernet1") is None
    assert re.match(REGEXP_ETHERNET_INTERFACE, "Ethernet1/") is None


def test_regexp_type_hostname() -> None:
    """Test REGEXP_TYPE_HOSTNAME."""
    # Test strings that should match the pattern
    assert re.match(REGEXP_TYPE_HOSTNAME, "hostname") is not None
    assert re.match(REGEXP_TYPE_HOSTNAME, "hostname.com") is not None
    assert re.match(REGEXP_TYPE_HOSTNAME, "host-name.com") is not None
    assert re.match(REGEXP_TYPE_HOSTNAME, "host.name.com") is not None
    assert re.match(REGEXP_TYPE_HOSTNAME, "host-name1.com") is not None

    # Test strings that should not match the pattern
    assert re.match(REGEXP_TYPE_HOSTNAME, "-hostname.com") is None
    assert re.match(REGEXP_TYPE_HOSTNAME, ".hostname.com") is None
    assert re.match(REGEXP_TYPE_HOSTNAME, "hostname-.com") is None
    assert re.match(REGEXP_TYPE_HOSTNAME, "hostname..com") is None


# ------------------------------------------------------------------------------
# TEST custom_types.py functions
# ------------------------------------------------------------------------------


def test_interface_autocomplete_success() -> None:
    """Test interface_autocomplete with valid inputs."""
    assert interface_autocomplete("et1") == "Ethernet1"
    assert interface_autocomplete("et1/1") == "Ethernet1/1"
    assert interface_autocomplete("et1.1") == "Ethernet1.1"
    assert interface_autocomplete("et1/1.1") == "Ethernet1/1.1"
    assert interface_autocomplete("eth2") == "Ethernet2"
    assert interface_autocomplete("po3") == "Port-Channel3"
    assert interface_autocomplete("lo4") == "Loopback4"
    assert interface_autocomplete("Po1000") == "Port-Channel1000"
    assert interface_autocomplete("Po 1000") == "Port-Channel1000"
    assert interface_autocomplete("Vl1000") == "Vlan1000"


def test_interface_autocomplete_no_alias() -> None:
    """Test interface_autocomplete with inputs that don't have aliases."""
    assert interface_autocomplete("GigabitEthernet1") == "GigabitEthernet1"
    assert interface_autocomplete("Vlan10") == "Vlan10"
    assert interface_autocomplete("Tunnel100") == "Tunnel100"


def test_interface_autocomplete_failure() -> None:
    """Trigger ValueError for interface_autocomplete."""
    with pytest.raises(ValueError, match="Could not parse interface ID in interface"):
        interface_autocomplete("ThisIsNotAnInterface")


@pytest.mark.parametrize(
    ("str_input", "expected_output"),
    [
        pytest.param("L2VPNEVPN", "l2VpnEvpn", id="l2VpnEvpn"),
        pytest.param("IPv4 Labeled Unicast", "ipv4MplsLabels", id="ipv4MplsLabels"),
        pytest.param("ipv4-mpls-vpn", "ipv4MplsVpn", id="ipv4MplsVpn"),
        pytest.param("ipv4_unicast", "ipv4Unicast", id="ipv4Unicast"),
        pytest.param("ipv4 Mvpn", "ipv4Mvpn", id="ipv4Mvpn"),
        pytest.param("ipv4_Flow-Spec Vpn", "ipv4FlowSpecVpn", id="ipv4FlowSpecVpn"),
        pytest.param("Dynamic-Path-Selection", "dps", id="dps"),
        pytest.param("ipv6unicast", "ipv6Unicast", id="ipv6Unicast"),
        pytest.param("IPv4-Multicast", "ipv4Multicast", id="ipv4Multicast"),
        pytest.param("IPv6_multicast", "ipv6Multicast", id="ipv6Multicast"),
        pytest.param("ipv6_Mpls-Labels", "ipv6MplsLabels", id="ipv6MplsLabels"),
        pytest.param("IPv4_SR_TE", "ipv4SrTe", id="ipv4SrTe"),
        pytest.param("iPv6-sR-tE", "ipv6SrTe", id="ipv6SrTe"),
        pytest.param("ipv6_mpls-vpn", "ipv6MplsVpn", id="ipv6MplsVpn"),
        pytest.param("IPv4 Flow-spec", "ipv4FlowSpec", id="ipv4FlowSpec"),
        pytest.param("IPv6Flow_spec", "ipv6FlowSpec", id="ipv6FlowSpec"),
        pytest.param("ipv6 Flow-Spec Vpn", "ipv6FlowSpecVpn", id="ipv6FlowSpecVpn"),
        pytest.param("L2VPN VPLS", "l2VpnVpls", id="l2VpnVpls"),
        pytest.param("link-state", "linkState", id="linkState"),
        pytest.param("RT_Membership", "rtMembership", id="rtMembership"),
        pytest.param("ipv4-RT_Membership", "rtMembership", id="rtMembership"),
    ],
)
def test_bgp_multiprotocol_capabilities_abbreviations(str_input: str, expected_output: str) -> None:
    """Test bgp_multiprotocol_capabilities_abbreviations."""
    assert bgp_multiprotocol_capabilities_abbreviations(str_input) == expected_output


def test_aaa_group_prefix_known_method() -> None:
    """Test aaa_group_prefix with a known method."""
    assert aaa_group_prefix("local") == "local"
    assert aaa_group_prefix("none") == "none"
    assert aaa_group_prefix("logging") == "logging"


def test_aaa_group_prefix_unknown_method() -> None:
    """Test aaa_group_prefix with an unknown method."""
    assert aaa_group_prefix("demo") == "group demo"
    assert aaa_group_prefix("group1") == "group group1"


def test_interface_case_sensitivity_lowercase() -> None:
    """Test interface_case_sensitivity with lowercase inputs."""
    assert interface_case_sensitivity("ethernet") == "Ethernet"
    assert interface_case_sensitivity("vlan") == "Vlan"
    assert interface_case_sensitivity("loopback") == "Loopback"


def test_interface_case_sensitivity_mixed_case() -> None:
    """Test interface_case_sensitivity with mixed case inputs."""
    assert interface_case_sensitivity("Ethernet") == "Ethernet"
    assert interface_case_sensitivity("Vlan") == "Vlan"
    assert interface_case_sensitivity("Loopback") == "Loopback"


def test_interface_case_sensitivity_uppercase() -> None:
    """Test interface_case_sensitivity with uppercase inputs."""
    assert interface_case_sensitivity("ETHERNET") == "ETHERNET"
    assert interface_case_sensitivity("VLAN") == "VLAN"
    assert interface_case_sensitivity("LOOPBACK") == "LOOPBACK"


@pytest.mark.parametrize(
    "str_input",
    [
        REGEXP_PORT_CHANNEL_INTERFACE,
        REGEXP_INTERFACE_ID,
        REGEXP_PATH_MARKERS,
        REGEXP_TYPE_EOS_INTERFACE,
        REGEXP_TYPE_HOSTNAME,
        REGEXP_TYPE_VXLAN_SRC_INTERFACE,
    ],
)
def test_validate_regex_valid(str_input: str) -> None:
    """Test validate_regex with valid regex."""
    assert validate_regex(str_input) == str_input


@pytest.mark.parametrize(
    ("str_input", "error"),
    [
        pytest.param("[", "Invalid regex: unterminated character set at position 0", id="unterminated character"),
        pytest.param("\\", r"Invalid regex: bad escape \(end of pattern\) at position 0", id="bad escape"),
    ],
)
def test_validate_regex_invalid(str_input: str, error: str) -> None:
    """Test validate_regex with invalid regex."""
    with pytest.raises(ValueError, match=error):
        validate_regex(str_input)


def test_snmp_v3_prefix_valid_input() -> None:
    """Test snmp_v3_prefix with valid authentication type."""
    assert snmp_v3_prefix("auth") == "v3Auth"
    assert snmp_v3_prefix("noauth") == "v3NoAuth"
    assert snmp_v3_prefix("priv") == "v3Priv"


@pytest.mark.parametrize(
    ("str_input", "expected_output"),
    [
        pytest.param("Ztp", "System reloaded due to Zero Touch Provisioning", id="valid"),
        pytest.param("USER", "Reload requested by the user.", id="valid"),
        pytest.param("fpga", "Reload requested after FPGA upgrade", id="valid"),
    ],
)
def test_convert_reload_cause(str_input: str, expected_output: str) -> None:
    """Test convert_reload_cause."""
    assert convert_reload_cause(str_input) == expected_output


@pytest.mark.parametrize(
    ("str_input"),
    [
        pytest.param("ztp2", id="invalid"),
    ],
)
def test_invalid_convert_reload_cause(str_input: str) -> None:
    """Test invalid convert_reload_cause."""
    with pytest.raises(ValueError, match=r"Invalid reload cause: 'ztp2' - expected causes are \['ZTP', 'USER', 'FPGA', 'USER_HITLESS'\]"):
        convert_reload_cause(str_input)


@pytest.mark.parametrize(
    ("pattern", "expected"),
    [
        pytest.param("Ethernet1", ["Ethernet1"], id="single-interface"),
        pytest.param("Ethernet1-3", ["Ethernet1", "Ethernet2", "Ethernet3"], id="range"),
        pytest.param("Ethernet1,5", ["Ethernet1", "Ethernet5"], id="comma-separated-reuse-prefix"),
        pytest.param("et1-3", ["Ethernet1", "Ethernet2", "Ethernet3"], id="abbreviation-range"),
        pytest.param("eth1-eth3", ["Ethernet1", "Ethernet2", "Ethernet3"], id="repeated-prefix-range"),
        pytest.param("Ethernet1/1-2", ["Ethernet1/1", "Ethernet1/2"], id="multi-level-slot"),
        pytest.param("Ethernet1/1-Ethernet1/3", ["Ethernet1/1", "Ethernet1/2", "Ethernet1/3"], id="full-port-endpoints"),
        pytest.param("Ethernet49-52/1", ["Ethernet49/1", "Ethernet50/1", "Ethernet51/1", "Ethernet52/1"], id="module-range"),
        pytest.param("Ethernet49/1-52/1", ["Ethernet49/1", "Ethernet50/1", "Ethernet51/1", "Ethernet52/1"], id="module-endpoints"),
        pytest.param("et49/1-Eth52/1", ["Ethernet49/1", "Ethernet50/1", "Ethernet51/1", "Ethernet52/1"], id="mixed-endpoint-aliases"),
        pytest.param("Ethernet1/2-3/4", ["Ethernet1/2/4", "Ethernet1/3/4"], id="parent-range"),
        pytest.param("Ethernet1/1/1-Ethernet1/2/1", ["Ethernet1/1/1", "Ethernet1/2/1"], id="full-parent-endpoints"),
        pytest.param(
            "Ethernet1-2/3-4/5-6",
            ["Ethernet1/3/5", "Ethernet1/3/6", "Ethernet1/4/5", "Ethernet1/4/6", "Ethernet2/3/5", "Ethernet2/3/6", "Ethernet2/4/5", "Ethernet2/4/6"],
            id="module-parent-port-product",
        ),
        pytest.param(
            "Ethernet1/1-2.10-11",
            ["Ethernet1/1.10", "Ethernet1/1.11", "Ethernet1/2.10", "Ethernet1/2.11"],
            id="port-subinterface-product",
        ),
        pytest.param("Ethernet1.10-Ethernet1.12", ["Ethernet1.10", "Ethernet1.11", "Ethernet1.12"], id="full-subinterface-endpoints"),
        pytest.param("Ethernet1/1-Ethernet1/3,5", ["Ethernet1/1", "Ethernet1/2", "Ethernet1/3", "Ethernet1/5"], id="inherit-endpoint-slots"),
        pytest.param("Ethernet1-2/3,5", ["Ethernet1/3", "Ethernet2/3", "Ethernet1/5", "Ethernet2/5"], id="inherit-ranged-slots"),
        pytest.param("Ethernet1/1-2,5", ["Ethernet1/1", "Ethernet1/2", "Ethernet1/5"], id="inherit-slots-without-prefix"),
        pytest.param("Ethernet1/1,2/5", ["Ethernet1/1", "Ethernet2/5"], id="explicit-slots-without-prefix"),
        pytest.param("Ethernet1/1,Ethernet5,6", ["Ethernet1/1", "Ethernet5", "Ethernet6"], id="same-prefix-resets-slots"),
        pytest.param("et1/1,po5,6", ["Ethernet1/1", "Port-Channel5", "Port-Channel6"], id="different-prefix-resets-slots"),
        pytest.param("Ethernet1.10", ["Ethernet1.10"], id="single-subinterface"),
        pytest.param("Ethernet1.10-15", ["Ethernet1.10", "Ethernet1.11", "Ethernet1.12", "Ethernet1.13", "Ethernet1.14", "Ethernet1.15"], id="subinterface-range"),
    ],
)
def test_expand_interface_range_valid(pattern: str, expected: list[str]) -> None:
    """Test expand_interface_range with valid patterns."""
    assert expand_interface_range(pattern) == expected


@pytest.mark.parametrize(
    ("pattern", "error_match"),
    [
        pytest.param("Ethernet", r"Invalid interface pattern: Ethernet", id="no-port-number"),
        pytest.param("1-3", r"Invalid interface pattern: 1-3", id="no-prefix"),
        pytest.param("Ethernet3-1", r"Reverse range not supported: Ethernet3-1 \(start 3 > end 1\)", id="reverse-range"),
        pytest.param("Ethernet1-1001", r"Range too large \(>1000\): Ethernet1-1001 \(1001 items\)", id="oversized-range"),
        pytest.param(
            "Ethernet1-1000,1001-2000",
            r"Range too large \(>1000\): Ethernet1-1000,1001-2000 \(2000 items\)",
            id="oversized-combined-ranges",
        ),
        pytest.param(
            "Ethernet1-1000,1001",
            r"Range too large \(>1000\): Ethernet1-1000,1001 \(1001 items\)",
            id="range-plus-single-exceeds-limit",
        ),
        pytest.param("Ethernet1.15-10", r"Reverse range not supported: Ethernet1.15-10 \(start 15 > end 10\)", id="reverse-subinterface-range"),
        pytest.param("Ethernet52-49/1", "Reverse range not supported", id="reversed-module-range"),
        pytest.param("Ethernet1/4-3/5", "Reverse range not supported", id="reversed-parent-range"),
        pytest.param("Ethernet1/2/4-3", "Reverse range not supported", id="reversed-port-range"),
        pytest.param("Ethernet1-2/3.12-10", "Reverse range not supported", id="reversed-subinterface-product"),
        pytest.param("Ethernet52/1-Ethernet49/1", "Reverse range not supported", id="reversed-endpoints"),
        pytest.param("Ethernet1/1-Ethernet1", "Invalid interface pattern", id="mismatched-endpoint-depth"),
        pytest.param("Ethernet1/1-Loopback1/3", "Invalid interface pattern", id="mismatched-endpoint-prefix"),
        pytest.param("Ethernet1/1-Ethernet1/3garbage", "Invalid interface pattern", id="trailing-endpoint-garbage"),
        pytest.param("Ethernet1/1-2/3-4/5", "Invalid interface pattern", id="too-many-hierarchy-levels"),
        pytest.param("Ethernet1,", "Invalid interface pattern", id="trailing-comma"),
        pytest.param("Ethernet1,,2", "Invalid interface pattern", id="empty-segment"),
        pytest.param("Ethernet1//2-3", "Invalid interface pattern", id="malformed-slots"),
        pytest.param("Ethernet1-1000/1-1000", r"Range too large \(>1000\): .* \(1000000 items\)", id="oversized-cartesian-product"),
        pytest.param("Ethernet1-10/1-10/1-10.1-2", r"Range too large \(>1000\): .* \(2000 items\)", id="oversized-four-level-product"),
    ],
)
def test_expand_interface_range_invalid(pattern: str, error_match: str) -> None:
    """Test expand_interface_range with invalid patterns."""
    with pytest.raises(ValueError, match=error_match):
        expand_interface_range(pattern)


@pytest.mark.parametrize(
    ("pattern", "max_range_size", "expected"),
    [
        pytest.param("Ethernet1-2,3", 3, ["Ethernet1", "Ethernet2", "Ethernet3"], id="range-and-single"),
        pytest.param("Ethernet1,2,3", 3, ["Ethernet1", "Ethernet2", "Ethernet3"], id="singles"),
        pytest.param("Ethernet1.1-2,Ethernet2.1", 3, ["Ethernet1.1", "Ethernet1.2", "Ethernet2.1"], id="subinterfaces"),
        pytest.param("Ethernet1-2/3-4", 4, ["Ethernet1/3", "Ethernet1/4", "Ethernet2/3", "Ethernet2/4"], id="cartesian-product"),
    ],
)
def test_expand_interface_range_at_total_limit(pattern: str, max_range_size: int, expected: list[str]) -> None:
    """Allow a combined expansion exactly equal to a custom maximum."""
    assert expand_interface_range(pattern, max_range_size=max_range_size) == expected


@pytest.mark.parametrize(
    "pattern",
    [
        pytest.param("Ethernet1-2,3-4", id="ranges"),
        pytest.param("Ethernet1,2,3,4", id="singles"),
        pytest.param("Ethernet1.1-2,Ethernet2.1-2", id="subinterfaces"),
        pytest.param("Ethernet1-2,Ethernet2/1-2", id="mixed-ranges"),
        pytest.param("Ethernet1-2/3-4", id="cartesian-product"),
        pytest.param("Ethernet1-2/3,Ethernet4/1-2", id="product-and-comma-segment"),
    ],
)
def test_expand_interface_range_exceeds_total_limit(pattern: str) -> None:
    """Reject combined expansions above a custom maximum even when each segment fits."""
    with pytest.raises(ValueError, match=r"Range too large \(>3\): .* \(4 items\)"):
        expand_interface_range(pattern, max_range_size=3)


class TestEthernetInterfaceRange:
    """Test anta.custom_types.EthernetInterfaceRange."""

    adapter = TypeAdapter(EthernetInterfaceRange)

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            ("et1", "Ethernet1"),
            ("ETHERNET1", "Ethernet1"),
            ("eth1-eth3", "Ethernet1-3"),
            ("Ethernet1-1", "Ethernet1-1"),
            ("Ethernet1-3,eth5,7-8", "Ethernet1-3,Ethernet5,7-8"),
            ("et1/1-ETH1/3", "Ethernet1/1-Ethernet1/3"),
            ("et49/1-52/1", "Ethernet49/1-52/1"),
            ("Ethernet1-2/3-4/5-6.10-11", "Ethernet1-2/3-4/5-6.10-11"),
            (" et1-2, eth4 ", "Ethernet1-2,Ethernet4"),
        ],
    )
    def test_valid(self, value: str, expected: str) -> None:
        """Normalize the range string without expanding its stored representation."""
        assert self.adapter.validate_python(value) == expected

    @pytest.mark.parametrize(
        ("value", "error_match"),
        [
            pytest.param("", "Invalid interface pattern", id="empty"),
            pytest.param("Ethernet3-1", "Reverse range not supported", id="reversed-range"),
            pytest.param("Ethernet1-1000,1001-2000", "Range too large", id="oversized-combined-ranges"),
            pytest.param("Ethernet1/1-Ethernet1/3garbage", "Invalid interface pattern", id="trailing-endpoint-garbage"),
            pytest.param("Loopback1", "String should match pattern", id="non-ethernet-single"),
            pytest.param("Ethernet1,Loopback2", "String should match pattern", id="mixed-interface-types"),
            pytest.param(["Ethernet3-1"], "Input should be a valid string", id="reversed-range-in-list"),
        ],
    )
    def test_invalid(self, value: object, error_match: str) -> None:
        """Reject malformed syntax, non-Ethernet interfaces and non-string input."""
        with pytest.raises(ValidationError, match=error_match):
            self.adapter.validate_python(value)
