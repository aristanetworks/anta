## VerifyMlagConfigSanity

Verifies there are no MLAG config-sanity inconsistencies.

**Expected Results**

- Success: The test will pass if there are NO MLAG config-sanity inconsistencies.
- Failure: The test will fail if there are MLAG config-sanity inconsistencies.
- Skipped: The test will be skipped if MLAG is ‘disabled’.
- Error: The test will give an error if ‘mlagActive’ is not found in the JSON response.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.mlag:
>   - VerifyMlagConfigSanity:
> ```

## VerifyMlagDualPrimary

Verifies the dual-primary detection and its parameters of the MLAG configuration.

**Expected Results**

- Success: The test will pass if the dual-primary detection is enabled and its parameters are configured properly.
- Failure: The test will fail if the dual-primary detection is NOT enabled or its parameters are NOT configured properly.
- Skipped: The test will be skipped if MLAG is ‘disabled’.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.mlag:
>   - VerifyMlagDualPrimary:
>       detection_delay: 200
>       errdisabled: True
>       recovery_delay: 60
>       recovery_delay_non_mlag: 0
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `detection_delay` | `PositiveInteger` | Delay detection (seconds). | *\-* |
| `errdisabled` | `bool` | Errdisabled all interfaces when dual-primary is detected. | `False` |
| `recovery_delay` | `PositiveInteger` | Delay (seconds) after dual-primary detection resolves until non peer-link ports that are part of an MLAG are enabled. | *\-* |
| `recovery_delay_non_mlag` | `PositiveInteger` | Delay (seconds) after dual-primary detection resolves until ports that are not part of an MLAG are enabled. | *\-* |

## VerifyMlagInterfaces

Verifies there are no inactive or active-partial MLAG ports.

**Expected Results**

- Success: The test will pass if there are NO inactive or active-partial MLAG ports.
- Failure: The test will fail if there are inactive or active-partial MLAG ports.
- Skipped: The test will be skipped if MLAG is ‘disabled’.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.mlag:
>   - VerifyMlagInterfaces:
> ```

## VerifyMlagPrimaryPriority

Verify the MLAG (Multi-Chassis Link Aggregation) primary priority.

**Expected Results**

- Success: The test will pass if the MLAG state is set as ‘primary’ and the priority matches the input.
- Failure: The test will fail if the MLAG state is not ‘primary’ or the priority doesn’t match the input.
- Skipped: The test will be skipped if MLAG is ‘disabled’.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.mlag:
>   - VerifyMlagPrimaryPriority:
>       primary_priority: 3276
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `primary_priority` | `MlagPriority` | The expected MLAG primary priority. | *\-* |

## VerifyMlagReloadDelay

Verifies the reload-delay parameters of the MLAG configuration.

**Expected Results**

- Success: The test will pass if the reload-delay parameters are configured properly.
- Failure: The test will fail if the reload-delay parameters are NOT configured properly.
- Skipped: The test will be skipped if MLAG is ‘disabled’.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.mlag:
>   - VerifyMlagReloadDelay:
>       reload_delay: 300
>       reload_delay_non_mlag: 330
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `reload_delay` | `PositiveInteger` | Delay (seconds) after reboot until non peer-link ports that are part of an MLAG are enabled. | *\-* |
| `reload_delay_non_mlag` | `PositiveInteger` | Delay (seconds) after reboot until ports that are not part of an MLAG are enabled. | *\-* |

## VerifyMlagStatus

Verifies the health status of the MLAG configuration.

**Expected Results**

- Success: The test will pass if the MLAG state is ‘active’, negotiation status is ‘connected’, peer-link status and local interface status are ‘up’.
- Failure: The test will fail if the MLAG state is not ‘active’, negotiation status is not ‘connected’, peer-link status or local interface status are not ‘up’.
- Skipped: The test will be skipped if MLAG is ‘disabled’.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.mlag:
>   - VerifyMlagStatus:
> ```
