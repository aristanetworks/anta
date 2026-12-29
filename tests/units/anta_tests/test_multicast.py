# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Test inputs for anta.tests.multicast."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import pytest
from pydantic import BaseModel, ValidationError

from anta.result_manager.models import AntaTestStatus
from anta.tests.multicast import (
    VerifyIGMPSnoopingGlobal,
    VerifyIGMPSnoopingGroupMemberships,
    VerifyIGMPSnoopingVlans,
    VerifyIGMPSnoopingVlanState,
)
from tests.units.anta_tests import test  # noqa: F401 - Pytest collects this imported test function.

if TYPE_CHECKING:
    from tests.units.anta_tests import AntaUnitTestData

DATA: AntaUnitTestData = {
    (VerifyIGMPSnoopingVlans, "success-enabled"): {
        "eos_data": [
            {
                "reportFlooding": "disabled",
                "igmpSnoopingState": "enabled",
                "vlans": {
                    "1": {
                        "reportFlooding": "disabled",
                        "proxyActive": False,
                        "groupsOverrun": False,
                        "multicastRouterLearningMode": "pim-dvmrp",
                        "igmpSnoopingState": "enabled",
                        "pruningActive": False,
                        "maxGroups": 65534,
                        "immediateLeave": "default",
                        "floodingTraffic": True,
                    },
                    "42": {
                        "reportFlooding": "disabled",
                        "proxyActive": False,
                        "groupsOverrun": False,
                        "multicastRouterLearningMode": "pim-dvmrp",
                        "igmpSnoopingState": "enabled",
                        "pruningActive": False,
                        "maxGroups": 65534,
                        "immediateLeave": "default",
                        "floodingTraffic": True,
                    },
                },
                "robustness": 2,
                "immediateLeave": "enabled",
                "reportFloodingSwitchPorts": [],
            }
        ],
        "inputs": {"vlans": {1: True, 42: True}},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingVlans, "success-disabled"): {
        "eos_data": [
            {
                "reportFlooding": "disabled",
                "igmpSnoopingState": "enabled",
                "vlans": {
                    "42": {
                        "reportFlooding": "disabled",
                        "proxyActive": False,
                        "groupsOverrun": False,
                        "multicastRouterLearningMode": "pim-dvmrp",
                        "igmpSnoopingState": "disabled",
                        "pruningActive": False,
                        "maxGroups": 65534,
                        "immediateLeave": "default",
                        "floodingTraffic": True,
                    }
                },
                "robustness": 2,
                "immediateLeave": "enabled",
                "reportFloodingSwitchPorts": [],
            }
        ],
        "inputs": {"vlans": {42: False}},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingVlans, "failure-missing-vlan"): {
        "eos_data": [
            {
                "reportFlooding": "disabled",
                "igmpSnoopingState": "enabled",
                "vlans": {
                    "1": {
                        "reportFlooding": "disabled",
                        "proxyActive": False,
                        "groupsOverrun": False,
                        "multicastRouterLearningMode": "pim-dvmrp",
                        "igmpSnoopingState": "enabled",
                        "pruningActive": False,
                        "maxGroups": 65534,
                        "immediateLeave": "default",
                        "floodingTraffic": True,
                    }
                },
                "robustness": 2,
                "immediateLeave": "enabled",
                "reportFloodingSwitchPorts": [],
            }
        ],
        "inputs": {"vlans": {1: False, 42: False}},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["VLAN1 - Incorrect IGMP state - Expected: disabled Actual: enabled", "Supplied vlan 42 is not present on the device"],
        },
    },
    (VerifyIGMPSnoopingVlans, "failure-wrong-state"): {
        "eos_data": [
            {
                "reportFlooding": "disabled",
                "igmpSnoopingState": "enabled",
                "vlans": {
                    "1": {
                        "reportFlooding": "disabled",
                        "proxyActive": False,
                        "groupsOverrun": False,
                        "multicastRouterLearningMode": "pim-dvmrp",
                        "igmpSnoopingState": "disabled",
                        "pruningActive": False,
                        "maxGroups": 65534,
                        "immediateLeave": "default",
                        "floodingTraffic": True,
                    }
                },
                "robustness": 2,
                "immediateLeave": "enabled",
                "reportFloodingSwitchPorts": [],
            }
        ],
        "inputs": {"vlans": {1: True}},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["VLAN1 - Incorrect IGMP state - Expected: enabled Actual: disabled"]},
    },
    (VerifyIGMPSnoopingVlanState, "success-all-states"): {
        "eos_data": [
            {
                "vlans": {
                    "102": {
                        "igmpSnoopingState": "enabled",
                        "pruningActive": True,
                        "proxyActive": False,
                        "evpnProxyActive": True,
                        "floodingTraffic": False,
                    }
                }
            }
        ],
        "inputs": {
            "vlans": {
                102: {
                    "snooping_enabled": True,
                    "pruning_active": True,
                    "evpn_proxy_active": True,
                    "flooding_traffic": False,
                }
            }
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingVlanState, "success-subset-of-states"): {
        "eos_data": [{"vlans": {"102": {"pruningActive": True}}}],
        "inputs": {"vlans": {102: {"pruning_active": True}}},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingVlanState, "failure-wrong-state"): {
        "eos_data": [
            {
                "vlans": {
                    "102": {
                        "igmpSnoopingState": "disabled",
                        "pruningActive": False,
                        "proxyActive": True,
                        "evpnProxyActive": False,
                        "floodingTraffic": True,
                    }
                }
            }
        ],
        "inputs": {
            "vlans": {
                102: {
                    "snooping_enabled": True,
                    "pruning_active": True,
                    "evpn_proxy_active": True,
                    "flooding_traffic": False,
                }
            }
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "VLAN 102: IGMP snooping state - Expected: enabled Actual: disabled",
                "VLAN 102: IGMP pruning - Expected: True Actual: False",
                "VLAN 102: EVPN proxy - Expected: True Actual: False",
                "VLAN 102: VLAN flooding - Expected: False Actual: True",
            ],
        },
    },
    (VerifyIGMPSnoopingVlanState, "failure-missing-vlan-and-state"): {
        "eos_data": [{"vlans": {"102": {"igmpSnoopingState": "enabled"}}}],
        "inputs": {
            "vlans": {
                102: {"pruning_active": True},
                103: {"snooping_enabled": False},
            }
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "VLAN 102: IGMP pruning state is missing or invalid",
                "VLAN 103 is missing from IGMP snooping state",
            ],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "success-includes-all-sources"): {
        "eos_data": [("Vlan Group Source Type Ports\n------------------------------\n102 232.1.1.1 192.0.2.10 IN Et1,Et2\n102 232.1.1.1 192.0.2.11 IN Ethernet1\n")],
        "inputs": {
            "memberships": [
                {
                    "vlan": 102,
                    "group": "232.1.1.1",
                    "interface": "Ethernet1",
                    "filter_mode": "INCLUDE",
                    "sources": ["192.0.2.10", "192.0.2.11"],
                }
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingGroupMemberships, "success-asm-eos-dash-mode"): {
        "eos_data": [
            (
                "IGMP Snooping Group Membership\n"
                "EX : Filter mode Exclude\n"
                "IN : Filter mode Include\n"
                "VLAN  Group            Source           Mode  Uptime       Members\n"
                "----  ---------------  ---------------  ----  -----------  --------------------------------\n"
                "102   225.0.1.4        *                -     5d23h31m18   Et29\n"
                "102   *                *                -     -            Switch\n"
            )
        ],
        "inputs": {"memberships": [{"vlan": 102, "group": "225.0.1.4", "interface": "Ethernet29"}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-wrong-vlan-and-interface"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 232.1.1.1 192.0.2.10 IN Ethernet2\n"],
        "inputs": {"memberships": [{"vlan": 103, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["No local 232.1.1.1 membership on VLAN 103/Ethernet1"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-filter-mode"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 232.1.1.1 192.0.2.10 EX Ethernet1\n"],
        "inputs": {
            "memberships": [
                {
                    "vlan": 102,
                    "group": "232.1.1.1",
                    "interface": "Ethernet1",
                    "filter_mode": "INCLUDE",
                }
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["No INCLUDE membership for 232.1.1.1 on VLAN 102/Ethernet1"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-missing-source"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 232.1.1.1 192.0.2.10 IN Ethernet1\n"],
        "inputs": {
            "memberships": [
                {
                    "vlan": 102,
                    "group": "232.1.1.1",
                    "interface": "Ethernet1",
                    "filter_mode": "INCLUDE",
                    "sources": ["192.0.2.10", "192.0.2.11"],
                }
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["No INCLUDE source 192.0.2.11 for 232.1.1.1 on VLAN 102/Ethernet1"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-membership-absent"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 232.1.1.2 192.0.2.10 IN Ethernet1\n"],
        "inputs": {"memberships": [{"vlan": 102, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["No local 232.1.1.1 membership on VLAN 102/Ethernet1"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-unrecognized-output"): {
        "eos_data": ["This command output no longer uses a supported format\n"],
        "inputs": {"memberships": [{"vlan": 102, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["IGMP snooping groups output format is not recognized"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-empty-output"): {
        "eos_data": [""],
        "inputs": {"memberships": [{"vlan": 102, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["IGMP snooping groups output is missing or empty"],
        },
    },
    (VerifyIGMPSnoopingGlobal, "success-enabled"): {
        "eos_data": [{"reportFlooding": "disabled", "igmpSnoopingState": "enabled", "robustness": 2, "immediateLeave": "enabled", "reportFloodingSwitchPorts": []}],
        "inputs": {"enabled": True},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingGlobal, "success-disabled"): {
        "eos_data": [{"reportFlooding": "disabled", "igmpSnoopingState": "disabled"}],
        "inputs": {"enabled": False},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingGlobal, "failure-wrong-state"): {
        "eos_data": [{"reportFlooding": "disabled", "igmpSnoopingState": "disabled"}],
        "inputs": {"enabled": True},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["IGMP state is not valid - Expected: enabled Actual: disabled"]},
    },
    (VerifyIGMPSnoopingVlanState, "failure-unstructured-output"): {
        "eos_data": ["unexpected command output"],
        "inputs": {"vlans": {102: {"pruning_active": True}}},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["IGMP snooping output is missing or is not structured data"],
        },
    },
    (VerifyIGMPSnoopingVlanState, "failure-missing-vlan-data"): {
        "eos_data": [{"vlans": []}],
        "inputs": {"vlans": {102: {"pruning_active": True}}},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["IGMP snooping output does not contain VLAN state data"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "success-exclude-port-channel-membership"): {
        "eos_data": ["Vlan Group Source Type Ports\n\n102 232.1.1.1 192.0.2.10 EX Po12\n"],
        "inputs": {
            "memberships": [
                {
                    "vlan": 102,
                    "group": "232.1.1.1",
                    "interface": "Port-Channel12",
                    "filter_mode": "EXCLUDE",
                    "sources": ["192.0.2.10"],
                }
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingGroupMemberships, "success-membership-without-mode-or-sources"): {
        "eos_data": ["Vlan Group Source Type Ports\n\n102 225.0.1.4 * - Po12\n"],
        "inputs": {"memberships": [{"vlan": 102, "group": "225.0.1.4", "interface": "Port-Channel12"}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-short-membership-row"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 232.1.1.1\n"],
        "inputs": {"memberships": [{"vlan": 102, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse IGMP snooping groups output at line 2"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-invalid-membership-group"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 999.0.0.1 192.0.2.10 IN Et1\n"],
        "inputs": {"memberships": [{"vlan": 102, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse IGMP snooping groups output at line 2"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-invalid-membership-source"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 232.1.1.1 999.0.0.1 IN Et1\n"],
        "inputs": {"memberships": [{"vlan": 102, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse IGMP snooping groups output at line 2"],
        },
    },
    (VerifyIGMPSnoopingGroupMemberships, "failure-invalid-membership-mode"): {
        "eos_data": ["Vlan Group Source Type Ports\n102 232.1.1.1 192.0.2.10 UNKNOWN Et1\n"],
        "inputs": {"memberships": [{"vlan": 102, "group": "232.1.1.1", "interface": "Ethernet1"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse IGMP filter mode at line 2: UNKNOWN"],
        },
    },
}


@pytest.mark.parametrize(
    ("input_model", "inputs", "message"),
    [
        (
            VerifyIGMPSnoopingVlanState.Input,
            {"vlans": {102: {}}},
            "Each VLAN must specify at least one expected state",
        ),
        (
            VerifyIGMPSnoopingGroupMemberships.Input,
            {"memberships": [{"vlan": 102, "group": "192.0.2.1", "interface": "Ethernet1"}]},
            "Group address must be an IPv4 multicast address",
        ),
    ],
)
def test_invalid_multicast_inputs(input_model: type[BaseModel], inputs: dict[str, Any], message: str) -> None:
    """Reject empty VLAN expectations and non-multicast group addresses."""
    with pytest.raises(ValidationError, match=message):
        input_model.model_validate(inputs)
