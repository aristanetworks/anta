> [!WARNING]
>
> **Deprecated import**
>
> `ReportTable` has been moved. Import it from `anta.reporter.table_reporter`. Direct import from `anta.reporter` will be removed in ANTA v2.0.0.

## ReportTable

```
ReportTable()
```

Create a `rich.Table` instance based on an `anta.result_manager.ResultManager` instance.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `title` |  | Title used when creating the `rich.Table` instance. See `ReportTable.Title` for the default values. |
| `columns` |  | Column names used when creating the `rich.Table` instance. See `ReportTable.Columns` for the default values. |

### Columns (dataclass)

```
Columns(device: str = 'Device', test: str = 'Test', category: str = 'Category', status: str = 'Status', messages: str = 'Message(s)', description: str = 'Description', number_of_success: str = '# of success', number_of_failure: str = '# of failure', number_of_skipped: str = '# of skipped', number_of_errors: str = '# of errors', failed_devices: str = 'List of devices with failed or errored tests', failed_tests: str = 'List of failed or errored tests')
```

Column names for the table report.

### Title (dataclass)

```
Title(all: str = 'All tests results', tests: str = 'Summary per test', device: str = 'Summary per device')
```

Titles for the table report.

### generate

```
generate(manager: ResultManager) -> Table
```

Create a table report with all tests.

Attributes used to build the table are:

```
Table title: `title.all`
Table columns:
    - `columns.category`
    - `columns.device`
    - `columns.test`
    - `columns.description`
    - `columns.status`
    - `columns.messages`
```

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manager` | `ResultManager` | A ResultManager instance. | *required* |

Returns:

| Type | Description |
| --- | --- |
| ``    A fully populated rich `Table`.`` |  |

### generate\_expanded

```
generate_expanded(manager: ResultManager) -> Table
```

Create a table report with all tests, expanded atomic results, test descriptions.

Attributes used to build the table are:

```
Table title: `title.all`
Table columns:
    - `columns.category`
    - `columns.device`
    - `columns.test`
    - `columns.description`
    - `columns.status`
    - `columns.messages`
```

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manager` | `ResultManager` | A ResultManager instance. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Table` | A fully populated rich `Table`. |

### generate\_summary\_by\_device

```
generate_summary_by_device(manager: ResultManager, *, devices: set[str] | None = None) -> Table
```

Create a table report with results aggregated per device.

Attributes used to build the table are:

```
Table title: `title.device`
Table columns:
    - `columns.device`
    - `columns.number_of_success`
    - `columns.number_of_skipped`
    - `columns.number_of_failure`
    - `columns.number_of_errors`
    - `columns.failed_tests`
```

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manager` | `ResultManager` | A ResultManager instance. | *required* |
| `devices` | `set[str] \| None` | List of device names to include. None to select all devices. | `None` |

Returns:

| Type | Description |
| --- | --- |
| ``    A fully populated rich `Table`.`` |  |

### generate\_summary\_by\_test

```
generate_summary_by_test(manager: ResultManager, *, tests: set[str] | None = None) -> Table
```

Create a table report with results aggregated per test.

Attributes used to build the table are:

```
Table title: `title.tests`
Table columns:
    - `columns.test`
    - `columns.number_of_success`
    - `columns.number_of_skipped`
    - `columns.number_of_failure`
    - `columns.number_of_errors`
    - `columns.failed_devices`
```

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manager` | `ResultManager` | A ResultManager instance. | *required* |
| `tests` | `set[str] \| None` | List of test names to include. None to select all tests. | `None` |

Returns:

| Type | Description |
| --- | --- |
| ``    A fully populated rich `Table`.`` |  |

### report\_all (deprecated)

```
report_all(manager: ResultManager, title: str = 'All tests results') -> Table
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated, use `generate` instead. This will be removed in ANTA v2.0.0.

Create a table report with all tests for one or all devices.

Create table with full output: Device | Test Name | Test Status | Message(s) | Test description | Test category

> [!WARNING]
>
> **Warnings**
>
> - This method sets the `report.title.all` value which impacts future calls to generate\_\* methods.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manager` | `ResultManager` | A ResultManager instance. | *required* |
| `title` | `str` | Title for the report. Defaults to ‘All tests results’. | `'All tests results'` |

Returns:

| Type | Description |
| --- | --- |
| `Table` | A fully populated rich `Table`. |

### report\_summary\_devices (deprecated)

```
report_summary_devices(manager: ResultManager, devices: list[str] | None = None, title: str = 'Summary per device') -> Table
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated, use `generate_summary_by_device` instead. This will be removed in ANTA v2.0.0.

Create a table report with result aggregated per device.

Create table with full output: Device | \# of success | \# of skipped | \# of failure | \# of errors | List of failed or error test cases

> [!WARNING]
>
> **Warnings**
>
> - This method sets the `report.title.device` value which impacts future calls to generate\_\* methods.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manager` | `ResultManager` | A ResultManager instance. | *required* |
| `devices` | `list[str] \| None` | List of device names to include. None to select all devices. | `None` |
| `title` | `str` | Title of the report. | `'Summary per device'` |

Returns:

| Type | Description |
| --- | --- |
| `Table` | A fully populated rich `Table`. |

### report\_summary\_tests (deprecated)

```
report_summary_tests(manager: ResultManager, tests: list[str] | None = None, title: str = 'Summary per test') -> Table
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated, use `generate_summary_by_test` instead. This will be removed in ANTA v2.0.0.

Create a table report with result aggregated per test.

Create table with full output: Test Name | \# of success | \# of skipped | \# of failure | \# of errors | List of failed or error nodes

> [!WARNING]
>
> **Warnings**
>
> - This method sets the `report.title.tests` value which impacts future calls to generate\_\* methods.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manager` | `ResultManager` | A ResultManager instance. | *required* |
| `tests` | `list[str] \| None` | List of test names to include. None to select all tests. | `None` |
| `title` | `str` | Title of the report. | `'Summary per test'` |

Returns:

| Type | Description |
| --- | --- |
| `Table` | A fully populated rich `Table`. |
