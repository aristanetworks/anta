### Tests

### VerifyDynamicVlanSource

Verifies dynamic VLAN allocation for specified VLAN sources.

This test performs the following checks for each specified VLAN source:

1. Validates source exists in dynamic VLAN table.
2. Verifies at least one VLAN is allocated to the source.
3. When strict mode is enabled (`strict: true`), ensures no other sources have VLANs allocated.

**Expected Results**

- Success: The test will pass if all of the following conditions are met:

  - Each specified source exists in dynamic VLAN table.
  - Each specified source has at least one VLAN allocated.
  - In strict mode: No other sources have VLANs allocated.
- Failure: The test will fail if any of the following conditions is met:

  - Specified source not found in configuration.
  - Source exists but has no VLANs allocated.
  - In strict mode: Non-specified sources have VLANs allocated.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vlan:
>   - VerifyDynamicVlanSource:
>       sources:
>         - evpn
>         - mlagsync
>       strict: False
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `sources` | `list[DynamicVlanSource]` | The dynamic VLAN source list. | *\-* |
| `strict` | `bool` | If True, only specified sources are allowed to have VLANs allocated. Default is False. | `False` |

### VerifyVlanInternalPolicy

Verifies if the VLAN internal allocation policy is ascending or descending and if the VLANs are within the specified range.

**Expected Results**

- Success: The test will pass if the VLAN internal allocation policy is either ascending or descending and the VLANs are within the specified range.
- Failure: The test will fail if the VLAN internal allocation policy is neither ascending nor descending or the VLANs are outside the specified range.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vlan:
>   - VerifyVlanInternalPolicy:
>       policy: ascending
>       start_vlan_id: 1006
>       end_vlan_id: 4094
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `policy` | `Literal['ascending', 'descending']` | The VLAN internal allocation policy. Supported values: ascending, descending. | *\-* |
| `start_vlan_id` | `VlanId` | The starting VLAN ID in the range. | *\-* |
| `end_vlan_id` | `VlanId` | The ending VLAN ID in the range. | *\-* |

### VerifyVlanStatus

Verifies the administrative status of specified VLANs.

**Expected Results**

- Success: The test will pass if all specified VLANs exist in the configuration and their administrative status is correct.
- Failure: The test will fail if any of the specified VLANs is not found in the configuration or if its administrative status is incorrect.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.vlan:
>   - VerifyVlanStatus:
>       vlans:
>         - vlan_id: 10
>           status: suspended
>         - vlan_id: 4094
>           status: active
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vlans` | `list[Vlan]` | List of VLAN details. | *\-* |

### Input models

### Vlan

Model for a VLAN.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vlan_id` | `VlanId` | The VLAN ID. | *\-* |
| `status` | `Literal['active', 'suspended', 'inactive']` | The VLAN administrative status. | *\-* |
