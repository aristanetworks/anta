### Tests

### VerifyLLDPNeighbors

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the connection status of the specified LLDP (Link Layer Discovery Protocol) neighbors.

This test performs the following checks for each specified LLDP neighbor:

1. Confirming matching ports on both local and neighboring devices.
2. Ensuring compatibility of device names and interface identifiers.
3. Verifying neighbor configurations match expected values per interface; extra neighbors are ignored.

**Expected Results**

- Success: The test will pass if all the provided LLDP neighbors are present and correctly connected to the specified port and device.
- Failure: The test will fail if any of the following conditions are met:

  - The provided LLDP neighbor is not found in the LLDP table.
  - The system name or port of the LLDP neighbor does not match the expected information.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.connectivity:
>   - VerifyLLDPNeighbors:
>       require_fqdn: False
>       neighbors:
>         - port: Ethernet1
>           neighbor_device: DC1-SPINE1
>           neighbor_port: Ethernet1
>         - port: Ethernet2
>           neighbor_device: dc1-leaf2-server1
>           neighbor_port: iLO
>   - VerifyLLDPNeighbors:
>       require_fqdn: True
>       neighbors:
>         - port: Ethernet1
>           neighbor_device: DC1-SPINE1.local.com
>           neighbor_port: Ethernet1
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `neighbors` | `list[LLDPNeighbor]` | List of LLDP neighbors. | *\-* |
| `require_fqdn` | `bool` | If True (default), neighbor\_device must exactly match the neighbor FQDN system name. If False, the match is performed using only the hostname portion, it can either exactly match or start with the specified hostname. | `True` |
| `Neighbor` | `type[Neighbor]` | To maintain backward compatibility. | `Neighbor` |

### VerifyReachability

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Test network reachability to one or many destination IP(s).

**Expected Results**

- Success: The test will pass if all destination IP(s) are reachable.
- Failure: The test will fail if one or many destination IP(s) are unreachable.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.connectivity:
>   - VerifyReachability:
>       hosts:
>         - source: Management0
>           destination: 1.1.1.1
>           vrf: MGMT
>           df_bit: True
>           size: 100
>           reachable: true
>         - destination: 8.8.8.8
>           vrf: MGMT
>           df_bit: True
>           size: 100
>         - source: fd12:3456:789a:1::1
>           destination: fd12:3456:789a:1::2
>           vrf: default
>           df_bit: True
>           size: 100
>           reachable: false
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `hosts` | `list[Host]` | List of host to ping. | *\-* |
| `Host` | `type[Host]` | To maintain backward compatibility. | `Host` |

### Input models

### Host

Model for a remote host to ping.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `destination` | `IPv4Address \| IPv6Address` | Destination address to ping. | *\-* |
| `source` | `IPv4Address \| IPv6Address \| Interface \| None` | Source address IP or egress interface to use. Can be provided in the \`VerifyReachability\` test. | `None` |
| `description` | `str \| None` | Description of the remote destination. | `None` |
| `vrf` | `str` | VRF context. | `'default'` |
| `repeat` | `int` | Number of ping repetition. | `2` |
| `size` | `int` | Specify datagram size. | `100` |
| `df_bit` | `bool` | Enable do not fragment bit in IP header. | `False` |
| `reachable` | `bool` | Indicates whether the destination should be reachable. | `True` |

### LLDPNeighbor

LLDP (Link Layer Discovery Protocol) model representing the port details and neighbor information.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `port` | `Interface` | The LLDP port for the local device. | *\-* |
| `neighbor_device` | `str` | The system name of the LLDP neighbor device. | *\-* |
| `neighbor_port` | `str` | The LLDP port on the neighboring device. | *\-* |

### Neighbor

Alias for the LLDPNeighbor model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the LLDPNeighbor model.

TODO: Remove this class in ANTA v2.0.0.
