## VerifyTcamProfile

Verifies that the device is using the provided Ternary Content-Addressable Memory (TCAM) profile.

> [!NOTE]

For modular switches, the provided TCAM profile is checked against all linecards.

**Expected Results**

- Success: The test will pass if the provided TCAM profile is actually running on the device.
- Failure: The test will fail if the provided TCAM profile is not running on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.profiles:
>   - VerifyTcamProfile:
>       profile: vxlan-routing
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `profile` | `str` | Expected TCAM profile. | *\-* |

## VerifyUnifiedForwardingTableMode

Verifies the device is using the expected UFT (Unified Forwarding Table) mode.

**Expected Results**

- Success: The test will pass if the device is using the expected UFT mode.
- Failure: The test will fail if the device is not using the expected UFT mode.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.profiles:
>   - VerifyUnifiedForwardingTableMode:
>       mode: 3
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mode` | `Literal[0, 1, 2, 3, 4, 'flexible']` | Expected UFT mode. Valid values are 0, 1, 2, 3, 4, or "flexible". | *\-* |
