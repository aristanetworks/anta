### Tests

### VerifyDNSLookup

Verifies the DNS (Domain Name Service) name to IP address resolution.

**Expected Results**

- Success: The test will pass if a domain name is resolved to an IP address.
- Failure: The test will fail if a domain name does not resolve to an IP address.
- Error: This test will error out if a domain name is invalid.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.services:
>   - VerifyDNSLookup:
>       domain_names:
>         - arista.com
>         - www.google.com
>         - arista.ca
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `domain_names` | `list[str]` | List of domain names. | *\-* |

### VerifyDNSServers

Verifies if the DNS (Domain Name Service) servers are correctly configured.

This test performs the following checks for each specified DNS Server:

1. Confirming correctly registered with a valid IPv4 or IPv6 address with the designated VRF.
2. Ensuring an appropriate priority level.

**Expected Results**

- Success: The test will pass if the DNS server specified in the input is configured with the correct VRF and priority.
- Failure: The test will fail if any of the following conditions are met:

  - The provided DNS server is not configured.
  - The provided DNS server with designated VRF and priority does not match the expected information.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.services:
>   - VerifyDNSServers:
>       dns_servers:
>         - server_address: 10.14.0.1
>           vrf: default
>           priority: 1
>         - server_address: 10.14.0.11
>           vrf: MGMT
>           priority: 0
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `dns_servers` | `list[DnsServer]` | List of DNS servers to verify. | *\-* |

### VerifyErrdisableRecovery

Verifies the error disable recovery functionality.

This test performs the following checks for each specified error disable reason:

1. Verifying if the specified error disable reason exists.
2. Checking if the recovery timer status matches the expected enabled/disabled state.
3. Validating that the timer interval matches the configured value.

**Expected Results**

- Success: The test will pass if:

  - The specified error disable reason exists.
  - The recovery timer status matches the expected state.
  - The timer interval matches the configured value.
- Failure: The test will fail if:

  - The specified error disable reason does not exist.
  - The recovery timer status does not match the expected state.
  - The timer interval does not match the configured value.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.services:
>   - VerifyErrdisableRecovery:
>       reasons:
>         - reason: acl
>           interval: 30
>           status: Enabled
>         - reason: bpduguard
>           interval: 30
>           status: Enabled
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `reasons` | `list[ErrdisableRecovery]` | List of errdisable reasons. | *\-* |

### VerifyHostname

Verifies the hostname of a device.

**Expected Results**

- Success: The test will pass if the hostname matches the provided input.
- Failure: The test will fail if the hostname does not match the provided input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.services:
>   - VerifyHostname:
>       hostname: s1-spine1
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `hostname` | `str` | Expected hostname of the device. | *\-* |

### Input models

### DnsServer

Model for a DNS server configuration.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `server_address` | `IPv4Address \| IPv6Address` | The IPv4 or IPv6 address of the DNS server. | *\-* |
| `vrf` | `str` | The VRF instance in which the DNS server resides. Defaults to 'default'. | `'default'` |
| `priority` | `int` | The priority level of the DNS server, ranging from 0 to 4. Lower values indicate a higher priority, with 0 being the highest and 4 the lowest. | `Field(ge=0, le=4)` |

### ErrDisableReason

Alias for the ErrdisableRecovery model to maintain backward compatibility.

When initialised, it will emit a deprecation warning and call the ErrdisableRecovery model.

TODO: Remove this class in ANTA v2.0.0.

### ErrdisableRecovery

Model for the error disable recovery functionality.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `reason` | `ErrDisableReasons` | Name of the error disable reason. | *\-* |
| `status` | `Literal['Enabled', 'Disabled']` | Operational status of the reason. Defaults to 'Enabled'. | `'Enabled'` |
| `interval` | `int` | Timer interval of the reason in seconds. | `Field(ge=30, le=86400)` |
