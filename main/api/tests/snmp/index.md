### Tests

### VerifySnmpContact

Verifies the SNMP contact of a device.

**Expected Results**

- Success: The test will pass if the SNMP contact matches the provided input.
- Failure: The test will fail if the SNMP contact does not match the provided input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpContact:
>       contact: Jon@example.com
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `contact` | `str` | Expected SNMP contact details of the device. | *\-* |

### VerifySnmpErrorCounters

Verifies the SNMP error counters.

By default, all error counters will be checked for any non-zero values. An optional list of specific error counters can be provided for granular testing.

**Expected Results**

- Success: The test will pass if the SNMP error counter(s) are zero/None.
- Failure: The test will fail if the SNMP error counter(s) are non-zero/not None/Not Found or is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpErrorCounters:
>       error_counters:
>         - inVersionErrs
>         - inBadCommunityNames
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `error_counters` | `list[SnmpErrorCounter] \| None` | Optional list of SNMP error counters to be verified. If not provided, test will verifies all error counters. | `None` |

### VerifySnmpGroup

Verifies the SNMP group configurations for specified version(s).

This test performs the following checks:

1. Verifies that the SNMP group is configured for the specified version.
2. For SNMP version 3, verify that the security model matches the expected value.
3. Ensures that SNMP group configurations, including read, write, and notify views, align with version-specific requirements.

**Expected Results**

- Success: The test will pass if the provided SNMP group and all specified parameters are correctly configured.
- Failure: The test will fail if the provided SNMP group is not configured or if any specified parameter is not correctly configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpGroup:
>       snmp_groups:
>         - group_name: Group1
>           version: v1
>           read_view: group_read_1
>           write_view: group_write_1
>           notify_view: group_notify_1
>         - group_name: Group2
>           version: v3
>           read_view: group_read_2
>           write_view: group_write_2
>           notify_view: group_notify_2
>           authentication: priv
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `snmp_groups` | `list[SnmpGroup]` | List of SNMP groups. | *\-* |

### VerifySnmpHostLogging

Verifies SNMP logging configurations.

This test performs the following checks:

1. SNMP logging is enabled globally.
2. For each specified SNMP host:

   - Host exists in configuration.
   - Host’s VRF assignment matches expected value.

**Expected Results**

- Success: The test will pass if all of the following conditions are met:

  - SNMP logging is enabled on the device.
  - All specified hosts are configured with correct VRF assignments.
- Failure: The test will fail if any of the following conditions is met:

  - SNMP logging is disabled on the device.
  - SNMP host not found in configuration.
  - Host’s VRF assignment doesn’t match expected value.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpHostLogging:
>       hosts:
>         - hostname: 192.168.1.100
>           vrf: default
>         - hostname: 192.168.1.103
>           vrf: MGMT
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `hosts` | `list[SnmpHost]` | List of SNMP hosts. | *\-* |

### VerifySnmpIPv4Acl

Verifies if the SNMP agent has IPv4 ACL(s) configured.

**Expected Results**

- Success: The test will pass if the SNMP agent has the provided number of IPv4 ACL(s) in the specified VRF.
- Failure: The test will fail if the SNMP agent has not the right number of IPv4 ACL(s) in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpIPv4Acl:
>       number: 3
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `PositiveInteger` | The number of expected IPv4 ACL(s). | *\-* |
| `vrf` | `str` | The name of the VRF in which to check for the SNMP agent. Defaults to \`default\` VRF. | `'default'` |

### VerifySnmpIPv6Acl

Verifies if the SNMP agent has IPv6 ACL(s) configured.

**Expected Results**

- Success: The test will pass if the SNMP agent has the provided number of IPv6 ACL(s) in the specified VRF.
- Failure: The test will fail if the SNMP agent has not the right number of IPv6 ACL(s) in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpIPv6Acl:
>       number: 3
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `PositiveInteger` | The number of expected IPv6 ACL(s). | *\-* |
| `vrf` | `str` | The name of the VRF in which to check for the SNMP agent. Defaults to \`default\` VRF. | `'default'` |

### VerifySnmpLocation

Verifies the SNMP location of a device.

**Expected Results**

- Success: The test will pass if the SNMP location matches the provided input.
- Failure: The test will fail if the SNMP location does not match the provided input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpLocation:
>       location: New York
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `location` | `str` | Expected SNMP location of the device. | *\-* |

### VerifySnmpNotificationHost

Verifies the SNMP notification host(s) (SNMP manager) configurations.

This test performs the following checks for each specified host:

1. Verifies that the SNMP host(s) is configured on the device.
2. Verifies that the notification type (“trap” or “inform”) matches the expected value.
3. Ensures that UDP port provided matches the expected value.
4. Ensures the following depending on SNMP version:

   - For SNMP version v1/v2c, a valid community string is set and matches the expected value.
   - For SNMP version v3, a valid user field is set and matches the expected value.

**Expected Results**

- Success: The test will pass if all of the following conditions are met:

  - The SNMP host(s) is configured on the device.
  - The notification type (“trap” or “inform”) and UDP port match the expected value.
  - Ensures the following depending on SNMP version:

    - For SNMP version v1/v2c, a community string is set and it matches the expected value.
    - For SNMP version v3, a valid user field is set and matches the expected value.
- Failure: The test will fail if any of the following conditions is met:

  - The SNMP host(s) is not configured on the device.
  - The notification type (“trap” or “inform”) or UDP port do not matches the expected value.
  - Ensures the following depending on SNMP version:

    - For SNMP version v1/v2c, a community string is not matches the expected value.
    - For SNMP version v3, an user field is not matches the expected value.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpNotificationHost:
>       notification_hosts:
>         - hostname: spine
>           vrf: default
>           notification_type: trap
>           version: v1
>           udp_port: 162
>           community_string: public
>         - hostname: 192.168.1.100
>           vrf: default
>           notification_type: trap
>           version: v3
>           udp_port: 162
>           user: public
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `notification_hosts` | `list[SnmpHost]` | List of SNMP host(s). | *\-* |

### VerifySnmpPDUCounters

Verifies the SNMP PDU counters.

By default, all SNMP PDU counters will be checked for any non-zero values. An optional list of specific SNMP PDU(s) can be provided for granular testing.

**Expected Results**

- Success: The test will pass if the SNMP PDU counter(s) are non-zero/greater than zero.
- Failure: The test will fail if the SNMP PDU counter(s) are zero/None/Not Found.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpPDUCounters:
>       pdus:
>         - outTrapPdus
>         - inGetNextPdus
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `pdus` | `list[SnmpPdu] \| None` | Optional list of SNMP PDU counters to be verified. If not provided, test will verifies all PDU counters. | `None` |

### VerifySnmpSourceInterface

Verifies SNMP source interfaces.

This test performs the following checks:

1. Verifies that source interface(s) are configured for SNMP.
2. For each specified source interface:

   - Interface is configured in the specified VRF.

**Expected Results**

- Success: The test will pass if the provided SNMP source interface(s) are configured in their specified VRF.
- Failure: The test will fail if any of the provided SNMP source interface(s) are NOT configured in their specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpSourceInterface:
>       interfaces:
>         - interface: Ethernet1
>           vrf: default
>         - interface: Management0
>           vrf: MGMT
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interfaces` | `list[SnmpSourceInterface]` | List of source interfaces. | *\-* |

### VerifySnmpStatus

Verifies if the SNMP agent is enabled.

**Expected Results**

- Success: The test will pass if the SNMP agent is enabled in the specified VRF.
- Failure: The test will fail if the SNMP agent is disabled in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpStatus:
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vrf` | `str` | The name of the VRF in which to check for the SNMP agent. Defaults to \`default\` VRF. | `'default'` |

### VerifySnmpUser

Verifies the SNMP user configurations.

This test performs the following checks for each specified user:

1. User exists in SNMP configuration.
2. Group assignment is correct.
3. For SNMPv3 users only:

   - Authentication type matches (if specified)
   - Privacy type matches (if specified)

**Expected Results**

- Success: If all of the following conditions are met:

  - All users exist with correct group assignments.
  - SNMPv3 authentication and privacy types match specified values.
- Failure: If any of the following occur:

  - User not found in SNMP configuration.
  - Incorrect group assignment.
  - For SNMPv3: Mismatched authentication or privacy types.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.snmp:
>   - VerifySnmpUser:
>       snmp_users:
>         - username: test
>           group_name: test_group
>           version: v3
>           auth_type: MD5
>           priv_type: AES-128
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `snmp_users` | `list[SnmpUser]` | List of SNMP users. | *\-* |

### Input models

### SnmpGroup

Model for an SNMP group.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `group_name` | `str` | SNMP group name. | *\-* |
| `version` | `SnmpVersion` | SNMP protocol version. | *\-* |
| `read_view` | `str \| None` | Optional field, View to restrict read access. | `None` |
| `write_view` | `str \| None` | Optional field, View to restrict write access. | `None` |
| `notify_view` | `str \| None` | Optional field, View to restrict notifications. | `None` |
| `authentication` | `SnmpVersionV3AuthType \| None` | SNMPv3 authentication settings. Required when version is v3. Can be provided in the \`VerifySnmpGroup\` test. | `None` |

#### validate\_inputs

```
validate_inputs() -> Self
```

Validate the inputs provided to the SnmpGroup class.

### SnmpHost

Model for a SNMP host.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `hostname` | `IPv4Address \| Hostname` | IPv4 address or Hostname of the SNMP notification host. | *\-* |
| `vrf` | `str` | Optional VRF for SNMP Hosts. If not provided, it defaults to \`default\`. | `'default'` |
| `notification_type` | `Literal['trap', 'inform']` | Type of SNMP notification (trap or inform), it defaults to trap. | `'trap'` |
| `version` | `SnmpVersion \| None` | SNMP protocol version. Required field in the \`VerifySnmpNotificationHost\` test. | `None` |
| `udp_port` | `Port \| int` | UDP port for SNMP. If not provided then defaults to 162. | `162` |
| `community_string` | `str \| None` | Optional SNMP community string for authentication,required for SNMP version is v1 or v2c. Can be provided in the \`VerifySnmpNotificationHost\` test. | `None` |
| `user` | `str \| None` | Optional SNMP user for authentication, required for SNMP version v3. Can be provided in the \`VerifySnmpNotificationHost\` test. | `None` |

### SnmpSourceInterface

Model for a SNMP source-interface.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interface` | `Interface` | Interface to use as the source IP address of SNMP messages. | *\-* |
| `vrf` | `str` | VRF of the source interface. | `'default'` |

### SnmpUser

Model for a SNMP User.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `username` | `str` | SNMP user name. | *\-* |
| `group_name` | `str` | SNMP group for the user. | *\-* |
| `version` | `SnmpVersion` | SNMP protocol version. | *\-* |
| `auth_type` | `SnmpHashingAlgorithm \| None` | User authentication algorithm. Can be provided in the \`VerifySnmpUser\` test. | `None` |
| `priv_type` | `SnmpEncryptionAlgorithm \| None` | User privacy algorithm. Can be provided in the \`VerifySnmpUser\` test. | `None` |
