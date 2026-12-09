# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Tests for anta.tests.routing.generic.py."""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING

import pytest
from pydantic import ValidationError

from anta.input_models.routing.generic import RoutingTableSizeRouteSource, RoutingTableSizeVRF
from anta.result_manager.models import AntaTestStatus
from anta.tests.routing.generic import (
    VerifyIPv4RouteNextHops,
    VerifyIPv4RoutePresencePerPrefix,
    VerifyIPv4RoutePresencePerVRF,
    VerifyIPv4RouteType,
    VerifyRouteMapSanity,
    VerifyRoutingProtocolModel,
    VerifyRoutingStatus,
    VerifyRoutingTableEntry,
    VerifyRoutingTableSize,
)
from tests.units.anta_tests import test  # noqa: F401 - Pytest collects this imported test function.

if TYPE_CHECKING:
    from tests.units.anta_tests import AntaUnitTestData

DATA: AntaUnitTestData = {
    (VerifyRoutingProtocolModel, "success"): {
        "eos_data": [{"vrfs": {"default": {}}, "protoModelStatus": {"configuredProtoModel": "multi-agent", "operatingProtoModel": "multi-agent"}}],
        "inputs": {"model": "multi-agent"},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyRoutingProtocolModel, "failure-wrong-configured-model"): {
        "eos_data": [{"vrfs": {"default": {}}, "protoModelStatus": {"configuredProtoModel": "ribd", "operatingProtoModel": "ribd"}}],
        "inputs": {"model": "multi-agent"},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Routing model is misconfigured - Expected: multi-agent Actual: ribd"]},
    },
    (VerifyRoutingProtocolModel, "failure-mismatch-operating-model"): {
        "eos_data": [{"vrfs": {"default": {}}, "protoModelStatus": {"configuredProtoModel": "multi-agent", "operatingProtoModel": "ribd"}}],
        "inputs": {"model": "multi-agent"},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Routing model is misconfigured - Expected: multi-agent Actual: ribd"]},
    },
    # Scenario 1 — basic: no vrfs provided, defaults to default VRF with total_routes
    (VerifyRoutingTableSize, "success"): {
        "eos_data": [{"vrfs": {"default": {"maskLen": {"8": 2}, "totalRoutes": 123}}}],
        "inputs": {"minimum": 42, "maximum": 666},
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {"description": "VRF: default Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
            ],
        },
    },
    (VerifyRoutingTableSize, "failure-above-maximum"): {
        "eos_data": [{"vrfs": {"default": {"maskLen": {"8": 2}, "totalRoutes": 1000}}}],
        "inputs": {"minimum": 42, "maximum": 666},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["VRF: default Route Source: Total Routes - Routes above maximum - Expected: <= 666 Actual: 1000"],
            "atomic_results": [
                {
                    "description": "VRF: default Route Source: Total Routes",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes above maximum - Expected: <= 666 Actual: 1000"],
                },
            ],
        },
    },
    (VerifyRoutingTableSize, "failure-below-minimum"): {
        "eos_data": [{"vrfs": {"default": {"maskLen": {"8": 2}, "totalRoutes": 2}}}],
        "inputs": {"minimum": 42, "maximum": 666},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["VRF: default Route Source: Total Routes - Routes below minimum - Expected: >= 42 Actual: 2"],
            "atomic_results": [
                {
                    "description": "VRF: default Route Source: Total Routes",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes below minimum - Expected: >= 42 Actual: 2"],
                },
            ],
        },
    },
    (VerifyRoutingTableEntry, "success"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {
                            "10.1.0.1/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.4", "interface": "Ethernet1"}],
                            }
                        },
                    }
                }
            },
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {
                            "10.1.0.2/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.6", "interface": "Ethernet2"}],
                            }
                        },
                    }
                }
            },
        ],
        "inputs": {"vrf": "default", "routes": ["10.1.0.1", "10.1.0.2"]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyRoutingTableEntry, "success-collect-all"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {
                            "10.1.0.1/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.4", "interface": "Ethernet1"}],
                            },
                            "10.1.0.2/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.6", "interface": "Ethernet2"}],
                            },
                        },
                    }
                }
            }
        ],
        "inputs": {"vrf": "default", "routes": ["10.1.0.1", "10.1.0.2"], "collect": "all"},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyRoutingTableEntry, "failure-missing-route"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {},
                    }
                }
            },
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {
                            "10.1.0.2/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.6", "interface": "Ethernet2"}],
                            }
                        },
                    }
                }
            },
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {},
                    }
                }
            },
        ],
        "inputs": {"vrf": "default", "routes": ["10.1.0.1", "10.1.0.2", "10.1.0.3"]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["The following route(s) are missing from the routing table of VRF default: 10.1.0.1, 10.1.0.3"]},
    },
    (VerifyRoutingTableEntry, "failure-wrong-route"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {
                            "10.1.0.1/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.4", "interface": "Ethernet1"}],
                            }
                        },
                    }
                }
            },
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {
                            "10.1.0.55/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.6", "interface": "Ethernet2"}],
                            }
                        },
                    }
                }
            },
        ],
        "inputs": {"vrf": "default", "routes": ["10.1.0.1", "10.1.0.2"]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["The following route(s) are missing from the routing table of VRF default: 10.1.0.2"]},
    },
    (VerifyRoutingTableEntry, "failure-wrong-route-collect-all"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routingDisabled": False,
                        "allRoutesProgrammedHardware": True,
                        "allRoutesProgrammedKernel": True,
                        "defaultRouteState": "notSet",
                        "routes": {
                            "10.1.0.1/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.4", "interface": "Ethernet1"}],
                            },
                            "10.1.0.55/32": {
                                "hardwareProgrammed": True,
                                "routeType": "eBGP",
                                "routeLeaked": False,
                                "kernelProgrammed": True,
                                "routeAction": "forward",
                                "directlyConnected": False,
                                "preference": 20,
                                "metric": 0,
                                "vias": [{"nexthopAddr": "10.1.255.6", "interface": "Ethernet2"}],
                            },
                        },
                    }
                }
            }
        ],
        "inputs": {"vrf": "default", "routes": ["10.1.0.1", "10.1.0.2"], "collect": "all"},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["The following route(s) are missing from the routing table of VRF default: 10.1.0.2"]},
    },
    (VerifyIPv4RouteType, "success-valid-route-type"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {"routes": {"10.10.0.1/32": {"routeType": "eBGP"}, "10.100.0.12/31": {"routeType": "connected"}}},
                    "MGMT": {"routes": {"10.100.1.5/32": {"routeType": "iBGP"}}},
                }
            }
        ],
        "inputs": {
            "routes_entries": [
                {"vrf": "default", "prefix": "10.10.0.1/32", "route_type": "eBGP"},
                {"vrf": "default", "prefix": "10.100.0.12/31", "route_type": "connected"},
                {"vrf": "MGMT", "prefix": "10.100.1.5/32", "route_type": "iBGP"},
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIPv4RouteType, "success-bgpAggregate"): {
        "eos_data": [{"vrfs": {"default": {"routes": {"10.10.0.1/32": {"routeType": "bgpAggregate"}}}}}],
        "inputs": {
            "routes_entries": [
                {"vrf": "default", "prefix": "10.10.0.1/32", "route_type": "BGP Aggregate"},
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIPv4RouteType, "failure-route-not-found"): {
        "eos_data": [{"vrfs": {"default": {"routes": {}}}}],
        "inputs": {"routes_entries": [{"vrf": "default", "prefix": "10.10.0.1/32", "route_type": "eBGP"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Prefix: 10.10.0.1/32 VRF: default - Route not found"]},
    },
    (VerifyIPv4RouteType, "failure-invalid-route-type"): {
        "eos_data": [{"vrfs": {"default": {"routes": {"10.10.0.1/32": {"routeType": "eBGP"}}}}}],
        "inputs": {"routes_entries": [{"vrf": "default", "prefix": "10.10.0.1/32", "route_type": "iBGP"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Prefix: 10.10.0.1/32 VRF: default - Incorrect route type - Expected: iBGP Actual: eBGP"]},
    },
    (VerifyIPv4RouteType, "failure-vrf-not-configured"): {
        "eos_data": [{"vrfs": {}}],
        "inputs": {"routes_entries": [{"vrf": "default", "prefix": "10.10.0.1/32", "route_type": "eBGP"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Prefix: 10.10.0.1/32 VRF: default - VRF not configured"]},
    },
    (VerifyIPv4RouteNextHops, "success"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.10.0.1/32": {
                                "vias": [{"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"}, {"nexthopAddr": "10.100.0.10", "interface": "Ethernet2"}]
                            }
                        }
                    },
                    "MGMT": {
                        "routes": {
                            "10.100.0.128/31": {
                                "vias": [
                                    {"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"},
                                    {"nexthopAddr": "10.100.0.10", "interface": "Ethernet2"},
                                    {"nexthopAddr": "10.100.0.101", "interface": "Ethernet4"},
                                ]
                            }
                        }
                    },
                }
            }
        ],
        "inputs": {
            "route_entries": [
                {"prefix": "10.10.0.1/32", "vrf": "default", "nexthops": ["10.100.0.10", "10.100.0.8"]},
                {"prefix": "10.100.0.128/31", "vrf": "MGMT", "nexthops": ["10.100.0.8", "10.100.0.10"]},
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIPv4RouteNextHops, "success-strict-true"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.10.0.1/32": {
                                "vias": [{"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"}, {"nexthopAddr": "10.100.0.10", "interface": "Ethernet2"}]
                            }
                        }
                    },
                    "MGMT": {
                        "routes": {
                            "10.100.0.128/31": {
                                "vias": [{"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"}, {"nexthopAddr": "10.100.0.10", "interface": "Ethernet2"}]
                            }
                        }
                    },
                }
            }
        ],
        "inputs": {
            "route_entries": [
                {"prefix": "10.10.0.1/32", "vrf": "default", "strict": True, "nexthops": ["10.100.0.8", "10.100.0.10"]},
                {"prefix": "10.100.0.128/31", "vrf": "MGMT", "strict": True, "nexthops": ["10.100.0.8", "10.100.0.10"]},
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyIPv4RouteNextHops, "failure-not-configured"): {
        "eos_data": [{"vrfs": {"default": {"routes": {}}, "MGMT": {"routes": {}}}}],
        "inputs": {
            "route_entries": [
                {"prefix": "10.10.0.1/32", "vrf": "default", "strict": True, "nexthops": ["10.100.0.8", "10.100.0.10"]},
                {"prefix": "10.100.0.128/31", "vrf": "MGMT", "strict": True, "nexthops": ["10.100.0.8", "10.100.0.10"]},
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Prefix: 10.10.0.1/32 VRF: default - prefix not found", "Prefix: 10.100.0.128/31 VRF: MGMT - prefix not found"],
        },
    },
    (VerifyIPv4RouteNextHops, "failure-strict-failed"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.10.0.1/32": {
                                "vias": [{"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"}, {"nexthopAddr": "10.100.0.10", "interface": "Ethernet2"}]
                            }
                        }
                    },
                    "MGMT": {
                        "routes": {
                            "10.100.0.128/31": {
                                "vias": [{"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"}, {"nexthopAddr": "10.100.0.11", "interface": "Ethernet2"}]
                            }
                        }
                    },
                }
            }
        ],
        "inputs": {
            "route_entries": [
                {"prefix": "10.10.0.1/32", "vrf": "default", "strict": True, "nexthops": ["10.100.0.8", "10.100.0.10", "10.100.0.11"]},
                {"prefix": "10.100.0.128/31", "vrf": "MGMT", "strict": True, "nexthops": ["10.100.0.8", "10.100.0.10"]},
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                (
                    "Prefix: 10.10.0.1/32 VRF: default - List of next-hops not matching - "
                    "Expected: 10.100.0.10, 10.100.0.11, 10.100.0.8 Actual: 10.100.0.10, 10.100.0.8"
                ),
                "Prefix: 10.100.0.128/31 VRF: MGMT - List of next-hops not matching - Expected: 10.100.0.10, 10.100.0.8 Actual: 10.100.0.11, 10.100.0.8",
            ],
        },
    },
    (VerifyIPv4RouteNextHops, "failure"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.10.0.1/32": {
                                "vias": [{"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"}, {"nexthopAddr": "10.100.0.10", "interface": "Ethernet2"}]
                            }
                        }
                    },
                    "MGMT": {
                        "routes": {
                            "10.100.0.128/31": {
                                "vias": [{"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"}, {"nexthopAddr": "10.100.0.10", "interface": "Ethernet2"}]
                            }
                        }
                    },
                }
            }
        ],
        "inputs": {
            "route_entries": [
                {"prefix": "10.10.0.1/32", "vrf": "default", "nexthops": ["10.100.0.8", "10.100.0.10", "10.100.0.11"]},
                {"prefix": "10.100.0.128/31", "vrf": "MGMT", "nexthops": ["10.100.0.8", "10.100.0.10", "10.100.0.11"]},
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Prefix: 10.10.0.1/32 VRF: default Nexthop: 10.100.0.11 - Route not found",
                "Prefix: 10.100.0.128/31 VRF: MGMT Nexthop: 10.100.0.11 - Route not found",
            ],
        },
    },
    (VerifyRoutingStatus, "success-routing-enablement"): {
        "eos_data": [
            {
                "v4RoutingEnabled": True,
                "v6RoutingEnabled": True,
                "vrrpIntfs": 0,
                "v6IntfForwarding": True,
                "multicastRouting": {"ipMulticastEnabled": False, "ip6MulticastEnabled": False},
                "v6EcmpInfo": {"v6EcmpRouteSupport": True},
            }
        ],
        "inputs": {"ipv4_unicast": True, "ipv6_unicast": True, "ipv6_interfaces": True},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyRoutingStatus, "success-routing-disable-all"): {
        "eos_data": [
            {
                "v4RoutingEnabled": False,
                "v6RoutingEnabled": False,
                "vrrpIntfs": 0,
                "multicastRouting": {"ipMulticastEnabled": False, "ip6MulticastEnabled": False},
                "v6EcmpInfo": {"v6EcmpRouteSupport": False},
            }
        ],
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyRoutingStatus, "failure-ip6multicast-not-found"): {
        "eos_data": [
            {
                "v4RoutingEnabled": False,
                "v6RoutingEnabled": False,
                "vrrpIntfs": 0,
                "v4uRpfState": "disabled",
                "v6uRpfState": "disabled",
                "multicastRouting": {"ipMulticastEnabled": True},
                "v6EcmpInfo": {"v6EcmpRouteSupport": True},
            }
        ],
        "inputs": {"ipv4_multicast": True, "ipv6_multicast": True},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "IPv6 multicast routing enabled status mismatch - Expected: True Actual: False",
            ],
        },
    },
    (VerifyRoutingStatus, "failure-ipv4multicast-not-found"): {
        "eos_data": [
            {
                "v4RoutingEnabled": True,
                "v6RoutingEnabled": True,
                "vrrpIntfs": 0,
                "v4uRpfState": "disabled",
                "v6uRpfState": "disabled",
                "multicastRouting": {"ip6MulticastEnabled": True},
                "v6EcmpInfo": {"v6EcmpRouteSupport": True},
            }
        ],
        "inputs": {"ipv4_unicast": True, "ipv6_unicast": True, "ipv4_multicast": True, "ipv6_multicast": True},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["IPv4 multicast routing enabled status mismatch - Expected: True Actual: False"],
        },
    },
    (VerifyRoutingStatus, "failure-ipmulticastrouting-enablement"): {
        "eos_data": [
            {
                "v4RoutingEnabled": False,
                "v6RoutingEnabled": False,
                "vrrpIntfs": 0,
                "multicastRouting": {"ipMulticastEnabled": False, "ip6MulticastEnabled": False},
                "v6EcmpInfo": {"v6EcmpRouteSupport": True},
            }
        ],
        "inputs": {"ipv4_multicast": True, "ipv6_multicast": True},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "IPv4 multicast routing enabled status mismatch - Expected: True Actual: False",
                "IPv6 multicast routing enabled status mismatch - Expected: True Actual: False",
            ],
        },
    },
    (VerifyRoutingStatus, "failure-ip-routing-enablement"): {
        "eos_data": [
            {
                "v4RoutingEnabled": False,
                "v6RoutingEnabled": False,
                "vrrpIntfs": 0,
                "multicastRouting": {"ipMulticastEnabled": True, "ip6MulticastEnabled": True},
                "v6EcmpInfo": {"v6EcmpRouteSupport": True},
            }
        ],
        "inputs": {"ipv4_unicast": True, "ipv6_unicast": True},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "IPv4 unicast routing enabled status mismatch - Expected: True Actual: False",
                "IPv6 unicast routing enabled status mismatch - Expected: True Actual: False",
                "IPv4 multicast routing enabled status mismatch - Expected: False Actual: True",
                "IPv6 multicast routing enabled status mismatch - Expected: False Actual: True",
            ],
        },
    },
    (VerifyRoutingStatus, "failure-ipv6-interface-routing-enablement"): {
        "eos_data": [
            {
                "v4RoutingEnabled": True,
                "v6RoutingEnabled": True,
                "vrrpIntfs": 0,
                "multicastRouting": {"ipMulticastEnabled": False, "ip6MulticastEnabled": False},
                "v6EcmpInfo": {"v6EcmpRouteSupport": True},
            }
        ],
        "inputs": {"ipv4_unicast": True, "ipv6_unicast": True, "ipv6_interfaces": True},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["IPv6 interfaces routing enabled status mismatch - Expected: True Actual: False"]},
    },
    (VerifyIPv4RoutePresencePerPrefix, "success"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.100.0.128/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"},
                                ],
                            }
                        }
                    }
                }
            },
            {
                "vrfs": {
                    "data": {
                        "routes": {
                            "10.100.0.130/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {
                                        "nexthopAddr": "",
                                        "vtepAddr": "10.100.2.3",
                                        "vni": 20,
                                    }
                                ],
                            }
                        }
                    }
                }
            },
        ],
        "inputs": {"route_entries": [{"prefix": "10.100.0.128/31"}, {"prefix": "10.100.0.130/31", "vrf": "data"}]},
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {
                    "description": "Prefix: 10.100.0.128/31 VRF: default",
                    "result": AntaTestStatus.SUCCESS,
                },
                {
                    "description": "Prefix: 10.100.0.130/31 VRF: data",
                    "result": AntaTestStatus.SUCCESS,
                },
            ],
        },
    },
    (VerifyIPv4RoutePresencePerPrefix, "success-with-custom-description"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.100.0.128/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"},
                                ],
                            }
                        }
                    }
                }
            },
        ],
        "inputs": {"route_entries": [{"prefix": "10.100.0.128/31", "description": "route to leaf"}]},
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {
                    "description": "Prefix: 10.100.0.128/31 (route to leaf) VRF: default",
                    "result": AntaTestStatus.SUCCESS,
                },
            ],
        },
    },
    (VerifyIPv4RoutePresencePerPrefix, "failure"): {
        "eos_data": [{"vrfs": {"default": {"routes": {}}}}, {"vrfs": {"data": {"routes": {}}}}],
        "inputs": {"route_entries": [{"prefix": "10.100.0.128/31"}, {"prefix": "10.100.0.130/31", "vrf": "data"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Prefix: 10.100.0.128/31 VRF: default - Route not found", "Prefix: 10.100.0.130/31 VRF: data - Route not found"],
            "atomic_results": [
                {"description": "Prefix: 10.100.0.128/31 VRF: default", "result": AntaTestStatus.FAILURE, "messages": ["Route not found"]},
                {"description": "Prefix: 10.100.0.130/31 VRF: data", "result": AntaTestStatus.FAILURE, "messages": ["Route not found"]},
            ],
        },
    },
    (VerifyIPv4RoutePresencePerVRF, "success"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.100.0.128/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"},
                                ],
                            },
                            "10.100.10.100/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {"nexthopAddr": "10.100.0.89", "interface": "Ethernet1"},
                                ],
                            },
                        }
                    }
                }
            },
            {
                "vrfs": {
                    "data": {
                        "routes": {
                            "10.100.0.130/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {
                                        "nexthopAddr": "",
                                        "vtepAddr": "10.100.2.3",
                                        "vni": 20,
                                    }
                                ],
                            },
                            "10.100.10.100/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {
                                        "nexthopAddr": "",
                                        "vtepAddr": "10.100.12.3",
                                        "vni": 10,
                                    }
                                ],
                            },
                        }
                    }
                }
            },
        ],
        "inputs": {"route_entries": [{"prefix": "10.100.0.128/31"}, {"prefix": "10.100.0.130/31", "vrf": "data"}]},
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {
                    "description": "Prefix: 10.100.0.128/31 VRF: default",
                    "result": AntaTestStatus.SUCCESS,
                },
                {
                    "description": "Prefix: 10.100.0.130/31 VRF: data",
                    "result": AntaTestStatus.SUCCESS,
                },
            ],
        },
    },
    (VerifyIPv4RoutePresencePerVRF, "success-with-custom-description"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {
                        "routes": {
                            "10.100.0.128/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {"nexthopAddr": "10.100.0.8", "interface": "Ethernet1"},
                                ],
                            },
                            "10.100.10.100/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {"nexthopAddr": "10.100.0.89", "interface": "Ethernet1"},
                                ],
                            },
                        }
                    }
                }
            },
        ],
        "inputs": {"route_entries": [{"prefix": "10.100.0.128/31", "description": "route to leaf"}]},
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {
                    "description": "Prefix: 10.100.0.128/31 (route to leaf) VRF: default",
                    "result": AntaTestStatus.SUCCESS,
                },
            ],
        },
    },
    (VerifyIPv4RoutePresencePerVRF, "failure"): {
        "eos_data": [
            {"vrfs": {"default": {"routes": {}}}},
            {
                "vrfs": {
                    "data": {
                        "routes": {
                            "10.100.10.130/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {
                                        "nexthopAddr": "",
                                        "vtepAddr": "10.100.2.3",
                                        "vni": 20,
                                    }
                                ],
                            },
                            "10.100.100.130/31": {
                                "routeType": "eBGP",
                                "vias": [
                                    {
                                        "nexthopAddr": "",
                                        "vtepAddr": "10.100.2.3",
                                        "vni": 20,
                                    }
                                ],
                            },
                        }
                    }
                }
            },
        ],
        "inputs": {"route_entries": [{"prefix": "10.100.0.128/31"}, {"prefix": "10.100.0.130/31", "vrf": "data"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Prefix: 10.100.0.128/31 VRF: default - Route not found", "Prefix: 10.100.0.130/31 VRF: data - Route not found"],
            "atomic_results": [
                {"description": "Prefix: 10.100.0.128/31 VRF: default", "result": AntaTestStatus.FAILURE, "messages": ["Route not found"]},
                {"description": "Prefix: 10.100.0.130/31 VRF: data", "result": AntaTestStatus.FAILURE, "messages": ["Route not found"]},
            ],
        },
    },
    # Scenario 2 — vrfs with default route_sources: implicit `total_routes` check inheriting global bounds
    (VerifyRoutingTableSize, "success-vrfs-inherit"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {"totalRoutes": 5},
                    "PROD": {"totalRoutes": 50},
                    "DEV": {"totalRoutes": 80},
                }
            }
        ],
        "inputs": {
            "minimum": 10,
            "maximum": 100,
            "vrfs": [
                {"vrf": "PROD"},
                {"vrf": "DEV"},
            ],
        },
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {"description": "VRF: PROD Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
                {"description": "VRF: DEV Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
            ],
        },
    },
    (VerifyRoutingTableSize, "failure-vrfs-inherit-out-of-range"): {
        "eos_data": [
            {
                "vrfs": {
                    "PROD": {"totalRoutes": 5},
                    "DEV": {"totalRoutes": 200},
                }
            }
        ],
        "inputs": {
            "minimum": 10,
            "maximum": 100,
            "vrfs": [
                {"vrf": "PROD"},
                {"vrf": "DEV"},
            ],
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "VRF: PROD Route Source: Total Routes - Routes below minimum - Expected: >= 10 Actual: 5",
                "VRF: DEV Route Source: Total Routes - Routes above maximum - Expected: <= 100 Actual: 200",
            ],
            "atomic_results": [
                {
                    "description": "VRF: PROD Route Source: Total Routes",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes below minimum - Expected: >= 10 Actual: 5"],
                },
                {
                    "description": "VRF: DEV Route Source: Total Routes",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes above maximum - Expected: <= 100 Actual: 200"],
                },
            ],
        },
    },
    # Scenario 3 — per-VRF override on minimum, maximum inherits global
    (VerifyRoutingTableSize, "success-per-vrf-override-min-only"): {
        "eos_data": [
            {
                "vrfs": {
                    "PROD": {"totalRoutes": 200},
                    "TRANSIT": {"totalRoutes": 1500},
                }
            }
        ],
        "inputs": {
            "minimum": 1,
            "maximum": 5000,
            "vrfs": [
                {"vrf": "PROD"},
                {"vrf": "TRANSIT", "route_sources": [{"source": "total_routes", "minimum": 1000}]},
            ],
        },
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {"description": "VRF: PROD Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
                {"description": "VRF: TRANSIT Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
            ],
        },
    },
    (VerifyRoutingTableSize, "failure-per-vrf-override-below-overridden-min"): {
        "eos_data": [
            {
                "vrfs": {
                    "PROD": {"totalRoutes": 200},
                    "TRANSIT": {"totalRoutes": 500},
                }
            }
        ],
        "inputs": {
            "minimum": 1,
            "maximum": 5000,
            "vrfs": [
                {"vrf": "PROD"},
                {"vrf": "TRANSIT", "route_sources": [{"source": "total_routes", "minimum": 1000}]},
            ],
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["VRF: TRANSIT Route Source: Total Routes - Routes below minimum - Expected: >= 1000 Actual: 500"],
            "atomic_results": [
                {"description": "VRF: PROD Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
                {
                    "description": "VRF: TRANSIT Route Source: Total Routes",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes below minimum - Expected: >= 1000 Actual: 500"],
                },
            ],
        },
    },
    # Scenario 4 — per-protocol source checks within a single VRF
    (VerifyRoutingTableSize, "success-per-protocol-source-checks"): {
        "eos_data": [
            {
                "vrfs": {
                    "BORDER": {
                        "connected": 3,
                        "static": 50,
                        "bgpCounts": {"bgpTotal": 100},
                        "totalRoutes": 153,
                    },
                }
            }
        ],
        "inputs": {
            "minimum": 1,
            "maximum": 100,
            "vrfs": [
                {
                    "vrf": "BORDER",
                    "route_sources": [
                        {"source": "bgp", "minimum": 50, "maximum": 500},
                        {"source": "static"},
                        {"source": "connected", "maximum": 5},
                    ],
                },
            ],
        },
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {"description": "VRF: BORDER Route Source: BGP", "result": AntaTestStatus.SUCCESS},
                {"description": "VRF: BORDER Route Source: Static", "result": AntaTestStatus.SUCCESS},
                {"description": "VRF: BORDER Route Source: Connected", "result": AntaTestStatus.SUCCESS},
            ],
        },
    },
    (VerifyRoutingTableSize, "failure-per-protocol-multiple-failures"): {
        "eos_data": [
            {
                "vrfs": {
                    "BORDER": {
                        "connected": 10,
                        "static": 200,
                        "bgpCounts": {"bgpTotal": 30},
                        "totalRoutes": 240,
                    },
                }
            }
        ],
        "inputs": {
            "minimum": 1,
            "maximum": 100,
            "vrfs": [
                {
                    "vrf": "BORDER",
                    "route_sources": [
                        {"source": "bgp", "minimum": 50, "maximum": 500},
                        {"source": "static"},
                        {"source": "connected", "maximum": 5},
                    ],
                },
            ],
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "VRF: BORDER Route Source: BGP - Routes below minimum - Expected: >= 50 Actual: 30",
                "VRF: BORDER Route Source: Static - Routes above maximum - Expected: <= 100 Actual: 200",
                "VRF: BORDER Route Source: Connected - Routes above maximum - Expected: <= 5 Actual: 10",
            ],
            "atomic_results": [
                {
                    "description": "VRF: BORDER Route Source: BGP",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes below minimum - Expected: >= 50 Actual: 30"],
                },
                {
                    "description": "VRF: BORDER Route Source: Static",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes above maximum - Expected: <= 100 Actual: 200"],
                },
                {
                    "description": "VRF: BORDER Route Source: Connected",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Routes above maximum - Expected: <= 5 Actual: 10"],
                },
            ],
        },
    },
    # Scenario 5 — comprehensive audit
    (VerifyRoutingTableSize, "success-comprehensive-audit"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {"totalRoutes": 50},
                    "MGMT": {"static": 5, "totalRoutes": 5},
                    "EVPN_TENANT_A": {"bgpCounts": {"bgpTotal": 500}, "totalRoutes": 500},
                }
            }
        ],
        "inputs": {
            "minimum": 1,
            "maximum": 100,
            "vrfs": [
                {"vrf": "default"},
                {"vrf": "MGMT", "route_sources": [{"source": "static", "maximum": 10}]},
                {"vrf": "EVPN_TENANT_A", "route_sources": [{"source": "bgp", "minimum": 200, "maximum": 1000}]},
            ],
        },
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {"description": "VRF: default Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
                {"description": "VRF: MGMT Route Source: Static", "result": AntaTestStatus.SUCCESS},
                {"description": "VRF: EVPN_TENANT_A Route Source: BGP", "result": AntaTestStatus.SUCCESS},
            ],
        },
    },
    (VerifyRoutingTableSize, "failure-vrf-not-configured"): {
        "eos_data": [
            {
                "vrfs": {
                    "default": {"totalRoutes": 50},
                }
            }
        ],
        "inputs": {
            "minimum": 1,
            "maximum": 100,
            "vrfs": [
                {"vrf": "default"},
                {"vrf": "MISSING", "route_sources": [{"source": "bgp"}]},
            ],
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["VRF: MISSING Route Source: BGP - VRF not configured"],
            "atomic_results": [
                {"description": "VRF: default Route Source: Total Routes", "result": AntaTestStatus.SUCCESS},
                {
                    "description": "VRF: MISSING Route Source: BGP",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["VRF not configured"],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "success-no-route-maps"): {
        "eos_data": [{"routeMaps": {}}],
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [],
        },
    },
    (VerifyRouteMapSanity, "failure-match-and-set-same-sequence"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {
                                    "prefixList": "PL-IPV4-EXPORT",
                                    "community": "CL-BGP-EXPORT",
                                    "debugInfo": {"community": {"undefined": "CL-BGP-EXPORT"}},
                                },
                                "setRules": {
                                    "communityAddOrReplace": {"operationType": "default", "communityLists": ["CL-BGP-EXPORT-SET"]},
                                    "debugInfo": {"communityAddOrReplace": {"undefined": "CL-BGP-EXPORT-SET"}},
                                },
                                "description": [],
                            }
                        }
                    },
                    "RM-BGP-IMPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {"community": "CL-BGP-IMPORT", "debugInfo": {"community": {"undefined": "CL-BGP-IMPORT"}}},
                                "setRules": {"debugInfo": {}},
                                "description": [],
                            }
                        }
                    },
                }
            }
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Match Community CL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community CL-BGP-EXPORT-SET is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Prefix-list PL-IPV4-EXPORT is undefined",
                "Route-Map: RM-BGP-IMPORT - Sequence: 10 - Match Community CL-BGP-IMPORT is undefined",
            ],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": [
                        "Sequence: 10 - Match Community CL-BGP-EXPORT is undefined",
                        "Sequence: 10 - Set Community CL-BGP-EXPORT-SET is undefined",
                        "Sequence: 10 - Prefix-list PL-IPV4-EXPORT is undefined",
                    ],
                },
                {
                    "description": "Route-Map: RM-BGP-IMPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": [
                        "Sequence: 10 - Match Community CL-BGP-IMPORT is undefined",
                    ],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-continue-next"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "20": {
                                "filterType": "permit",
                                "matchRules": {"debugInfo": {}},
                                "setRules": {"debugInfo": {}},
                                "continueClause": True,
                                "description": [],
                            }
                        }
                    }
                }
            }
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Route-Map: RM-BGP-EXPORT - Sequence: 20 - continue target next sequence is undefined",
            ],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": [
                        "Sequence: 20 - continue target next sequence is undefined",
                    ],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-filtered-diagnostic-example"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {
                                    "accessList": "ACL-BGP-EXPORT",
                                    "asPathList": "AS-PATH-BGP-EXPORT",
                                    "aggregation": {"aggregateRole": "contributor", "aggregateAttributes": "RM-BGP-AGGREGATE-ATTRIBUTES"},
                                    "community": "CL-BGP-EXPORT",
                                    "extCommunity": "ECL-BGP-EXPORT",
                                    "largeCommunity": "LCL-BGP-EXPORT",
                                    "routeTagSet": "TAG-SET-BGP-EXPORT",
                                    "ipv6PrefixList": "PL-IPV6-EXPORT",
                                    "routerIdPrefixList": "PL-ROUTER-ID",
                                    "ipv6AddrDynamicPrefixList": "DPL-IPV6-EXPORT",
                                    "debugInfo": {
                                        "community": {"undefined": "CL-BGP-EXPORT"},
                                        "largeCommunity": {"undefined": "LCL-BGP-EXPORT"},
                                        "extCommunity": {"undefined": "ECL-BGP-EXPORT"},
                                    },
                                },
                                "subRouteMap": {
                                    "name": "RM-BGP-EXPORT-CHILD",
                                    "invert": False,
                                    "debugInfo": {"name": {"undefined": "RM-BGP-EXPORT-CHILD"}},
                                },
                                "setRules": {
                                    "communityAddOrReplace": {"operationType": "default", "communityLists": ["CL-BGP-EXPORT", "CL-BGP-EXPORT-REGEXP"]},
                                    "extCommunity": {"operationType": "default", "communityLists": ["ECL-BGP-EXPORT"]},
                                    "debugInfo": {
                                        "communityAddOrReplace": {"undefined": "CL-BGP-EXPORT", "ignored": "CL-BGP-EXPORT-REGEXP"},
                                        "extCommunity": {"undefined": "ECL-BGP-EXPORT"},
                                    },
                                },
                                "continueClause": True,
                                "continueSeqno": 9999,
                                "description": [],
                            },
                            "20": {
                                "filterType": "permit",
                                "matchRules": {"prefixList": "PL-IPV4-EXPORT", "ipAddrDynamicPrefixList": "DPL-IPV4-EXPORT", "debugInfo": {}},
                                "setRules": {"debugInfo": {}},
                                "continueClause": True,
                                "description": [],
                            },
                        }
                    },
                    "RM-BGP-IMPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {"community": "CL-BGP-IMPORT", "debugInfo": {"community": {"undefined": "CL-BGP-IMPORT"}}},
                                "setRules": {"debugInfo": {}},
                                "description": [],
                            },
                        },
                    },
                }
            }
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Match Community CL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Match Large community LCL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Match Extended community ECL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community CL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community CL-BGP-EXPORT-REGEXP is ignored",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Extended community ECL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Sub-route-map RM-BGP-EXPORT-CHILD is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - AccessList ACL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - AS-path list AS-PATH-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - IPv6 prefix-list PL-IPV6-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - IPv6 dynamic prefix-list DPL-IPV6-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Router-ID prefix-list PL-ROUTER-ID is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Tag set TAG-SET-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Aggregate-attributes route-map RM-BGP-AGGREGATE-ATTRIBUTES is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - continue target 9999 is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 20 - Prefix-list PL-IPV4-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 20 - Dynamic prefix-list DPL-IPV4-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 20 - continue target next sequence is undefined",
                "Route-Map: RM-BGP-IMPORT - Sequence: 10 - Match Community CL-BGP-IMPORT is undefined",
            ],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": [
                        "Sequence: 10 - Match Community CL-BGP-EXPORT is undefined",
                        "Sequence: 10 - Match Large community LCL-BGP-EXPORT is undefined",
                        "Sequence: 10 - Match Extended community ECL-BGP-EXPORT is undefined",
                        "Sequence: 10 - Set Community CL-BGP-EXPORT is undefined",
                        "Sequence: 10 - Set Community CL-BGP-EXPORT-REGEXP is ignored",
                        "Sequence: 10 - Set Extended community ECL-BGP-EXPORT is undefined",
                        "Sequence: 10 - Sub-route-map RM-BGP-EXPORT-CHILD is undefined",
                        "Sequence: 10 - AccessList ACL-BGP-EXPORT is undefined",
                        "Sequence: 10 - AS-path list AS-PATH-BGP-EXPORT is undefined",
                        "Sequence: 10 - IPv6 prefix-list PL-IPV6-EXPORT is undefined",
                        "Sequence: 10 - IPv6 dynamic prefix-list DPL-IPV6-EXPORT is undefined",
                        "Sequence: 10 - Router-ID prefix-list PL-ROUTER-ID is undefined",
                        "Sequence: 10 - Tag set TAG-SET-BGP-EXPORT is undefined",
                        "Sequence: 10 - Aggregate-attributes route-map RM-BGP-AGGREGATE-ATTRIBUTES is undefined",
                        "Sequence: 10 - continue target 9999 is undefined",
                        "Sequence: 20 - Prefix-list PL-IPV4-EXPORT is undefined",
                        "Sequence: 20 - Dynamic prefix-list DPL-IPV4-EXPORT is undefined",
                        "Sequence: 20 - continue target next sequence is undefined",
                    ],
                },
                {
                    "description": "Route-Map: RM-BGP-IMPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Sequence: 10 - Match Community CL-BGP-IMPORT is undefined"],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-ipv6-dynamic-prefix-list"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {"ipv6AddrDynamicPrefixList": "DPL-IPV6-EXPORT", "debugInfo": {}},
                                "setRules": {"debugInfo": {}},
                                "description": [],
                            },
                        },
                    },
                },
            },
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Route-Map: RM-BGP-EXPORT - Sequence: 10 - IPv6 dynamic prefix-list DPL-IPV6-EXPORT is undefined"],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Sequence: 10 - IPv6 dynamic prefix-list DPL-IPV6-EXPORT is undefined"],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-ignored-set-community"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {"debugInfo": {}},
                                "setRules": {
                                    "communityAddOrReplace": {"operationType": "default", "communityLists": ["CL-BGP-EXPORT-REGEXP"]},
                                    "debugInfo": {"communityAddOrReplace": {"ignored": "CL-BGP-EXPORT-REGEXP"}},
                                },
                                "description": [],
                            },
                        },
                    },
                },
            },
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community CL-BGP-EXPORT-REGEXP is ignored"],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Sequence: 10 - Set Community CL-BGP-EXPORT-REGEXP is ignored"],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-undefined-and-ignored-set-community"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {"debugInfo": {}},
                                "setRules": {
                                    "communityAddOrReplace": {
                                        "operationType": "default",
                                        "communityLists": ["CL-BGP-EXPORT", "CL-BGP-EXPORT-REGEXP"],
                                    },
                                    "debugInfo": {
                                        "communityAddOrReplace": {"undefined": "CL-BGP-EXPORT", "ignored": "CL-BGP-EXPORT-REGEXP"},
                                    },
                                },
                                "description": [],
                            },
                        },
                    },
                },
            },
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community CL-BGP-EXPORT is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community CL-BGP-EXPORT-REGEXP is ignored",
            ],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": [
                        "Sequence: 10 - Set Community CL-BGP-EXPORT is undefined",
                        "Sequence: 10 - Set Community CL-BGP-EXPORT-REGEXP is ignored",
                    ],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-set-community-delete-and-filter"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {"debugInfo": {}},
                                "setRules": {
                                    "debugInfo": {
                                        "communityDelete": {"undefined": "CL-BGP-DELETE"},
                                        "communityFilter": {"undefined": "CL-BGP-FILTER"},
                                        "extCommunityFilter": {"undefined": "ECL-BGP-FILTER"},
                                        "largeCommunityFilter": {"undefined": "LCL-BGP-FILTER"},
                                    },
                                },
                                "description": [],
                            },
                        },
                    },
                },
            },
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community-list (delete) CL-BGP-DELETE is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Community-list (filter) CL-BGP-FILTER is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Extended community-list (filter) ECL-BGP-FILTER is undefined",
                "Route-Map: RM-BGP-EXPORT - Sequence: 10 - Set Large community-list (filter) LCL-BGP-FILTER is undefined",
            ],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": [
                        "Sequence: 10 - Set Community-list (delete) CL-BGP-DELETE is undefined",
                        "Sequence: 10 - Set Community-list (filter) CL-BGP-FILTER is undefined",
                        "Sequence: 10 - Set Extended community-list (filter) ECL-BGP-FILTER is undefined",
                        "Sequence: 10 - Set Large community-list (filter) LCL-BGP-FILTER is undefined",
                    ],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-unrecognized-sanity-issue"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "10": {
                                "filterType": "permit",
                                "matchRules": {"debugInfo": {}},
                                "setRules": {"debugInfo": {}},
                                # Simulate a new EOS check to verify failure with the fallback message.
                                "newSanityCheck": True,
                                "description": [],
                            },
                        },
                    },
                },
            },
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Route-Map: RM-BGP-EXPORT - Sequence: 10 - Configuration sanity issue detected"],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Sequence: 10 - Configuration sanity issue detected"],
                },
            ],
        },
    },
    (VerifyRouteMapSanity, "failure-captured-sub-route-map"): {
        "eos_data": [
            {
                "routeMaps": {
                    "RM-BGP-EXPORT": {
                        "entries": {
                            "20": {
                                "filterType": "permit",
                                "matchRules": {"debugInfo": {}},
                                "subRouteMap": {
                                    "name": "RM-BGP-EXPORT-CHILD",
                                    "invert": False,
                                    "debugInfo": {"name": {"undefined": "RM-BGP-EXPORT-CHILD"}},
                                },
                                "setRules": {"debugInfo": {}},
                                "description": [],
                            }
                        }
                    }
                }
            }
        ],
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Route-Map: RM-BGP-EXPORT - Sequence: 20 - Sub-route-map RM-BGP-EXPORT-CHILD is undefined",
            ],
            "atomic_results": [
                {
                    "description": "Route-Map: RM-BGP-EXPORT",
                    "result": AntaTestStatus.FAILURE,
                    "messages": [
                        "Sequence: 20 - Sub-route-map RM-BGP-EXPORT-CHILD is undefined",
                    ],
                }
            ],
        },
    },
}


class TestVerifyRoutingTableSizeInputs:
    """Test anta.tests.routing.generic.VerifyRoutingTableSize.Input."""

    # pylint does not narrow Optional Pydantic fields after `assert is not None`.
    # See: https://github.com/pylint-dev/pylint/issues/9968
    # pylint: disable=unsubscriptable-object

    @pytest.mark.parametrize(
        ("minimum", "maximum"),
        [
            pytest.param(0, 0, id="zero"),
            pytest.param(1, 2, id="1<2"),
            pytest.param(0, sys.maxsize, id="max"),
        ],
    )
    def test_valid(self, minimum: int, maximum: int) -> None:
        """Test VerifyRoutingTableSize valid inputs."""
        VerifyRoutingTableSize.Input(minimum=minimum, maximum=maximum)

    @pytest.mark.parametrize(
        ("minimum", "maximum"),
        [
            pytest.param(-2, -1, id="negative"),
            pytest.param(2, 1, id="2<1"),
            pytest.param(sys.maxsize, 0, id="max"),
        ],
    )
    def test_invalid(self, minimum: int, maximum: int) -> None:
        """Test VerifyRoutingTableSize invalid inputs."""
        with pytest.raises(ValidationError):
            VerifyRoutingTableSize.Input(minimum=minimum, maximum=maximum)

    def test_valid_default_vrfs(self) -> None:
        """Default `vrfs` with global bounds is valid and defaults to default VRF with total_routes source."""
        inp = VerifyRoutingTableSize.Input(minimum=1, maximum=100)
        assert inp.vrfs is not None
        assert len(inp.vrfs) == 1
        assert inp.vrfs[0].vrf == "default"
        assert len(inp.vrfs[0].route_sources) == 1
        assert inp.vrfs[0].route_sources[0].source == "total_routes"
        assert inp.vrfs[0].route_sources[0].minimum == 1
        assert inp.vrfs[0].route_sources[0].maximum == 100

    def test_valid_vrfs_inherits(self) -> None:
        """Per-source checks inherit global bounds and default to total_routes when route_sources not provided."""
        inp = VerifyRoutingTableSize.Input(minimum=1, maximum=100, vrfs=[{"vrf": "PROD"}])  # pyright: ignore[reportArgumentType]
        assert inp.vrfs is not None
        assert inp.vrfs[0].route_sources[0].source == "total_routes"
        assert inp.vrfs[0].route_sources[0].minimum == 1
        assert inp.vrfs[0].route_sources[0].maximum == 100

    def test_valid_vrfs_override_minimum(self) -> None:
        """Per-source minimum override, maximum inherited from global."""
        inp = VerifyRoutingTableSize.Input(minimum=1, maximum=100, vrfs=[{"vrf": "PROD", "route_sources": [{"source": "bgp", "minimum": 50}]}])  # pyright: ignore[reportArgumentType]
        assert inp.vrfs is not None
        assert inp.vrfs[0].route_sources[0].minimum == 50
        assert inp.vrfs[0].route_sources[0].maximum == 100

    def test_valid_vrfs_override_maximum(self) -> None:
        """Per-source maximum override, minimum inherited from global."""
        inp = VerifyRoutingTableSize.Input(minimum=1, maximum=100, vrfs=[{"vrf": "PROD", "route_sources": [{"source": "bgp", "maximum": 500}]}])  # pyright: ignore[reportArgumentType]
        assert inp.vrfs is not None
        assert inp.vrfs[0].route_sources[0].minimum == 1
        assert inp.vrfs[0].route_sources[0].maximum == 500

    def test_invalid_route_source_min_gt_max(self) -> None:
        """Per-source bounds must satisfy min <= max."""
        with pytest.raises(ValidationError):
            RoutingTableSizeRouteSource(source="bgp", minimum=100, maximum=10)

    def test_invalid_unknown_source(self) -> None:
        """Per-source must be one of the supported literals."""
        with pytest.raises(ValidationError):
            RoutingTableSizeRouteSource(source="unknown", minimum=1, maximum=10)  # pyright: ignore[reportArgumentType]

    def test_invalid_duplicate_route_sources(self) -> None:
        """Duplicate route sources within the same VRF are rejected."""
        with pytest.raises(ValidationError):
            RoutingTableSizeVRF(
                vrf="PROD",
                route_sources=[
                    RoutingTableSizeRouteSource(source="bgp", minimum=1, maximum=10),
                    RoutingTableSizeRouteSource(source="bgp", minimum=1, maximum=10),
                ],
            )
