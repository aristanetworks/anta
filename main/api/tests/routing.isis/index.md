### Tests

### VerifyISISGracefulRestart

Verifies the IS-IS graceful restart feature.

This test performs the following checks for each IS-IS instance:

1. Verifies that the specified IS-IS instance is configured on the device.
2. Verifies the statuses of the graceful restart and graceful restart helper functionalities.

**Expected Results**

- Success: The test will pass if all of the following conditions are met:

  - The specified IS-IS instance is configured on the device.
  - Expected and actual IS-IS graceful restart and graceful restart helper values match.
- Failure: The test will fail if any of the following conditions is met:

  - The specified IS-IS instance is not configured on the device.
  - Expected and actual IS-IS graceful restart and graceful restart helper values do not match.
- Skipped: The test will skip if IS-IS is not configured on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   isis:
>     - VerifyISISGracefulRestart:
>         instances:
>           - name: '1'
>             vrf: default
>             graceful_restart: True
>             graceful_restart_helper: False
>           - name: '2'
>             vrf: default
>           - name: '11'
>             vrf: test
>             graceful_restart: True
>           - name: '12'
>             vrf: test
>             graceful_restart_helper: False
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `instances` | `list[ISISInstance]` | List of IS-IS instance entries. | *\-* |

### VerifyISISInterfaceMode

Verifies IS-IS interfaces are running in the correct mode.

**Expected Results**

- Success: The test will pass if all provided IS-IS interfaces are running in the correct mode.
- Failure: The test will fail if any of the provided IS-IS interfaces are not configured or running in the incorrect mode.
- Skipped: The test will be skipped if IS-IS is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   isis:
>     - VerifyISISInterfaceMode:
>         interfaces:
>           - name: Loopback0
>             mode: passive
>           - name: Ethernet2
>             mode: passive
>             level: 2
>           - name: Ethernet1
>             mode: point-to-point
>             vrf: PROD
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[ISISInterface]` | List of IS-IS interfaces with their information. | *\-* |

### VerifyISISNeighborCount

Verifies the number of IS-IS neighbors per interface and level.

**Expected Results**

- Success: The test will pass if all provided IS-IS interfaces have the expected number of neighbors.
- Failure: The test will fail if any of the provided IS-IS interfaces are not configured or have an incorrect number of neighbors.
- Skipped: The test will be skipped if IS-IS is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   isis:
>     - VerifyISISNeighborCount:
>         interfaces:
>           - name: Ethernet1
>             level: 1
>             count: 2
>           - name: Ethernet2
>             level: 2
>             count: 1
>           - name: Ethernet3
>             count: 2
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[ISISInterface]` | List of IS-IS interfaces with their information. | *\-* |

### VerifyISISNeighborState

Verifies the health of IS-IS neighbors.

**Expected Results**

- Success: The test will pass if all IS-IS neighbors are in the `up` state.
- Failure: The test will fail if any IS-IS neighbor adjacency is down.
- Skipped: The test will be skipped if IS-IS is not configured or no IS-IS neighbor is found.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   isis:
>     - VerifyISISNeighborState:
>         check_all_vrfs: true
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `check_all_vrfs` | `bool` | If enabled, verifies IS-IS instances of all VRFs. | `False` |

### VerifyISISSegmentRoutingAdjacencySegments

Verifies IS-IS segment routing adjacency segments.

> [!WARNING]
>
> **IS-IS SR Limitation**
>
> As of EOS 4.33.1F, IS-IS SR is supported only in the default VRF. Please refer to the IS-IS Segment Routing [documentation](<https://www.arista.com/en/support/toi/eos-4-17-0f/13789-isis-segment-routing>) for more information.

**Expected Results**

- Success: The test will pass if all provided IS-IS instances have the correct adjacency segments.
- Failure: The test will fail if any of the provided IS-IS instances have no adjacency segments or incorrect segments.
- Skipped: The test will be skipped if IS-IS is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   isis:
>     - VerifyISISSegmentRoutingAdjacencySegments:
>         instances:
>           - name: CORE-ISIS
>             vrf: default
>             segments:
>               - interface: Ethernet2
>                 address: 10.0.1.3
>                 sid_origin: dynamic
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `instances` | `list[ISISInstance]` | List of IS-IS instances with their information. | *\-* |

### VerifyISISSegmentRoutingDataplane

Verifies IS-IS segment routing data-plane configuration.

> [!WARNING]
>
> **IS-IS SR Limitation**
>
> As of EOS 4.33.1F, IS-IS SR is supported only in the default VRF. Please refer to the IS-IS Segment Routing [documentation](<https://www.arista.com/en/support/toi/eos-4-17-0f/13789-isis-segment-routing>) for more information.

**Expected Results**

- Success: The test will pass if all provided IS-IS instances have the correct data-plane configured.
- Failure: The test will fail if any of the provided IS-IS instances have an incorrect data-plane configured.
- Skipped: The test will be skipped if IS-IS is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   isis:
>     - VerifyISISSegmentRoutingDataplane:
>         instances:
>           - name: CORE-ISIS
>             vrf: default
>             dataplane: MPLS
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `instances` | `list[ISISInstance]` | List of IS-IS instances with their information. | *\-* |

### VerifyISISSegmentRoutingTunnels

Verify ISIS-SR tunnels computed by device.

**Expected Results**

- Success: The test will pass if all listed tunnels are computed on device.
- Failure: The test will fail if one of the listed tunnels is missing.
- Skipped: The test will be skipped if ISIS-SR is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   isis:
>     - VerifyISISSegmentRoutingTunnels:
>         entries:
>           # Check only endpoint
>           - endpoint: 1.0.0.122/32
>           # Check endpoint and via TI-LFA
>           - endpoint: 1.0.0.13/32
>             vias:
>               - type: tunnel
>                 tunnel_id: ti-lfa
>           # Check endpoint and via IP routers
>           - endpoint: 1.0.0.14/32
>             vias:
>               - type: ip
>                 nexthop: 1.1.1.1
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `entries` | `list[Tunnel]` | List of tunnels to check on device. | *\-* |

### Input models

### Entry

Alias for the Tunnel model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the Tunnel model.

TODO: Remove this class in ANTA v2.0.0.

### ISISInstance

Model for an IS-IS instance.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | The name of the IS-IS instance. | *\-* |
| `vrf` | `str` | VRF context of the IS-IS instance. | `'default'` |
| `dataplane` | `Literal['MPLS', 'mpls', 'unset']` | Configured SR data-plane for the IS-IS instance. | `'MPLS'` |
| `segments` | `list[Segment] \| None` | List of IS-IS SR segments associated with the instance. Required field in the \`VerifyISISSegmentRoutingAdjacencySegments\` test. | `None` |
| `graceful_restart` | `bool` | Graceful restart status. | `False` |
| `graceful_restart_helper` | `bool` | Graceful restart helper status. | `True` |

### ISISInterface

Model for an IS-IS enabled interface.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `Interface` | Interface name. | *\-* |
| `vrf` | `str` | VRF context of the interface. | `'default'` |
| `level` | `Literal[1, 2]` | IS-IS level of the interface. | `2` |
| `count` | `int \| None` | Expected number of IS-IS neighbors on this interface. Required field in the \`VerifyISISNeighborCount\` test. | `None` |
| `mode` | `Literal['point-to-point', 'broadcast', 'passive'] \| None` | IS-IS network type of the interface. Required field in the \`VerifyISISInterfaceMode\` test. | `None` |

### InterfaceCount

Alias for the ISISInterface model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the ISISInterface model.

TODO: Remove this class in ANTA v2.0.0.

### InterfaceState

Alias for the ISISInterface model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the ISISInterface model.

TODO: Remove this class in ANTA v2.0.0.

### IsisInstance

Alias for the ISISInstance model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the ISISInstance model.

TODO: Remove this class in ANTA v2.0.0.

### Segment

Model for an IS-IS segment.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interface` | `Interface` | Local interface name. | *\-* |
| `level` | `Literal[1, 2]` | IS-IS level of the segment. | `2` |
| `sid_origin` | `Literal['dynamic', 'configured']` | Origin of the segment ID. | `'dynamic'` |
| `address` | `IPv4Address` | Adjacency IPv4 address of the segment. | *\-* |

### Tunnel

Model for a IS-IS SR tunnel.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `endpoint` | `IPv4Network` | Endpoint of the tunnel. | *\-* |
| `vias` | `list[TunnelPath] \| None` | Optional list of paths to reach the endpoint. | `None` |

### TunnelPath

Model for a IS-IS tunnel path.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `nexthop` | `IPv4Address \| None` | Nexthop of the tunnel. | `None` |
| `type` | `Literal['ip', 'tunnel'] \| None` | Type of the tunnel. | `None` |
| `interface` | `Interface \| None` | Interface of the tunnel. | `None` |
| `tunnel_id` | `Literal['TI-LFA', 'ti-lfa', 'unset'] \| None` | Computation method of the tunnel. | `None` |

### Vias

Alias for the TunnelPath model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the TunnelPath model.

TODO: Remove this class in ANTA v2.0.0.
