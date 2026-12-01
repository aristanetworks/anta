### Tests

### VerifyIPProxyARP

Verifies if Proxy ARP is enabled.

**Expected Results**

- Success: The test will pass if Proxy-ARP is enabled on the specified interface(s).
- Failure: The test will fail if Proxy-ARP is disabled on the specified interface(s).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyIPProxyARP:
>       interfaces:
>         - Ethernet1
>         - Ethernet2
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[Interface]` | List of interfaces to be tested. | *\-* |

### VerifyIllegalLACP

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies there are no illegal LACP packets in port channels.

**Expected Results**

- Success: The test will pass if there are no illegal LACP packets received.
- Failure: The test will fail if there is at least one illegal LACP packet received.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyIllegalLACP:
>       ignored_interfaces:
>         - Port-Channel1
>         - Port-Channel2
>       interfaces:
>         - Port-Channel10
>         - Port-Channel12
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[PortChannelInterface] \| None` | A list of port-channel interfaces to be tested. If not provided, all port-channel interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[PortChannelInterface] \| None` | A list of port-channel interfaces to ignore. | `None` |

### VerifyInterfaceDiscards

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies that the interfaces packet discard counters are equal to zero.

**Expected Results**

- Success: The test will pass if all or specified interfaces have discard counters equal to zero.
- Failure: The test will fail if one or more interfaces have non-zero discard counters.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfaceDiscards:
>       interfaces:
>         - Ethernet1
>         - Port-Channel1
>       ignored_interfaces:
>         - Vxlan1
>         - Loopback0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[Interface] \| None` | A list of interfaces to be tested. If not provided, all interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[InterfaceType \| Interface] \| None` | A list of interfaces or interface types like Management which will ignore all Management interfaces. | `None` |

### VerifyInterfaceErrDisabled

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies there are no interfaces in the errdisabled state.

**Expected Results**

- Success: The test will pass if there are no interfaces in the errdisabled state.
- Failure: The test will fail if there is at least one interface in the errdisabled state.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfaceErrDisabled:
>       interfaces:
>         - Ethernet1/1
>       ignored_interfaces:
>         - Ethernet1/5
>         - Ethernet1/6
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[Interface] \| None` | A list of interfaces to be tested. If not provided, all interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[InterfaceType \| Interface] \| None` | A list of interfaces or interface types like Management which will ignore all Management interfaces. | `None` |

### VerifyInterfaceErrors

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies that the interfaces error counters are equal to zero.

**Expected Results**

- Success: The test will pass if all interfaces have error counters equal to zero.
- Failure: The test will fail if one or more interfaces have non-zero error counters.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfaceErrors:
>       interfaces:
>         - Ethernet1/1
>       ignored_interfaces:
>         - Ethernet1/5
>         - Ethernet1/6
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[Interface] \| None` | A list of interfaces to be tested. If not provided, all interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[InterfaceType \| Interface] \| None` | A list of interfaces or interface types like Management which will ignore all Management interfaces. | `None` |

### VerifyInterfaceIPv4

Verifies the interface IPv4 addresses.

**Expected Results**

- Success: The test will pass if an interface is configured with a correct primary and secondary IPv4 address.
- Failure: The test will fail if an interface is not found or the primary and secondary IPv4 addresses do not match with the input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfaceIPv4:
>       interfaces:
>         - name: Ethernet2
>           primary_ip: 172.30.11.1/31
>           secondary_ips:
>             - 10.10.10.1/31
>             - 10.10.10.10/31
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[InterfaceState]` | List of interfaces with their details. | *\-* |

### VerifyInterfaceUtilization

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies that the utilization of interfaces is below a certain threshold.

Load interval (default to 5 minutes) is defined in device configuration.

> [!WARNING]
>
> This test has been implemented for full-duplex interfaces only.

**Expected Results**

- Success: The test will pass if all or specified interfaces are full duplex and have a usage below the threshold.
- Failure: The test will fail if any interface is non full-duplex or has a usage above the threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfaceUtilization:
>       threshold: 70.0
>       ignored_interfaces:
>         - Ethernet1
>         - Port-Channel1
>       interfaces:
>         - Ethernet10
>         - Loopback0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `threshold` | `Percent` | Interface utilization threshold above which the test will fail. | `75.0` |
| `interfaces` | `list[Interface] \| None` | A list of interfaces to be tested. If not provided, all interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[InterfaceType \| Interface] \| None` | A list of interfaces or interface types like Management which will ignore all Management interfaces. | `None` |

### VerifyInterfacesBER

Verifies interfaces pre-FEC bit error rate (BER) and FEC uncorrected codewords.

**Expected Results**

- Success: The test will pass if all tested interfaces have a pre-FEC BER below the specified maximum threshold and have zero uncorrected FEC codewords.
- Failure: The test will fail if any tested interface has a BER exceeding the maximum threshold or reports any uncorrected FEC codewords.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesBER:
>       interfaces:
>         - Ethernet1/1
>         - Ethernet2/1
>       max_ber_threshold: 1e-6
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[EthernetInterface] \| None` | A list of Ethernet interfaces to be tested. If not provided, all Ethernet interfaces (excluding any in \`ignored\_interfaces\`) with PHY details are tested. | `None` |
| `ignored_interfaces` | `list[EthernetInterface] \| None` | A list of Ethernet interfaces to ignore. | `None` |
| `max_ber_threshold` | `float` | The maximum acceptable Pre-FEC BER. | `1e-07` |
| `fail_on_uncorrected_codewords` | `bool` | If True, the test will fail if any uncorrected FEC codewords are detected. | `True` |

### VerifyInterfacesCounterDetails

Verifies the interfaces counter details.

> [!NOTE]
>
> This test specifically applies to **physical interfaces** (e.g., Ethernet and Management interfaces).
>
> It offers a more granular check of interface counters, including link status changes, compared to `VerifyInterfaceDiscards` and `VerifyInterfaceErrors` tests.

**Expected Results**

- Success: The test will pass if all tested interfaces have counters and link status changes at or below the defined thresholds.
- Failure: The test will fail if any tested interface has one or more counters or a link status changes count that exceeds its defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesCounterDetails:
>       interfaces:  # Optionally target specific interfaces
>         - Ethernet1/1
>         - Ethernet2/1
>       ignored_interfaces:  # OR ignore specific interfaces
>         - Management0
>       counters_threshold: 10
>       link_status_changes_threshold: 100
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[EthernetInterface \| ManagementInterface] \| None` | A list of Ethernet or Management interfaces to be tested. If not provided, all Ethernet or Management interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[EthernetInterface \| ManagementInterface] \| None` | A list of Ethernet or Management interfaces to ignore. | `None` |
| `counters_threshold` | `PositiveInteger` | The maximum acceptable value for each verified counter. | `0` |
| `link_status_changes_threshold` | `PositiveInteger` | The maximum acceptable number of link status changes. | `100` |

### VerifyInterfacesECNCounters

Verifies the interfaces ECN counters for all queues.

**Expected Results**

- Success: The test will pass if all tested interfaces have ECN counters below the defined threshold.
- Failure: The test will fail if any tested interface ECN counter exceeds the defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesECNCounters:
>       interfaces:  # Optionally target specific interfaces
>         - Ethernet1/1
>         - Ethernet2/1
>       ignored_interfaces:  # OR ignore specific interfaces
>         - Management0
>       counters_threshold: 0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[EthernetInterface \| ManagementInterface] \| None` | A list of Ethernet or Management interfaces to be tested. If not provided, all Ethernet or Management interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[EthernetInterface \| ManagementInterface] \| None` | A list of Ethernet or Management interfaces to ignore. | `None` |
| `counters_threshold` | `PositiveInteger` | The maximum acceptable number of ECN-marked packets. | `0` |

### VerifyInterfacesEgressQueueDrops

Verifies interface egress queue drop counters.

**Expected Results**

- Success: The test will pass if all egress queue drop counters are within the defined threshold.
- Failure: The test will fail if any egress queue drop counters exceeds the defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesEgressQueueDrops:
>       interfaces:
>         - Et1
>         - Et2
>       traffic_classes:
>         - TC0
>         - TC3
>       drop_precedences:
>         - DP0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[EthernetInterface] \| None` | A list of interfaces to be tested. If not provided, all interfaces are tested. | `None` |
| `ignored_interfaces` | `list[EthernetInterface] \| None` | A list of Ethernet interfaces to ignore. | `None` |
| `traffic_classes` | `list[str] \| None` | List of traffic classes to be verified - TC0, TC1, etc. If None, all available traffic classes will be checked. | `None` |
| `queue_types` | `list[Literal['unicast', 'multicast']]` | List of queue types to be verified. If None, unicast and multicast queue types will be checked. | `Field(default=['unicast', 'multicast'])` |
| `drop_precedences` | `list[DropPrecedence]` | List of drop precedences to be verified - DP0, DP1, etc. If None, only DP0 will be checked. | `Field(default=['DP0'])` |
| `packet_drop_threshold` | `PositiveInteger` | Threshold for the number of dropped packets. | `0` |

### VerifyInterfacesOpticsReceivePower

Verifies that the receive power levels of optical interface transceivers are within acceptable limits.

> [!NOTE]
>
> **Info**
>
> This test only applies to interface transceivers that support Digital Optical Monitoring (DOM).
>
> Unless otherwise stated, DOM capabilities are supported on all Arista AOCs and optical transceivers.

> [!TIP]
>
> Set `ignore_shutdown_interfaces: true` to skip administratively shutdown interfaces and avoid false failures.

**Expected Results**

- Success: The test will pass if all tested interfaces have their installed transceiver receive power levels above their low-alarm threshold, considering the defined tolerance.
- Failure: The test will fail if any interface reports a receive power level from its transceiver that, after subtracting the tolerance, falls below its low-alarm threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesOpticsReceivePower:
>       interfaces:  # Optionally target specific interfaces
>         - Ethernet1/1
>         - Ethernet2/1
>       ignored_interfaces:  # OR ignore specific interfaces
>         - Ethernet3/1
>       failure_margin: 2
>       ignore_shutdown_interfaces: true
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[EthernetInterface] \| None` | A list of Ethernet interfaces to be tested. If not provided, all Ethernet interfaces (excluding any in \`ignored\_interfaces\`) with DOM support are tested. | `None` |
| `ignored_interfaces` | `list[EthernetInterface] \| None` | A list of Ethernet interfaces to ignore. | `None` |
| `failure_margin` | `PositiveInteger` | Proactive failure margin in dB. The test will fail if the receive power is weaker than the low-alarm threshold plus this margin. | `Field(default=2)` |
| `ignore_shutdown_interfaces` | `bool` | If \`True\`, administratively shutdown interfaces are skipped. | `False` |

### VerifyInterfacesOpticsTemperature

Verifies that the temperature of optical interface transceivers is within acceptable limits.

> [!NOTE]
>
> **Info**
>
> This test only applies to interface transceivers that support Digital Optical Monitoring (DOM).
>
> Unless otherwise stated, DOM capabilities are supported on all Arista AOCs and optical transceivers.

**Expected Results**

- Success: The test will pass if the temperature of all tested transceivers is within the defined threshold.
- Failure: The test will fail if any transceiver reports a temperature that exceeds the defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesOpticsTemperature:
>       interfaces:  # Optionally target specific interfaces
>         - Ethernet1/1
>         - Ethernet2/1
>       ignored_interfaces:  # OR ignore specific interfaces
>         - Ethernet3/1
>       max_transceiver_temperature: 68
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[EthernetInterface] \| None` | A list of Ethernet interfaces to be tested. If not provided, all Ethernet interfaces (excluding any in \`ignored\_interfaces\`) with DOM support are tested. | `None` |
| `ignored_interfaces` | `list[EthernetInterface] \| None` | A list of Ethernet interfaces to ignore. | `None` |
| `max_transceiver_temperature` | `float` | The temperature threshold in degrees Celsius (°C). | `68.0` |

### VerifyInterfacesPFCCounters

Verifies the interfaces PFC frame send and receive counters.

**Expected Results**

- Success: The test will pass if both the sent and received PFC frame counts on all tested interfaces are below the defined threshold.
- Failure: The test will fail if either the sent or received PFC frame count on any tested interface exceeds the defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesPFCCounters:
>       interfaces:  # Optionally target specific interfaces
>         - Ethernet1/1
>         - Ethernet2/1
>       ignored_interfaces:  # OR ignore specific interfaces
>         - Management0
>       counters_threshold: 0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[EthernetInterface \| ManagementInterface] \| None` | A list of Ethernet or Management interfaces to be tested. If not provided, all Ethernet or Management interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[EthernetInterface \| ManagementInterface] \| None` | A list of Ethernet or Management interfaces to ignore. | `None` |
| `counters_threshold` | `PositiveInteger` | The maximum acceptable value for PFC sent and received frame. | `0` |

### VerifyInterfacesSpeed

Verifies the speed, lanes, auto-negotiation status, and mode as full duplex for interfaces.

- If the auto-negotiation status is set to True, verifies that auto-negotiation is successful, the mode is full duplex and the speed/lanes match the input.
- If the auto-negotiation status is set to False, verifies that the mode is full duplex and the speed/lanes match the input.

**Expected Results**

- Success: The test will pass if an interface is configured correctly with the specified speed, lanes, auto-negotiation status, and mode as full duplex.
- Failure: The test will fail if an interface is not found, if the speed, lanes, and auto-negotiation status do not match the input, or mode is not full duplex.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesSpeed:
>       interfaces:
>         - name: Ethernet2
>           auto: False
>           speed: 10
>         - name: Eth3
>           auto: True
>           speed: 100
>           lanes: 1
>         - name: Eth2
>           auto: False
>           speed: 2.5
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[InterfaceState]` | List of interfaces with their expected state. | *\-* |

### VerifyInterfacesStatus

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the operational states of specified interfaces to ensure they match expected configurations.

This test performs the following checks for each specified interface:

1. If `line_protocol_status` is defined, both `status` and `line_protocol_status` are verified for the specified interface.
2. If `line_protocol_status` is not provided but the `status` is “up”, it is assumed that both the status and line protocol should be “up”.
3. If the interface `status` is not “up”, only the interface’s status is validated, with no line protocol check performed.

**Expected Results**

- Success: If the interface status and line protocol status matches the expected operational state for all specified interfaces.
- Failure: If any of the following occur:

  - The specified interface is not configured.
  - The specified interface status and line protocol status does not match the expected operational state for any interface.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesStatus:
>       interfaces:
>         - name: Ethernet1
>           status: up
>         - name: Port-Channel100
>           status: down
>           line_protocol_status: lowerLayerDown
>         - name: Ethernet49/1
>           status: adminDown
>           line_protocol_status: notPresent
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[InterfaceState]` | List of interfaces with their expected state. | *\-* |

### VerifyInterfacesTridentCounters

Verifies the Trident debug counters of all interfaces.

Compatible with Arista 7358X, 7300X, 7050X, 7010TX, 750XP, 720 and 710 series platforms featuring the Trident series chip.

**Expected Results**

- Success: The test will pass if all interfaces have drop and error counter values below the defined threshold.
- Failure: The test will fail if any interface has drop or error counter values above the defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesTridentCounters:
>       ignored_counters:
>         - nonCongestionDiscard
>         - rxFpDrop
>         - rxVlanDrop
>       packet_drop_threshold: 0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `packet_drop_threshold` | `PositiveInteger` | Threshold for the number of dropped packets. | `0` |
| `ignored_counters` | `list[str] \| None` | A list of interface counters to ignore. If None, all available counters will be checked. | `None` |

### VerifyInterfacesVoqAndEgressQueueDrops

Verifies interface ingress VOQ and egress queue drop counters.

Compatible with Arista 7280R, 7500R, 7800R and 7700R series platforms supporting Virtual Output Queues (VOQ).

**Expected Results**

- Success: The test will pass if all VOQ and egress queue drops are within the defined threshold.
- Failure: The test will fail if any VOQ or egress queue drop exceeds the defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyInterfacesVoqAndEgressQueueDrops:
>       interfaces:
>         - Et1
>         - Et2
>       traffic_classes:
>         - TC0
>         - TC3
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[Interface] \| None` | A list of interfaces to be tested. If not provided, all interfaces are tested. | `None` |
| `traffic_classes` | `list[str] \| None` | List of traffic classes to be verified - TC0, TC1, etc. If None, all available traffic classes will be checked. | `None` |
| `packet_drop_threshold` | `PositiveInteger` | Threshold for the number of dropped packets. | `0` |

### VerifyIpVirtualRouterMac

Verifies the IP virtual router MAC address.

**Expected Results**

- Success: The test will pass if the IP virtual router MAC address matches the input.
- Failure: The test will fail if the IP virtual router MAC address does not match the input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyIpVirtualRouterMac:
>       mac_address: 00:1c:73:00:dc:01
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mac_address` | `MacAddress` | IP virtual router MAC address. | *\-* |

### VerifyL2MTU

Verifies the L2 MTU of bridged interfaces.

Test that layer 2 (bridged) interfaces are configured with the correct MTU.

**Expected Results**

- Success: The test will pass if all layer 2 interfaces have the proper MTU configured.
- Failure: The test will fail if one or many layer 2 interfaces have the wrong MTU configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyL2MTU:
>       mtu: 9214
>       ignored_interfaces:
>         - Ethernet2/1
>         - Port-Channel  # Ignore all Port-Channel interfaces
>       specific_mtu:
>         - Ethernet1/1: 1500
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mtu` | `int` | Expected L2 MTU configured on all non-excluded interfaces. | `9214` |
| `ignored_interfaces` | `list[InterfaceType \| Interface]` | A list of L2 interfaces or interface types like Ethernet, Port-Channel which will ignore all Ethernet and Port-Channel interfaces. Takes precedence over the \`specific\_mtu\` field. | `Field(default=['Dps', 'Fabric', 'Loopback', 'Management', 'Recirc-Channel', 'Tunnel', 'Vlan', 'Vxlan'])` |
| `specific_mtu` | `list[dict[Interface, int]]` | A list of dictionary of L2 interfaces with their expected L2 MTU configured. | `Field(default=[])` |

### VerifyL3MTU

Verifies the L3 MTU of routed interfaces.

Test that layer 3 (routed) interfaces are configured with the correct MTU.

**Expected Results**

- Success: The test will pass if all layer 3 interfaces have the proper MTU configured.
- Failure: The test will fail if one or many layer 3 interfaces have the wrong MTU configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyL3MTU:
>       mtu: 1500
>       ignored_interfaces:
>           - Management  # Ignore all Management interfaces
>           - Ethernet2.100
>           - Ethernet1/1
>       specific_mtu:
>           - Ethernet10: 9200
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mtu` | `int` | Expected L3 MTU configured on all non-excluded interfaces. | `1500` |
| `ignored_interfaces` | `list[InterfaceType \| Interface]` | A list of L3 interfaces or interfaces types like Loopback, Tunnel which will ignore all Loopback and Tunnel interfaces. Takes precedence over the \`specific\_mtu\` field. | `Field(default=['Dps', 'Fabric', 'Loopback', 'Management', 'Recirc-Channel', 'Tunnel', 'Vxlan'])` |
| `specific_mtu` | `list[dict[Interface, int]]` | A list of dictionary of L3 interfaces with their expected L3 MTU configured. | `Field(default=[])` |

### VerifyLACPInterfacesStatus

Verifies the Link Aggregation Control Protocol (LACP) status of the interface.

This test performs the following checks for each specified interface:

1. Verifies that the interface is a member of the LACP port channel.
2. Verifies LACP port states and operational status:

   - Activity: Active LACP mode (initiates)
   - Timeout: Short (Fast Mode), Long (Slow Mode - default)
   - Aggregation: Port aggregable
   - Synchronization: Port in sync with partner
   - Collecting: Incoming frames aggregating
   - Distributing: Outgoing frames aggregating

**Expected Results**

- Success: Interface is bundled and all LACP states match expected values for both actor and partner
- Failure: If any of the following occur:

  - Interface or port channel is not configured.
  - Interface is not bundled in port channel.
  - Actor or partner port LACP states don’t match expected configuration.
  - LACP rate (timeout) mismatch when fast mode is configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyLACPInterfacesStatus:
>       interfaces:
>         - name: Ethernet1
>           portchannel: Port-Channel100
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[InterfaceState]` | List of interfaces with their expected state. | *\-* |

### VerifyLoopbackCount

Verifies that the device has the expected number of loopback interfaces and all are operational.

**Expected Results**

- Success: The test will pass if the device has the correct number of loopback interfaces and none are down.
- Failure: The test will fail if the loopback interface count is incorrect or any are non-operational.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyLoopbackCount:
>       number: 3
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `PositiveInteger` | Number of loopback interfaces expected to be present. | *\-* |

### VerifyPortChannels

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies there are no inactive ports in port channels.

**Expected Results**

- Success: The test will pass if there are no inactive ports in all or specified port channels.
- Failure: The test will fail if there is at least one inactive port in a port channel.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyPortChannels:
>       ignored_interfaces:
>         - Port-Channel1
>         - Port-Channel2
>       interfaces:
>         - Port-Channel11
>         - Port-Channel22
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[PortChannelInterface] \| None` | A list of port-channel interfaces to be tested. If not provided, all port-channel interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[PortChannelInterface] \| None` | A list of port-channel interfaces to ignore. | `None` |

### VerifySVI

Verifies the status of all SVIs.

**Expected Results**

- Success: The test will pass if all SVIs are up.
- Failure: The test will fail if one or many SVIs are not up.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifySVI:
> ```

### VerifyStormControlDrops

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies there are no interface storm-control drop counters.

**Expected Results**

- Success: The test will pass if there are no storm-control drop counters.
- Failure: The test will fail if there is at least one storm-control drop counter.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.interfaces:
>   - VerifyStormControlDrops:
>       interfaces:
>         - Ethernet1
>         - Ethernet2
>       ignored_interfaces:
>         - Vxlan1
>         - Loopback0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[Interface] \| None` | A list of interfaces to be tested. If not provided, all interfaces (excluding any in \`ignored\_interfaces\`) are tested. | `None` |
| `ignored_interfaces` | `list[InterfaceType \| Interface] \| None` | A list of interfaces or interface types like Management which will ignore all Management interfaces. | `None` |

### Input models

### InterfaceDetail

Alias for the InterfaceState model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the InterfaceState model.

TODO: Remove this class in ANTA v2.0.0.

### InterfaceState

Model for an interface state.

TODO: Need to review this class name in ANTA v2.0.0.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `Interface` | Interface to validate. | *\-* |
| `description` | `str \| None` | Optional metadata describing the interface. Used for reporting. | `None` |
| `status` | `Literal['up', 'down', 'adminDown'] \| None` | Expected status of the interface. Required field in the \`VerifyInterfacesStatus\` test. | `None` |
| `line_protocol_status` | `Literal['up', 'down', 'testing', 'unknown', 'dormant', 'notPresent', 'lowerLayerDown'] \| None` | Expected line protocol status of the interface. Optional field in the \`VerifyInterfacesStatus\` test. | `None` |
| `portchannel` | `PortChannelInterface \| None` | Port-Channel in which the interface is bundled. Required field in the \`VerifyLACPInterfacesStatus\` test. | `None` |
| `lacp_rate_fast` | `bool` | Specifies the LACP timeout mode for the link aggregation group. Options: - True: Also referred to as fast mode. - False: The default mode, also known as slow mode. Can be enabled in the \`VerifyLACPInterfacesStatus\` tests. | `False` |
| `lacp_churn_state` | `bool` | Flag to validate LACP churn state. Can be enabled in the \`VerifyLACPInterfacesStatus\` test. | `False` |
| `primary_ip` | `IPv4Interface \| None` | Primary IPv4 address in CIDR notation. Required field in the \`VerifyInterfaceIPv4\` test. | `None` |
| `secondary_ips` | `list[IPv4Interface] \| None` | List of secondary IPv4 addresses in CIDR notation. Can be provided in the \`VerifyInterfaceIPv4\` test. | `None` |
| `auto` | `bool` | The auto-negotiation status of the interface. Can be provided in the \`VerifyInterfacesSpeed\` test. | `False` |
| `speed` | `float \| None` | The speed of the interface in Gigabits per second. Valid range is 1 to 1000. Required field in the \`VerifyInterfacesSpeed\` test. | `Field(default=None, ge=1, le=1000)` |
| `lanes` | `int \| None` | The number of lanes in the interface. Valid range is 1 to 8. Can be provided in the \`VerifyInterfacesSpeed\` test. | `Field(default=None, ge=1, le=8)` |
