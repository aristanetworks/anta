## VerifyGreenT

Verifies if a GreenT (GRE Encapsulated Telemetry) policy other than the default is created.

**Expected Results**

- Success: The test will pass if a GreenT policy is created other than the default one.
- Failure: The test will fail if no other GreenT policy is created.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.greent:
>   - VerifyGreenT:
> ```

## VerifyGreenTCounters

Verifies if the GreenT (GRE Encapsulated Telemetry) counters are incremented.

**Expected Results**

- Success: The test will pass if the GreenT counters are incremented.
- Failure: The test will fail if the GreenT counters are not incremented.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.greent:
>   - VerifyGreenTCounters:
> ```
