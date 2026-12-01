### Tests

### VerifyOSPFMaxLSA

Verifies all OSPF instances did not cross the maximum LSA threshold.

> [!NOTE]
>
> Instances with `maxLsa` set to `0` have the LSA limit and its protection disabled and are ignored by this check. All other instances across all VRFs are still evaluated.

**Expected Results**

- Success: The test will pass if all OSPF instances have their LSA limit disabled or did not cross the maximum LSA threshold.
- Failure: The test will fail if some OSPF instances crossed the maximum LSA Threshold.
- Skipped: The test will be skipped if no OSPF instance is found.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   ospf:
>     - VerifyOSPFMaxLSA:
> ```

### VerifyOSPFNeighborCount

Verifies the number of OSPF neighbors in FULL state is the one we expect.

**Expected Results**

- Success: The test will pass if the number of OSPF neighbors in FULL state is the one we expect.
- Failure: The test will fail if the number of OSPF neighbors in FULL state is not the one we expect.
- Skipped: The test will be skipped if no OSPF neighbor is found.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   ospf:
>     - VerifyOSPFNeighborCount:
>         number: 3
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `int` | The expected number of OSPF neighbors in FULL state. | *\-* |

### VerifyOSPFNeighborState

Verifies all OSPF neighbors are in FULL state.

**Expected Results**

- Success: The test will pass if all OSPF neighbors are in FULL state.
- Failure: The test will fail if some OSPF neighbors are not in FULL state.
- Skipped: The test will be skipped if no OSPF neighbor is found.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   ospf:
>     - VerifyOSPFNeighborState:
> ```

### VerifyOSPFSpecificNeighbors

Verifies OSPF specific neighbors.

**Expected Results**

- Success: The test will pass if all specified OSPF neighbors meet expected state and area.
- Failure: The test will fail if OSPF is not configured, or any specified neighbor is not found or has incorrect state/area.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   ospf:
>     - VerifyOSPFSpecificNeighbors:
>         neighbors:
>           - instance: 100
>             vrf: default
>             ip_address: 10.1.255.46
>             local_interface: Ethernet2
>             area_id: 0  # Support for decimal format
>             state: full
>           - instance: 200
>             vrf: DEV
>             ip_address: 10.9.1.1
>             local_interface: Vlan911
>             area_id: 0.0.0.1  # Support for IP address format
>             state: 2Ways
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `neighbors` | `list[OSPFNeighbor]` | List of OSPF neighbors to verify. | *\-* |

### Input models

### OSPFNeighbor

Model for an OSPF neighbor.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `instance` | `int` | OSPF instance. | `Field(ge=1, le=65535)` |
| `vrf` | `str` | VRF context of the OSPF instance. | `'default'` |
| `ip_address` | `IPv4Address` | Neighbor interface IP address. | *\-* |
| `local_interface` | `Interface` | Local interface establishing the adjacency. | *\-* |
| `state` | `Literal['full', '2Ways']` | Expected adjacency state. | `'full'` |
| `area_id` | `IPv4Address \| Annotated[int, Field(ge=0, le=4294967295)]` | OSPF area-id in decimal or IP address format. | *\-* |

#### convert\_area\_id (classmethod)

```
convert_area_id(area_id: IPv4Address | int) -> IPv4Address
```

Convert a decimal OSPF area-id to an IP address format if needed.
