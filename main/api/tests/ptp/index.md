## VerifyPtpGMStatus

Verifies that the device is locked to a valid PTP Grandmaster.

To test PTP failover, re-run the test with a secondary GMID configured.

**Expected Results**

- Success: The test will pass if the device is locked to the provided Grandmaster.
- Failure: The test will fail if the device is not locked to the provided Grandmaster.
- Skipped: The test will be skipped if PTP is not configured on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.ptp:
>   - VerifyPtpGMStatus:
>       gmid: 0xec:46:70:ff:fe:00:ff:a9
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `gmid` | `str` | Identifier of the Grandmaster to which the device should be locked. | *\-* |

## VerifyPtpLockStatus

Verifies that the device was locked to the upstream PTP GM in the last minute.

**Expected Results**

- Success: The test will pass if the device was locked to the upstream GM in the last minute.
- Failure: The test will fail if the device was not locked to the upstream GM in the last minute.
- Skipped: The test will be skipped if PTP is not configured on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.ptp:
>   - VerifyPtpLockStatus:
> ```

## VerifyPtpModeStatus

Verifies that the device is configured as a PTP Boundary Clock.

**Expected Results**

- Success: The test will pass if the device is a BC.
- Failure: The test will fail if the device is not a BC.
- Skipped: The test will be skipped if PTP is not configured on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.ptp:
>   - VerifyPtpModeStatus:
> ```

## VerifyPtpOffset

Verifies that the PTP timing offset is within ± 1000ns from the master clock.

**Expected Results**

- Success: The test will pass if the PTP timing offset is within ± 1000ns from the master clock.
- Failure: The test will fail if the PTP timing offset is greater than ± 1000ns from the master clock.
- Skipped: The test will be skipped if PTP is not configured on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.ptp:
>   - VerifyPtpOffset:
> ```

## VerifyPtpPortModeStatus

Verifies the PTP interfaces state.

The interfaces can be in one of the following state: Master, Slave, Passive, or Disabled.

**Expected Results**

- Success: The test will pass if all PTP enabled interfaces are in a valid state.
- Failure: The test will fail if there are no PTP enabled interfaces or if some interfaces are not in a valid state.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.ptp:
>   - VerifyPtpPortModeStatus:
> ```
