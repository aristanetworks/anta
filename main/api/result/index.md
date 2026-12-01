## ResultManager

```
ResultManager()
```

Manager of ANTA Results.

The status of the class is initialized to “unset”

When adding a test with a status that is not `error`, the overall status is updated according to the following precedence: `failure` \> `success` \> `skipped`/`unset`.

| Current Status | Added test Status | Updated Status |
| --- | --- | --- |
| unset | Any | Any |
| skipped | unset, skipped | skipped |
| skipped | success | success |
| skipped | failure | failure |
| success | unset, skipped, success | success |
| success | failure | failure |
| failure | Any status except error | failure |

If the status of the added test is error, the status is untouched and the `error_status` attribute is set to True.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `results` | `list[TestResult]` |  |
| `dump` | `list[dict[str, Any]]` |  |
| `status` | `AntaTestStatus` | Status representing all the results. |
| `error_status` | `bool` | Will be `True` if a test returned an error. |
| `results_by_status` | `dict[AntaTestStatus, list[TestResult]]` |  |
| `dump` | `list[dict[str, Any]]` |  |
| `json` | `str` |  |
| `device_stats` | `dict[str, DeviceStats]` |  |
| `category_stats` | `dict[str, CategoryStats]` |  |
| `test_stats` | `dict[str, TestStats]` |  |

### category\_stats (property)

```
category_stats: dict[str, CategoryStats]
```

Get the category statistics.

### device\_stats (property)

```
device_stats: dict[str, DeviceStats]
```

Get the device statistics.

### dump (property)

```
dump: list[dict[str, Any]]
```

Get a list of dictionary of the results.

### json (property)

```
json: str
```

Get a JSON representation of the results.

### results (property, writable)

```
results: list[TestResult]
```

Get the list of TestResult.

### results\_by\_category (cached, property)

```
results_by_category: list[TestResult]
```

A cached property that returns the list of results sorted by categories.

### results\_by\_status (cached, property)

```
results_by_status: dict[AntaTestStatus, list[TestResult]]
```

A cached property that returns the results grouped by status.

### sorted\_category\_stats (property)

```
sorted_category_stats: dict[str, CategoryStats]
```

A property that returns the category\_stats dictionary sorted by key name.

### test\_stats (property)

```
test_stats: dict[str, TestStats]
```

Get the test statistics.

### add

```
add(result: TestResult) -> None
```

Add a result to the ResultManager instance.

The result is added to the internal list of results and the overall status of the ResultManager instance is updated based on the added test status.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `result` | `TestResult` | TestResult to add to the ResultManager instance. | *required* |

### filter

```
filter(hide: set[AntaTestStatus]) -> ResultManager
```

Get a filtered ResultManager based on test status.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `hide` | `set[AntaTestStatus]` | Set of AntaTestStatus enum members to select tests to hide based on their status. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `ResultManager` | A filtered `ResultManager`. |

### filter\_by\_devices (deprecated)

```
filter_by_devices(devices: set[str]) -> ResultManager
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated. This will be removed in ANTA v2.0.0.

Get a filtered ResultManager that only contains specific devices.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `devices` | `set[str]` | Set of device names to filter the results. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `ResultManager` | A filtered `ResultManager`. |

### filter\_by\_tests (deprecated)

```
filter_by_tests(tests: set[str]) -> ResultManager
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated. This will be removed in ANTA v2.0.0.

Get a filtered ResultManager that only contains specific tests.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tests` | `set[str]` | Set of test names to filter the results. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `ResultManager` | A filtered `ResultManager`. |

### get\_devices (deprecated)

```
get_devices() -> set[str]
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated. This will be removed in ANTA v2.0.0.

Get the set of all the device names.

Returns:

| Type | Description |
| --- | --- |
| `set[str]` | Set of device names. |

### get\_results

```
get_results(status: set[AntaTestStatus] | None = None, sort_by: list[str] | None = None) -> list[TestResult]
```

Get the results, optionally filtered by status and sorted by TestResult fields.

If no status is provided, all results are returned. The categories and messages lists are compared lexicographically; None values are treated as empty strings. Sorting by atomic\_results or any other unsupported field raises ValueError.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `status` | `set[AntaTestStatus] \| None` | Optional set of AntaTestStatus enum members to filter the results. | `None` |
| `sort_by` | `list[str] \| None` | Optional list of fields to sort the results: name, test, categories, description, result, messages, custom\_field. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `list[TestResult]` | List of results. |

### get\_status

```
get_status(*, ignore_error: bool = False) -> str
```

Return the current status including error\_status if ignore\_error is False.

### get\_tests (deprecated)

```
get_tests() -> set[str]
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated. This will be removed in ANTA v2.0.0.

Get the set of all the test names.

Returns:

| Type | Description |
| --- | --- |
| `set[str]` | Set of test names. |

### get\_total\_results

```
get_total_results(status: set[AntaTestStatus] | None = None) -> int
```

Get the total number of results, optionally filtered by status.

If no status is provided, the total number of results is returned.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `status` | `set[AntaTestStatus] \| None` | Optional set of AntaTestStatus enum members to filter the results. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `int` | Total number of results. |

### merge\_results (classmethod)

```
merge_results(results_managers: list[ResultManager]) -> ResultManager
```

Merge multiple ResultManager instances.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `results_managers` | `list[ResultManager]` | A list of ResultManager instances to merge. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `ResultManager` | A new ResultManager instance containing the results of all the input ResultManagers. |

### reset

```
reset() -> None
```

Create or reset the attributes of the ResultManager instance.

### sort

```
sort(sort_by: list[str]) -> ResultManager
```

Sort the ResultManager results based on TestResult fields.

The categories and messages lists are compared lexicographically; None values are treated as empty strings. Sorting by atomic\_results or any other unsupported field raises ValueError.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `sort_by` | `list[str]` | List of fields to sort the results: name, test, categories, description, result, messages, custom\_field. | *required* |

## AntaTestStatus

Bases: `StrEnum`

Test status Enum for the TestResult.

## TestResult

Bases: `BaseTestResult`

Describe the result of a test from a single device.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `name` | `str` | Name of the device on which the test was run. |
| `test` | `str` | Name of the AntaTest subclass. |
| `categories` | `list[str]` | List of categories the TestResult belongs to. Defaults to the AntaTest subclass categories. |
| `description` | `str` | Description of the TestResult. Defaults to the AntaTest subclass description. |
| `result` | `AntaTestStatus` | Result of the test. |
| `messages` | `list[str]` | Messages reported by the test. |
| `atomic_results` | `list[AtomicTestResult]` | A list of AtomicTestResult instances which can be used to store atomic results during the test execution. These are used to generate a detailed breakdown in the final report, supplementing the global TestResult. |
| `custom_field` | `str \| None` | Custom field to store a string for flexibility in integrating with ANTA. |

### add

```
add(description: str, status: AntaTestStatus = UNSET, messages: list[str] | None = None) -> AtomicTestResult
```

Create and add a new AtomicTestResult to this TestResult instance.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `description` | `str` | Description of the AtomicTestResult. | *required* |
| `status` | `AntaTestStatus` | Status of the AtomicTestResult. | `UNSET` |
| `messages` | `list[str] \| None` | Optional list of messages when initializing the AtomicTestResult. | `None` |
