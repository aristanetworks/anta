## VerifyFieldNotice44Resolution

Verifies if the device is using an Aboot version that fixes the bug discussed in the Field Notice 44.

Aboot manages system settings prior to EOS initialization.

Reference: [https://www.arista.com/en/support/advisories-notices/field-notice/8756-field-notice-44](<https://www.arista.com/en/support/advisories-notices/field-notice/8756-field-notice-44>)

**Expected Results**

- Success: The test will pass if the device is using an Aboot version that fixes the bug discussed in the Field Notice 44.
- Failure: The test will fail if the device is not using an Aboot version that fixes the bug discussed in the Field Notice 44.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.field_notices:
>   - VerifyFieldNotice44Resolution:
> ```

## VerifyFieldNotice72Resolution

Verifies if the device is potentially exposed to Field Notice 72, and if the issue has been mitigated.

Reference: [https://www.arista.com/en/support/advisories-notices/field-notice/17410-field-notice-0072](<https://www.arista.com/en/support/advisories-notices/field-notice/17410-field-notice-0072>)

**Expected Results**

- Success: The test will pass if the device is not exposed to FN72 and the issue has been mitigated.
- Failure: The test will fail if the device is exposed to FN72 and the issue has not been mitigated.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.field_notices:
>   - VerifyFieldNotice72Resolution:
> ```
