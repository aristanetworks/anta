CSV Report management for ANTA.

## ReportCsv

Build a CSV report.

### Headers (dataclass)

```
Headers(device: str = 'Device', test_name: str = 'Test Name', test_status: str = 'Test Status', messages: str = 'Message(s)', description: str = 'Test description', categories: str = 'Test category')
```

Headers for the CSV report.

### convert\_to\_list (classmethod)

```
convert_to_list(result: TestResult) -> list[str]
```

Convert a TestResult into a list of string for creating file content.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `result` | `TestResult` | A TestResult to convert into list. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `list[str]` | TestResult converted into a list. |

### generate (classmethod)

```
generate(results: ResultManager, csv_filename: Path) -> None
```

Build CSV flle with tests results.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `results` | `ResultManager` | A ResultManager instance. | *required* |
| `csv_filename` | `Path` | File path where to save CSV data. | *required* |

Raises:

| Type | Description |
| --- | --- |
| `OSError` | if any is raised while writing the CSV file. |

### split\_list\_to\_txt\_list (classmethod)

```
split_list_to_txt_list(usr_list: list[str], delimiter: str = ' - ') -> str
```

Split list to multi-lines string.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `usr_list` | `list[str]` | List of string to concatenate. | *required* |
| `delimiter` | `str` | A delimiter to use to start string. Defaults to None. | `' - '` |

Returns:

| Type | Description |
| --- | --- |
| `str` | Multi-lines string. |
