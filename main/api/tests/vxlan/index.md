## VerifyVxlan1ConnSettings

Verifies Vxlan1 source interface and UDP port.

**Expected Results**

- Success: Passes if the interface vxlan1 source interface and UDP port are correct.
- Failure: Fails if the interface vxlan1 source interface or UDP port are incorrect.
- Skipped: Skips if the Vxlan1 interface is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vxlan:
>   - VerifyVxlan1ConnSettings:
>       source_interface: Loopback1
>       udp_port: 4789
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_interface` | `VxlanSrcIntf` | Source interface of vxlan1 interface. | *\-* |
| `udp_port` | `int` | UDP port used for vxlan1 interface. | `Field(ge=1024, le=65335)` |

## VerifyVxlan1Interface

Verifies the Vxlan1 interface status.

> [!WARNING]
>
> **Warnings**
>
> The name of this test has been updated from ‘VerifyVxlan’ for better representation.

**Expected Results**

- Success: The test will pass if the Vxlan1 interface is configured with line protocol status and interface status ‘up’.
- Failure: The test will fail if the Vxlan1 interface line protocol status or interface status are not ‘up’.
- Skipped: The test will be skipped if the Vxlan1 interface is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vxlan:
>   - VerifyVxlan1Interface:
> ```

## VerifyVxlan1VVTEPIPAddresses

Verifies the VVTEP IP addresses.

Supports IPv4-only, IPv6-only, or dual-stack. At least one address must be provided.

**Expected Results**

- Success: Passes if the provided VVTEP IP addresses match the ones configured on the VXLAN interface.
- Failure: Fails if any provided VVTEP IP address does not match the configured value, or is not configured.
- Skipped: Skips if the Vxlan1 interface is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vxlan:
>   - VerifyVxlan1VVTEPIPAddresses:
>       ipv4_address: 5.5.5.5
>       ipv6_address: fd00:dc:1::1
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `ipv4_address` | `IPv4Address \| None` | VVTEP IPv4 address. | `None` |
| `ipv6_address` | `IPv6Address \| None` | VVTEP IPv6 address. | `None` |

## VerifyVxlanConfigSanity

Verifies there are no VXLAN config-sanity inconsistencies.

**Expected Results**

- Success: The test will pass if no issues are detected with the VXLAN configuration.
- Failure: The test will fail if issues are detected with the VXLAN configuration.
- Skipped: The test will be skipped if VXLAN is not configured on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vxlan:
>   - VerifyVxlanConfigSanity:
> ```

## VerifyVxlanVniBinding

Verifies the VNI-VLAN, VNI-VRF bindings of the Vxlan1 interface.

**Expected Results**

- Success: The test will pass if the VNI-VLAN and VNI-VRF bindings provided are properly configured.
- Failure: The test will fail if any VNI lacks bindings or if any bindings are incorrect.
- Skipped: The test will be skipped if the Vxlan1 interface is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vxlan:
>   - VerifyVxlanVniBinding:
>       bindings:
>         10010: 10
>         10020: 20
>         500: PROD
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bindings` | `dict[Vni, VlanId \| str]` | VNI-VLAN or VNI-VRF bindings to verify. | *\-* |

## VerifyVxlanVtep

Verifies Vxlan1 VTEP peers.

**Expected Results**

- Success: The test will pass if all provided VTEP peers are identified and matching.
- Failure: The test will fail if any VTEP peer is missing or there are unexpected VTEP peers.
- Skipped: The test will be skipped if the Vxlan1 interface is not configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vxlan:
>   - VerifyVxlanVtep:
>       vteps:
>         - 10.1.1.5
>         - 10.1.1.6
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vteps` | `list[IPv4Address]` | List of VTEP peers to verify. | *\-* |
