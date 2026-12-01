### Tests

### VerifyLoggingAccounting

Verifies if AAA accounting logs are generated.

**Expected Results**

- Success: The test will pass if AAA accounting logs are generated.
- Failure: The test will fail if AAA accounting logs are NOT generated.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingAccounting:
> ```

### VerifyLoggingEntries

Verifies that log strings are present or absent in the logging buffer.

**Expected Results**

- Success:

  - If `fail_on_match` is `False` (default): the test will pass if all specified patterns are found in the log output.
  - If `fail_on_match` is `True`: the test will pass if none of the specified patterns are found in the log output.
- Failure:

  - If `fail_on_match` is `False`: the test will fail if any of the specified patterns are missing from the log output.
  - If `fail_on_match` is `True`: the test will fail if any of the specified patterns are found in the log output.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingEntries:
>       logging_entries:
>         - regex_match: ".*ACCOUNTING-5-EXEC: cvpadmin ssh.*"
>           last_number_messages: 30
>           severity_level: alerts
>         - regex_match:
>             - ".*SPANTREE-6-INTERFACE_ADD:.*"
>             - ".*ACCOUNTING-5-EXEC: cvpadmin ssh.*"
>           last_number_time_units: 3
>           time_unit: hours
>           severity_level: critical
>           fail_on_match: True
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `logging_entries` | `list[LoggingQuery]` | List of logging entries and regex match. | *\-* |

### VerifyLoggingErrors

Verifies there are no syslog messages with a severity of ERRORS or higher.

**Expected Results**

- Success: The test will pass if there are NO syslog messages with a severity of ERRORS or higher.
- Failure: The test will fail if ERRORS or higher syslog messages are present.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingErrors:
>       last_number_time_units: 10
>       time_unit: hours
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `last_number_time_units` | `Annotated[int, Field(ge=1, le=9999)] \| None` | Number of time units to look in the logging buffers. The actual duration is determined based on the selected \`time\_unit\` (e.g. 5 days, 10 minutes). | `None` |
| `time_unit` | `Literal['days', 'hours', 'minutes', 'seconds']` | Unit of time to be used with \`last\_number\_time\_units\`. | `'days'` |

### VerifyLoggingHostname

Verifies if logs are generated with the device FQDN.

This test performs the following checks:

1. Retrieves the device’s configured FQDN.
2. Sends a test log message at the specified severity log level.
3. Retrieves the most recent logs (last 30 seconds).
4. Verifies that the test message includes the complete FQDN of the device.

**Expected Results**

- Success: If logs are generated with the device’s complete FQDN.
- Failure: If any of the following occur:

  - The test message is not found in recent logs.
  - The log message does not include the device’s FQDN.
  - The FQDN in the log message doesn’t match the configured FQDN.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingHostname:
>       severity_level: informational
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `severity_level` | `LogSeverityLevel` | Log severity level. Defaults to informational. | `'informational'` |

### VerifyLoggingHosts

Verifies logging hosts (syslog servers) for a specified VRF.

**Expected Results**

- Success: The test will pass if the provided syslog servers are configured in the specified VRF.
- Failure: The test will fail if the provided syslog servers are NOT configured in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingHosts:
>       hosts:
>         - 1.1.1.1
>         - 2.2.2.2
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `hosts` | `list[IPv4Address]` | List of hosts (syslog servers) IP addresses. | *\-* |
| `vrf` | `str` | The name of the VRF to transport log messages. Defaults to \`default\`. | `'default'` |

### VerifyLoggingLogsGeneration

Verifies if logs are generated.

This test performs the following checks:

1. Sends a test log message at the specified severity log level.
2. Retrieves the most recent logs (last 30 seconds).
3. Verifies that the test message was successfully logged.

**Expected Results**

- Success: If logs are being generated and the test message is found in recent logs.
- Failure: If any of the following occur:

  - The test message is not found in recent logs.
  - The logging system is not capturing new messages.
  - No logs are being generated.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingLogsGeneration:
>       severity_level: informational
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `severity_level` | `LogSeverityLevel` | Log severity level. Defaults to informational. | `'informational'` |

### VerifyLoggingPersistent

Verifies if logging persistent is enabled and logs are saved in flash.

**Expected Results**

- Success: The test will pass if logging persistent is enabled and logs are in flash.
- Failure: The test will fail if logging persistent is disabled or no logs are saved in flash.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingPersistent:
> ```

### VerifyLoggingSourceIntf

Verifies logging source-interface for a specified VRF.

**Expected Results**

- Success: The test will pass if the provided logging source-interface is configured in the specified VRF.
- Failure: The test will fail if the provided logging source-interface is NOT configured in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingSourceIntf:
>       interface: Management0
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `interface` | `str` | Source-interface to use as source IP of log messages. | *\-* |
| `vrf` | `str` | The name of the VRF to transport log messages. Defaults to \`default\`. | `'default'` |

### VerifyLoggingTimestamp

Verifies if logs are generated with the appropriate timestamp.

This test performs the following checks:

1. Sends a test log message at the specified severity log level.
2. Retrieves the most recent logs (last 30 seconds).
3. Verifies that the test message is present with a high-resolution RFC3339 timestamp format.

   - Example format: `2024-01-25T15:30:45.123456+00:00`.
   - Includes microsecond precision.
   - Contains timezone offset.

**Expected Results**

- Success: If logs are generated with the correct high-resolution RFC3339 timestamp format.
- Failure: If any of the following occur:

  - The test message is not found in recent logs.
  - The timestamp format does not match the expected RFC3339 format.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifyLoggingTimestamp:
>       severity_level: informational
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `severity_level` | `LogSeverityLevel` | Log severity level. Defaults to informational. | `'informational'` |

### VerifySyslogLogging

Verifies if syslog logging is enabled.

**Expected Results**

- Success: The test will pass if syslog logging is enabled.
- Failure: The test will fail if syslog logging is disabled.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.logging:
>   - VerifySyslogLogging:
> ```

### Input models

### LoggingQuery

Logging query model representing the logging details.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `regex_match` | `RegexString \| list[RegexString]` | Log regex pattern(s) to be searched in last log entries. | *\-* |
| `last_number_messages` | `Annotated[int, Field(ge=1, le=9999)] \| None` | Last number of messages to check in the logging buffers. Takes precedence over \`last\_number\_time\_units\`. | `None` |
| `last_number_time_units` | `Annotated[int, Field(ge=1, le=9999)] \| None` | Number of time units to look in the logging buffers. The actual duration is determined based on the selected \`time\_unit\` (e.g. 5 "days", 10 "minutes"). | `None` |
| `time_unit` | `Literal['days', 'hours', 'minutes', 'seconds']` | Unit of time to be used with \`last\_number\_time\_units\`. | `'days'` |
| `severity_level` | `LogSeverityLevel` | Log severity level. | `'informational'` |
| `fail_on_match` | `bool` | If \`True\`, the test fails if regex patterns are found. Otherwise, the test fails if patterns are not found instead. | `False` |

#### validate\_inputs

```
validate_inputs() -> Self
```

Validate the inputs provided to the LoggingQuery class.

Either `last_number_messages` or `last_number_time_units` must be provided, not both.
