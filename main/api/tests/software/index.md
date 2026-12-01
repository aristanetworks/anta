## VerifyEOSExtensions

Verifies that all EOS extensions installed on the device are enabled for boot persistence.

**Expected Results**

- Success: The test will pass if all EOS extensions installed on the device are enabled for boot persistence.
- Failure: The test will fail if some EOS extensions installed on the device are not enabled for boot persistence.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.software:
>   - VerifyEOSExtensions:
> ```

## VerifyEOSVersion

Verifies the EOS version of the device.

**Expected Results**

- Success: The test will pass if the device is running one of the allowed EOS version.
- Failure: The test will fail if the device is not running one of the allowed EOS version.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.software:
>   - VerifyEOSVersion:
>       versions:
>         - 4.25.4M
>         - 4.26.1F
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `versions` | `list[str]` | List of allowed EOS versions. | *\-* |

## VerifyTerminAttrVersion

Verifies the TerminAttr version of the device.

**Expected Results**

- Success: The test will pass if the device is running one of the allowed TerminAttr version.
- Failure: The test will fail if the device is not running one of the allowed TerminAttr version.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.software:
>   - VerifyTerminAttrVersion:
>       versions:
>         - v1.13.6
>         - v1.8.0
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `versions` | `list[str]` | List of allowed TerminAttr versions. | *\-* |
