# Copyright (c) 2023-2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Tests for anta.tests.evpn.py."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import pytest
from pydantic import BaseModel, ValidationError

from anta.result_manager.models import AntaTestStatus
from anta.tests.evpn import (
    VerifyEVPNMulticastDecapRoute,
    VerifyEVPNMulticastMapping,
    VerifyEVPNSanity,
    VerifyEVPNType5Routes,
)
from tests.units.anta_tests import test  # noqa: F401 - Pytest collects this imported test function.

if TYPE_CHECKING:
    from tests.units.anta_tests import AntaUnitTestData

DECAP_JOIN_SINGLE = """Interface        Group             Source
---------------- ----------------- ----------------
Ethernet1        239.0.0.100       192.0.2.10
"""

PIM_ROUTE_SINGLE = """PIM Sparse Mode Multicast Routing Table
239.0.0.100
  192.0.2.10, 00:01:00, flags: SP
    Incoming interface: Ethernet1
    Outgoing interface list:
      Vlan100*
    Upstream joined state: upJoined
"""

DATA: AntaUnitTestData = {
    (VerifyEVPNType5Routes, "success-all"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [{"nextHop": "10.100.2.3", "routeType": {"active": True, "valid": True}}],
                    }
                },
            },
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [{"nextHop": "10.100.2.3", "routeType": {"active": True, "valid": True}}],
                    }
                },
            },
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": True, "valid": True},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            }
                        ],
                    }
                },
            },
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": True, "valid": True},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            }
                        ],
                    }
                },
            },
        ],
        "inputs": {
            "prefixes": [
                {"address": "10.100.0.128/31", "vni": 10},
                {"address": "10.100.0.128/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "local"}]},
                {"address": "10.100.4.0/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3"}]}]},
                {
                    "address": "10.100.4.1/31",
                    "vni": 10,
                    "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3", "route_targets": ["10:10"]}]}],
                },
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNType5Routes, "success-ipv6"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.1.0.21",
                "asn": 65120,
                "evpnRoutes": {
                    "RD: 10.1.0.21:500 ip-prefix fd00:dc:5::1/128": {
                        "totalPaths": 1,
                        "routeKeyDetail": {"ipGenPrefix": "fd00:dc:5::1/128", "domain": "local", "rd": "10.1.0.21:500", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "",
                                "asPathEntry": {"asPathType": "Local", "asPath": "i"},
                                "reasonNotBestpath": "noReason",
                                "routeType": {"active": True, "valid": True},
                            }
                        ],
                    },
                    "RD: 10.1.0.21:500 ip-prefix fd00:dc:5::1/128 remote": {
                        "totalPaths": 1,
                        "routeKeyDetail": {"ipGenPrefix": "fd00:dc:5::1/128", "domain": "remote", "rd": "10.1.0.21:500", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "",
                                "asPathEntry": {"asPathType": "Local", "asPath": "i"},
                                "reasonNotBestpath": "noReason",
                                "routeType": {"active": True, "valid": True},
                            }
                        ],
                    },
                },
            }
        ],
        "inputs": {"prefixes": [{"address": "fd00:dc:5::1/128", "vni": 500}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNType5Routes, "success-across-all-rds"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [{"nextHop": "10.100.2.3", "routeType": {"active": True, "valid": True}}],
                    },
                    "RD: 10.100.1.4:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "local", "rd": "10.100.1.4:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [{"nextHop": "10.100.2.3", "routeType": {"active": False, "valid": False}}],
                    },
                },
            }
        ],
        "inputs": {"prefixes": [{"address": "10.100.0.128/31", "vni": 10}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNType5Routes, "success-specific-rd"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {"nextHop": "10.100.2.3", "routeType": {"active": False, "valid": False}},
                            {"nextHop": "10.100.2.4", "routeType": {"active": True, "valid": True}},
                        ],
                    }
                },
            }
        ],
        "inputs": {"prefixes": [{"address": "10.100.0.128/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "local"}]}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNType5Routes, "success-specific-nexthop"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": True, "valid": True},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            },
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": False, "valid": False},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            },
                        ],
                    }
                },
            }
        ],
        "inputs": {
            "prefixes": [{"address": "10.100.4.0/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3"}]}]}]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNType5Routes, "success-RTs"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": True, "valid": True},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            }
                        ],
                    }
                },
            }
        ],
        "inputs": {
            "prefixes": [
                {
                    "address": "10.100.4.1/31",
                    "vni": 10,
                    "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3", "route_targets": ["10:10"]}]}],
                }
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNType5Routes, "failure-all"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [{"nextHop": "10.100.2.3", "routeType": {"active": False, "valid": True}}],
                    }
                },
            },
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [{"nextHop": "10.100.2.3", "routeType": {"active": False, "valid": True}}],
                    }
                },
            },
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": True, "valid": False},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            }
                        ],
                    }
                },
            },
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": False, "valid": True},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            }
                        ],
                    }
                },
            },
        ],
        "inputs": {
            "prefixes": [
                {"address": "10.100.0.128/31", "vni": 10},
                {"address": "10.100.0.128/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "local"}]},
                {"address": "10.100.4.0/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3"}]}]},
                {
                    "address": "10.100.4.1/31",
                    "vni": 10,
                    "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3", "route_targets": ["10:10"]}]}],
                },
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Prefix: 10.100.0.128/31 VNI: 10 - No active and valid path found across all RDs",
                "Prefix: 10.100.0.128/31 VNI: 10 RD: 10.100.1.3:10 - No active and valid path found",
                "Prefix: 10.100.4.0/31 VNI: 10 RD: 10.100.1.3:10 Nexthop: 10.100.2.3 - No active and valid path found",
                "Prefix: 10.100.4.1/31 VNI: 10 RD: 10.100.1.3:10 Nexthop: 10.100.2.3 RTs: 10:10 - No active and valid path found",
            ],
        },
    },
    (VerifyEVPNType5Routes, "failure-not-configured"): {
        "eos_data": [
            {"vrf": "default", "routerId": "10.100.1.5", "asn": 65102, "evpnRoutes": {}},
            {"vrf": "default", "routerId": "10.100.1.5", "asn": 65102, "evpnRoutes": {}},
        ],
        "inputs": {
            "prefixes": [
                {"address": "10.100.0.128/31", "vni": 10},
                {
                    "address": "10.100.4.1/31",
                    "vni": 10,
                    "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3", "route_targets": ["10:10"]}]}],
                },
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Prefix: 10.100.0.128/31 VNI: 10 - No EVPN Type-5 routes found", "Prefix: 10.100.4.1/31 VNI: 10 - No EVPN Type-5 routes found"],
        },
    },
    (VerifyEVPNType5Routes, "failure-route-not-found-with-specified-rd-domain"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.0.128/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.0.128/31", "domain": "remote", "rd": "10.100.1.4:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {"nextHop": "10.100.2.3", "routeType": {"active": False, "valid": False}},
                            {"nextHop": "10.100.2.4", "routeType": {"active": True, "valid": True}},
                        ],
                    }
                },
            }
        ],
        "inputs": {"prefixes": [{"address": "10.100.0.128/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "remote"}]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Prefix: 10.100.0.128/31 VNI: 10 RD: 10.100.1.3:10 Domain: remote - Route not found"]},
    },
    (VerifyEVPNType5Routes, "failiure-specific-nexthop-path-not-found"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.4",
                                "routeType": {"active": True, "valid": True},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:10:10", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            }
                        ],
                    }
                },
            }
        ],
        "inputs": {
            "prefixes": [{"address": "10.100.4.0/31", "vni": 10, "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3"}]}]}]
        },
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Prefix: 10.100.4.0/31 VNI: 10 RD: 10.100.1.3:10 Nexthop: 10.100.2.3 - Path not found"]},
    },
    (VerifyEVPNType5Routes, "failiure-specific-nexthop-RTs-path-not-found"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.100.1.5",
                "asn": 65102,
                "evpnRoutes": {
                    "RD: 10.100.1.3:10 ip-prefix 10.100.4.0/31": {
                        "routeKeyDetail": {"ipGenPrefix": "10.100.4.0/31", "domain": "local", "rd": "10.100.1.3:10", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "10.100.2.3",
                                "routeType": {"active": True, "valid": True},
                                "routeDetail": {"extCommunities": ["Route-Target-AS:20:20", "TunnelEncap:tunnelTypeVxlan", "EvpnRouterMac:02:1c:73:71:73:45"]},
                            }
                        ],
                    }
                },
            }
        ],
        "inputs": {
            "prefixes": [
                {
                    "address": "10.100.4.1/31",
                    "vni": 10,
                    "routes": [{"rd": "10.100.1.3:10", "domain": "local", "paths": [{"nexthop": "10.100.2.3", "route_targets": ["10:10"]}]}],
                }
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Prefix: 10.100.4.1/31 VNI: 10 RD: 10.100.1.3:10 Nexthop: 10.100.2.3 RTs: 10:10 - Path not found"],
        },
    },
    (VerifyEVPNType5Routes, "failure-ipv6"): {
        "eos_data": [
            {
                "vrf": "default",
                "routerId": "10.1.0.21",
                "asn": 65120,
                "evpnRoutes": {
                    "RD: 10.1.0.21:500 ip-prefix fd00:dc:5::1/128": {
                        "totalPaths": 1,
                        "routeKeyDetail": {"ipGenPrefix": "fd00:dc:5::1/128", "domain": "local", "rd": "10.1.0.21:500", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "",
                                "asPathEntry": {"asPathType": "Local", "asPath": "i"},
                                "reasonNotBestpath": "noReason",
                                "routeType": {"active": True, "valid": False},
                            }
                        ],
                    },
                    "RD: 10.1.0.21:500 ip-prefix fd00:dc:5::1/128 remote": {
                        "totalPaths": 1,
                        "routeKeyDetail": {"ipGenPrefix": "fd00:dc:5::1/128", "domain": "remote", "rd": "10.1.0.21:500", "nlriType": "ip-prefix"},
                        "evpnRoutePaths": [
                            {
                                "nextHop": "",
                                "asPathEntry": {"asPathType": "Local", "asPath": "i"},
                                "reasonNotBestpath": "noReason",
                                "routeType": {"active": False, "valid": True},
                            }
                        ],
                    },
                },
            }
        ],
        "inputs": {"prefixes": [{"address": "fd00:dc:5::1/128", "vni": 500}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Prefix: fd00:dc:5::1/128 VNI: 500 - No active and valid path found across all RDs"]},
    },
    (VerifyEVPNSanity, "success-all-categories"): {
        "eos_data": [
            {
                "categories": {
                    "General": {"items": [{"name": "Send community", "status": "ok"}]},
                    "L2": {"items": [{"name": "MAC-VRF route distinguisher", "status": "ok"}]},
                    "VXLAN": {"items": [{"name": "VRF to VNI map for IP-VRF", "status": "ok"}]},
                }
            }
        ],
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "atomic_results": [
                {"description": "Category: General Item: Send community", "result": AntaTestStatus.SUCCESS},
                {"description": "Category: L2 Item: MAC-VRF route distinguisher", "result": AntaTestStatus.SUCCESS},
                {"description": "Category: VXLAN Item: VRF to VNI map for IP-VRF", "result": AntaTestStatus.SUCCESS},
            ],
        },
    },
    (VerifyEVPNSanity, "failure-mixed-statuses"): {
        "eos_data": [
            {
                "categories": {
                    "General": {
                        "items": [
                            {
                                "name": "Send community",
                                "status": "fail",
                                "reasonNotOk": "Extended community not sent to 10.0.0.2",
                            },
                            {"name": "Multi-agent mode", "status": "ok"},
                            {
                                "name": "Neighbor established",
                                "status": "warn",
                                "reasonNotOk": "Following EVPN sessions are not established: 10.0.0.2",
                            },
                        ],
                        "description": "General EVPN verification",
                    },
                    "L2": {
                        "items": [
                            {
                                "name": "MAC-VRF route distinguisher",
                                "status": "warn",
                                "reasonNotOk": "The MAC-VRF VLAN 100 is not configured with a route-distinguisher",
                            },
                            {"name": "MAC-VRF redistribute", "status": "fail"},
                        ]
                    },
                    "VXLAN": {"items": [{"name": "VRF to VNI map for IP-VRF", "status": "ok"}]},
                }
            }
        ],
        "inputs": {"warning_as_failure": True},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Category: General Item: Send community - Invalid status - Expected: ok Actual: fail - Extended community not sent to 10.0.0.2",
                "Category: General Item: Neighbor established - Invalid status - Expected: ok Actual: warn - Following EVPN sessions are not established: 10.0.0.2",
                (
                    "Category: L2 Item: MAC-VRF route distinguisher - Invalid status - Expected: ok Actual: warn - "
                    "The MAC-VRF VLAN 100 is not configured with a route-distinguisher"
                ),
                "Category: L2 Item: MAC-VRF redistribute - Invalid status - Expected: ok Actual: fail",
            ],
            "atomic_results": [
                {
                    "description": "Category: General Item: Send community",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Invalid status - Expected: ok Actual: fail - Extended community not sent to 10.0.0.2"],
                },
                {"description": "Category: General Item: Multi-agent mode", "result": AntaTestStatus.SUCCESS},
                {
                    "description": "Category: General Item: Neighbor established",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Invalid status - Expected: ok Actual: warn - Following EVPN sessions are not established: 10.0.0.2"],
                },
                {
                    "description": "Category: L2 Item: MAC-VRF route distinguisher",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Invalid status - Expected: ok Actual: warn - The MAC-VRF VLAN 100 is not configured with a route-distinguisher"],
                },
                {
                    "description": "Category: L2 Item: MAC-VRF redistribute",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Invalid status - Expected: ok Actual: fail"],
                },
                {"description": "Category: VXLAN Item: VRF to VNI map for IP-VRF", "result": AntaTestStatus.SUCCESS},
            ],
        },
    },
    (VerifyEVPNSanity, "skipped-empty-categories"): {
        "eos_data": [{"categories": {}}],
        "expected": {"result": AntaTestStatus.SKIPPED, "messages": ["No EVPN sanity checks detected"]},
    },
    (VerifyEVPNSanity, "success-warnings-allowed"): {
        "eos_data": [
            {
                "categories": {
                    "General": {
                        "items": [
                            {"name": "Multi-agent mode", "status": "ok"},
                            {
                                "name": "Neighbor established",
                                "status": "warn",
                                "reasonNotOk": "Following EVPN sessions are not established: 10.0.0.2",
                            },
                        ]
                    }
                }
            }
        ],
        "expected": {
            "result": AntaTestStatus.SUCCESS,
            "messages": ["Category: General Item: Neighbor established - Status: warn - Following EVPN sessions are not established: 10.0.0.2"],
            "atomic_results": [
                {"description": "Category: General Item: Multi-agent mode", "result": AntaTestStatus.SUCCESS},
                {
                    "description": "Category: General Item: Neighbor established",
                    "result": AntaTestStatus.SUCCESS,
                    "messages": ["Status: warn - Following EVPN sessions are not established: 10.0.0.2"],
                },
            ],
        },
    },
    (VerifyEVPNSanity, "failure-warnings-allowed"): {
        "eos_data": [
            {
                "categories": {
                    "General": {
                        "items": [
                            {"name": "Send community", "status": "fail", "reasonNotOk": "Extended community not sent to 10.0.0.2"},
                            {"name": "Neighbor established", "status": "warn"},
                        ]
                    }
                }
            }
        ],
        "inputs": {"warning_as_failure": False},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": [
                "Category: General Item: Send community - Invalid status - Expected: ok, warn Actual: fail - Extended community not sent to 10.0.0.2",
                "Category: General Item: Neighbor established - Status: warn",
            ],
            "atomic_results": [
                {
                    "description": "Category: General Item: Send community",
                    "result": AntaTestStatus.FAILURE,
                    "messages": ["Invalid status - Expected: ok, warn Actual: fail - Extended community not sent to 10.0.0.2"],
                },
                {"description": "Category: General Item: Neighbor established", "result": AntaTestStatus.SUCCESS, "messages": ["Status: warn"]},
            ],
        },
    },
    (VerifyEVPNMulticastMapping, "success-mapping-and-advertisement"): {
        "eos_data": [
            ("VLAN Source Interface Group Source Mode\n100 10.0.0.2 Ethernet1 239.0.0.100 192.0.2.10 PIM-SSM\n"),
            ("Route Distinguisher: 10.0.0.1:10100\n  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Group: 239.0.0.100\n"),
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNMulticastMapping, "success-eos-tunnel-id-encoding"): {
        "eos_data": [
            (
                "VLAN Group Source Encap Group Encap Source Tunnel Type Domain\n"
                "---- ----- ------ ------------ ------------ ----------- ------\n"
                "102  *     *      235.0.0.102  10.255.1.8   PIM-SSM     local\n"
            ),
            (
                "BGP routing table entry for spmsi (S, G): (*, *) originating IP: 10.255.1.6\n"
                "  PMSI Tunnel: PIM-SSM Tree, VNI: 10102, Leaf Information Required: false, "
                "Tunnel ID: 10.255.2.1, 235.0.0.102\n"
            ),
        ],
        "inputs": {"mappings": [{"vlan": 102, "vni": 10102, "underlay_group": "235.0.0.102"}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNMulticastMapping, "failure-missing-encap-mapping"): {
        "eos_data": [
            ("VLAN Source Interface Group Source Mode\n100 10.0.0.2 Ethernet1 239.0.0.101 192.0.2.10 PIM-SSM\n"),
            ("Route Distinguisher: 10.0.0.1:10100\n  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Group: 239.0.0.100\n"),
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["VLAN 100 has no EVPN multicast encapsulation mapping to 239.0.0.100"],
        },
    },
    (VerifyEVPNMulticastMapping, "failure-missing-s-pmsi-advertisement"): {
        "eos_data": [
            ("VLAN Source Interface Group Source Mode\n100 10.0.0.2 Ethernet1 239.0.0.100 192.0.2.10 PIM-SSM\n"),
            ("Route Distinguisher: 10.0.0.1:10101\n  PMSI Tunnel: PIM-SSM Tree, VNI: 10101, Group: 239.0.0.100\n"),
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["No EVPN S-PMSI advertisement for VNI 10100 and 239.0.0.100"],
        },
    },
    (VerifyEVPNMulticastMapping, "failure-unrecognized-output"): {
        "eos_data": ["Unknown encapsulation output\n", "Unknown S-PMSI output\n"],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["EVPN multicast encapsulation output format is not recognized"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "success-multiple-sources"): {
        "eos_data": [
            (
                "Interface        Group             Source\n"
                "---------------- ----------------- ----------------\n"
                "Ethernet1        239.0.0.100       192.0.2.10\n"
                "Ethernet2        239.0.0.100       192.0.2.11\n"
            ),
            (
                "PIM Sparse Mode Multicast Routing Table\n"
                "239.0.0.100\n"
                "  192.0.2.10, 00:01:00, flags: SP\n"
                "    Incoming interface: Ethernet1\n"
                "    Outgoing interface list:\n"
                "      Vlan100*\n"
                "    Upstream joined state: upJoined\n"
                "  192.0.2.11, 00:01:00, flags: SP\n"
                "    Incoming interface: Ethernet2\n"
                "    Outgoing interface list:\n"
                "      Vlan100\n"
                "    Upstream joined state: upJoined\n"
            ),
        ],
        "inputs": {
            "trees": [
                {"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]},
                {"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.11", "incoming_interfaces": ["Ethernet2"]},
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-missing-decap-join"): {
        "eos_data": ["Interface Group Source\n", PIM_ROUTE_SINGLE],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["No EVPN decapsulation join for (192.0.2.10,239.0.0.100)"]},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-wrong-decap-interface"): {
        "eos_data": ["Interface Group Source\nEthernet2 239.0.0.100 192.0.2.10\n", PIM_ROUTE_SINGLE],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["EVPN decapsulation join for (192.0.2.10,239.0.0.100) is not on an expected incoming interface"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-missing-pim-route"): {
        "eos_data": [DECAP_JOIN_SINGLE, PIM_ROUTE_SINGLE.replace("192.0.2.10", "192.0.2.11")],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["No PIM multicast route for (192.0.2.10,239.0.0.100)"]},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-wrong-pim-incoming-interface"): {
        "eos_data": [DECAP_JOIN_SINGLE, PIM_ROUTE_SINGLE.replace("Incoming interface: Ethernet1", "Incoming interface: Ethernet2")],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["PIM multicast route for (192.0.2.10,239.0.0.100) has no expected incoming interface"]},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-missing-pim-incoming-interface"): {
        "eos_data": [DECAP_JOIN_SINGLE, PIM_ROUTE_SINGLE.replace("    Incoming interface: Ethernet1\n", "")],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["PIM multicast route for (192.0.2.10,239.0.0.100) has no incoming interface"]},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-missing-vlan-outgoing-interface"): {
        "eos_data": [DECAP_JOIN_SINGLE, PIM_ROUTE_SINGLE.replace("Vlan100*", "Vlan101*")],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["PIM multicast route for (192.0.2.10,239.0.0.100) has no outgoing interface Vlan100"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-wrong-upstream-joined-state"): {
        "eos_data": [DECAP_JOIN_SINGLE, PIM_ROUTE_SINGLE.replace("upJoined", "upNotJoined")],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["PIM multicast route for (192.0.2.10,239.0.0.100) has upstream joined state upNotJoined (expected upJoined)"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-missing-upstream-joined-state"): {
        "eos_data": [DECAP_JOIN_SINGLE, PIM_ROUTE_SINGLE.replace("    Upstream joined state: upJoined\n", "")],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["PIM multicast route for (192.0.2.10,239.0.0.100) has no upstream joined state"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-unrecognized-text-format"): {
        "eos_data": ["EVPN output format changed\n", "PIM output format changed\n"],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["EVPN decapsulation output format is not recognized"]},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-empty-output"): {
        "eos_data": ["", PIM_ROUTE_SINGLE],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["EVPN decapsulation output is missing or empty"]},
    },
    (VerifyEVPNMulticastMapping, "success-multiple-mappings-with-blank-lines"): {
        "eos_data": [
            (
                "VLAN Group Source Encap Group Encap Source Tunnel Type Domain\n"
                "\n"
                "100 10.0.0.2 Ethernet1 239.0.0.100 192.0.2.10 PIM-SSM local\n"
                "101 10.0.0.3 Ethernet2 239.0.0.101 192.0.2.11 PIM-SSM local\n"
            ),
            (
                "Route Distinguisher: 10.0.0.1:10100\n"
                "  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Group: 239.0.0.100\n"
                "Route Distinguisher: 10.0.0.1:10101\n"
                "  PMSI Tunnel: PIM-SSM Tree, VNI: 10101, Group: 239.0.0.101\n"
            ),
        ],
        "inputs": {
            "mappings": [
                {"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"},
                {"vlan": 101, "vni": 10101, "underlay_group": "239.0.0.101"},
            ]
        },
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNMulticastMapping, "failure-empty-encapsulation-output"): {
        "eos_data": ["", "  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Group: 239.0.0.100\n"],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["EVPN multicast encapsulation output is missing or empty"]},
    },
    (VerifyEVPNMulticastMapping, "failure-empty-spmsi-output"): {
        "eos_data": ["VLAN Group Source Encap Group\n100 10.0.0.2 Et1 239.0.0.100\n", ""],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["EVPN S-PMSI output is missing or empty"]},
    },
    (VerifyEVPNMulticastMapping, "failure-short-encapsulation-row"): {
        "eos_data": [
            "VLAN Group Source Encap Group\n100 10.0.0.2\n",
            "  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Group: 239.0.0.100\n",
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse EVPN multicast encapsulation output at line 2"],
        },
    },
    (VerifyEVPNMulticastMapping, "failure-invalid-encapsulation-group"): {
        "eos_data": [
            "VLAN Group Source Encap Group\n100 10.0.0.2 Et1 invalid\n",
            "  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Group: 239.0.0.100\n",
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse EVPN multicast encapsulation output at line 2"],
        },
    },
    (VerifyEVPNMulticastMapping, "failure-no-spmsi-tunnel-details"): {
        "eos_data": [
            "VLAN Group Source Encap Group\n100 10.0.0.2 Et1 239.0.0.100\n",
            "No S-PMSI routes are advertised\n",
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["EVPN S-PMSI output contains no recognizable PMSI Tunnel details"],
        },
    },
    (VerifyEVPNMulticastMapping, "failure-spmsi-tunnel-without-vni"): {
        "eos_data": [
            "VLAN Group Source Encap Group\n100 10.0.0.2 Et1 239.0.0.100\n",
            "  PMSI Tunnel: PIM-SSM Tree, Group: 239.0.0.100\n",
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Unable to parse EVPN S-PMSI output at line 1"]},
    },
    (VerifyEVPNMulticastMapping, "failure-spmsi-tunnel-without-group"): {
        "eos_data": [
            "VLAN Group Source Encap Group\n100 10.0.0.2 Et1 239.0.0.100\n",
            "  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Leaf Information Required: false\n",
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Unable to parse EVPN S-PMSI output at line 1"]},
    },
    (VerifyEVPNMulticastMapping, "failure-spmsi-tunnel-id-without-address"): {
        "eos_data": [
            "VLAN Group Source Encap Group\n100 10.0.0.2 Et1 239.0.0.100\n",
            "  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Leaf Information Required: false, Tunnel ID: invalid\n",
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Unable to parse EVPN S-PMSI output at line 1"]},
    },
    (VerifyEVPNMulticastMapping, "failure-invalid-spmsi-group"): {
        "eos_data": [
            "VLAN Group Source Encap Group\n100 10.0.0.2 Et1 239.0.0.100\n",
            "  PMSI Tunnel: PIM-SSM Tree, VNI: 10100, Group: 999.0.0.1\n",
        ],
        "inputs": {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "239.0.0.100"}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["Unable to parse EVPN S-PMSI output at line 1"]},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-empty-pim-output"): {
        "eos_data": [DECAP_JOIN_SINGLE, ""],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.FAILURE, "messages": ["PIM multicast route output is missing or empty"]},
    },
    (VerifyEVPNMulticastDecapRoute, "success-ignores-summary-row-and-normalizes-interface-case"): {
        "eos_data": [
            "Interface Group Source\n\nSummary line ignored\nethernet1 239.0.0.100 192.0.2.10\n",
            (
                "PIM Sparse Mode Multicast Routing Table\n"
                "239.0.0.100\n"
                "  192.0.2.10, 00:01:00, flags: SP\n"
                "    Incoming interface: ethernet1\n"
                "    Outgoing interface list:\n"
                "      <none>\n"
                "      vlan100*\n"
                "    Upstream joined state: upjoined\n"
            ),
        ],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {"result": AntaTestStatus.SUCCESS},
    },
    (VerifyEVPNMulticastDecapRoute, "failure-malformed-decap-address"): {
        "eos_data": ["Interface Group Source\nEthernet1 not-an-ip 192.0.2.10\n", PIM_ROUTE_SINGLE],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse EVPN decapsulation output at line 2"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-short-decap-row"): {
        "eos_data": ["Interface Group Source\nEthernet1 239.0.0.100\n", PIM_ROUTE_SINGLE],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse EVPN decapsulation output at line 2"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-pim-source-before-group"): {
        "eos_data": [DECAP_JOIN_SINGLE, "  192.0.2.10, 00:01:00, flags: SP\n"],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["PIM multicast route source appears before its group at line 1"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-invalid-pim-group"): {
        "eos_data": [DECAP_JOIN_SINGLE, "999.0.0.100\n"],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse PIM multicast route output at line 1"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-invalid-pim-source"): {
        "eos_data": [DECAP_JOIN_SINGLE, "239.0.0.100\n  999.0.0.10, 00:01:00, flags: SP\n"],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["Unable to parse PIM multicast route output at line 2"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-unrecognized-pim-output"): {
        "eos_data": [DECAP_JOIN_SINGLE, "PIM Sparse Mode Multicast Routing Table\n"],
        "inputs": {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["PIM multicast route output format is not recognized"],
        },
    },
    (VerifyEVPNMulticastDecapRoute, "failure-pim-interface-not-correlated-to-decap-join"): {
        "eos_data": [
            "Interface Group Source\nEthernet1 239.0.0.100 192.0.2.10\n",
            PIM_ROUTE_SINGLE.replace("Incoming interface: Ethernet1", "Incoming interface: Ethernet2"),
        ],
        "inputs": {
            "trees": [
                {
                    "vlan": 100,
                    "group": "239.0.0.100",
                    "source": "192.0.2.10",
                    "incoming_interfaces": ["Ethernet1", "Ethernet2"],
                }
            ]
        },
        "expected": {
            "result": AntaTestStatus.FAILURE,
            "messages": ["EVPN decapsulation join for (192.0.2.10,239.0.0.100) does not match the PIM route incoming interface"],
        },
    },
}


@pytest.mark.parametrize(
    ("input_model", "inputs", "message"),
    [
        (
            VerifyEVPNMulticastMapping.Input,
            {"mappings": [{"vlan": 100, "vni": 10100, "underlay_group": "192.0.2.1"}]},
            "Underlay group must be an IPv4 multicast address",
        ),
        (
            VerifyEVPNMulticastDecapRoute.Input,
            {"trees": [{"vlan": 100, "group": "192.0.2.1", "source": "192.0.2.10", "incoming_interfaces": ["Ethernet1"]}]},
            "Group must be an IPv4 multicast address",
        ),
        (
            VerifyEVPNMulticastDecapRoute.Input,
            {"trees": [{"vlan": 100, "group": "239.0.0.100", "source": "192.0.2.10", "incoming_interfaces": [" "]}]},
            "Incoming interface names cannot be empty",
        ),
    ],
)
def test_invalid_evpn_multicast_inputs(input_model: type[BaseModel], inputs: dict[str, Any], message: str) -> None:
    """Reject non-multicast groups and empty incoming interfaces."""
    with pytest.raises(ValidationError, match=message):
        input_model.model_validate(inputs)
