## VerifySTPBlockedPorts

Verifies there is no STP blocked ports.

**Expected Results**

- Success: The test will pass if there are NO ports blocked by STP.
- Failure: The test will fail if there are ports blocked by STP.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stp:
>   - VerifySTPBlockedPorts:
> ```

## VerifySTPCounters

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies there is no errors in STP BPDU packets.

**Expected Results**

- Success: The test will pass if there are NO STP BPDU packet errors under all or on specified interfaces participating in STP.
- Failure: The test will fail if there are STP BPDU packet errors on one or many interface(s).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stp:
>   - VerifySTPCounters:
>       interfaces:
>         - Ethernet10
>         - Ethernet12
>       ignored_interfaces:
>         - Vxlan1
>         - Loopback0
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[Interface] \| None` | A list of interfaces to be tested. If not provided, all interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[InterfaceType \| Interface] \| None` | A list of interfaces or interface types like Ethernet which will ignore all Ethernet interfaces. | `None` |

## VerifySTPDisabledVlans

Verifies the STP disabled VLAN(s).

This test performs the following checks:

1. Verifies that the STP is configured.
2. Verifies that the specified VLAN(s) exist on the device.
3. Verifies that the STP is disabled for the specified VLAN(s).

**Expected Results**

- Success: The test will pass if all of the following conditions are met:

  - STP is properly configured on the device.
  - The specified VLAN(s) exist on the device.
  - STP is confirmed to be disabled for all the specified VLAN(s).
- Failure: The test will fail if any of the following condition is met:

  - STP is not configured on the device.
  - The specified VLAN(s) do not exist on the device.
  - STP is enabled for any of the specified VLAN(s).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stp:
>   - VerifySTPDisabledVlans:
>         vlans:
>           - 6
>           - 4094
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vlans` | `list[VlanId]` | List of STP disabled VLAN(s). | *\-* |

## VerifySTPForwardingPorts

Verifies that all interfaces are in a forwarding state for a provided list of VLAN(s).

**Expected Results**

- Success: The test will pass if all interfaces are in a forwarding state for the specified VLAN(s).
- Failure: The test will fail if one or many interfaces are NOT in a forwarding state in the specified VLAN(s).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stp:
>   - VerifySTPForwardingPorts:
>       vlans:
>         - 10
>         - 20
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vlans` | `list[VlanId]` | List of VLAN on which to verify forwarding states. | *\-* |

## VerifySTPMode

Verifies the configured STP mode for a provided list of VLAN(s).

**Expected Results**

- Success: The test will pass if the STP mode is configured properly in the specified VLAN(s).
- Failure: The test will fail if the STP mode is NOT configured properly for one or more specified VLAN(s).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stp:
>   - VerifySTPMode:
>       mode: rapidPvst
>       vlans:
>         - 10
>         - 20
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mode` | `Literal['mstp', 'rstp', 'rapidPvst']` | STP mode to verify. Supported values: mstp, rstp, rapidPvst. Defaults to mstp. | `'mstp'` |
| `vlans` | `list[VlanId]` | List of VLAN on which to verify STP mode. | *\-* |

## VerifySTPRootPriority

Verifies the STP root priority for a provided list of VLAN or MST instance ID(s).

**Expected Results**

- Success: The test will pass if the STP root priority is configured properly for the specified VLAN or MST instance ID(s).
- Failure: The test will fail if the STP root priority is NOT configured properly for the specified VLAN or MST instance ID(s).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stp:
>   - VerifySTPRootPriority:
>       priority: 32768
>       instances:
>         - 10
>         - 20
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `priority` | `int` | STP root priority to verify. | *\-* |
| `instances` | `list[VlanId]` | List of VLAN or MST instance ID(s). If empty, ALL VLAN or MST instance ID(s) will be verified. | `Field(default=[])` |

## VerifyStpTopologyChanges

Verifies the number of changes across all interfaces in the Spanning Tree Protocol (STP) topology is below a threshold.

**Expected Results**

- Success: The test will pass if the total number of changes across all interfaces is less than the specified threshold.
- Failure: The test will fail if the total number of changes across all interfaces meets or exceeds the specified threshold, indicating potential instability in the topology.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stp:
>   - VerifyStpTopologyChanges:
>       threshold: 10
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `threshold` | `int` | The threshold number of changes in the STP topology. | *\-* |
