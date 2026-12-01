Markdown report generator for ANTA test results.

## STATUS\_MAP (module-attribute)

```
STATUS_MAP = {AntaTestStatus.SUCCESS: '✅&nbsp;Success', AntaTestStatus.FAILURE: '❌&nbsp;Failure', AntaTestStatus.ERROR: '❗&nbsp;Error', AntaTestStatus.SKIPPED: '⏭️&nbsp;Skipped', AntaTestStatus.UNSET: 'Unset'}
```

Mapping of `AntaTestStatus` to their string representation with icons and non-breaking spaces for Markdown.

## ANTAReport

```
ANTAReport(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `MDReportBase`

Generate the `# ANTA Report` section of the markdown report.

Set the proper TOC to the `toc` attribute depending if `extra_data` is provided.

### generate\_section

```
generate_section() -> None
```

Generate the `# ANTA Report` section of the markdown report.

## MDReportBase

```
MDReportBase(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `ABC`

Base class for all sections subclasses.

Every subclasses must implement the `generate_section` method that uses the `ResultManager` object to generate and write content to the provided markdown file.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mdfile` | `TextIO` | An open file object to write the markdown data into. | *required* |
| `results` | `ResultManager` | The ResultsManager instance containing all test results. | *required* |
| `extra_data` | `dict[str, Any] \| None` | Optional extra data dictionary. Can be used by subclasses to render additional data. | `None` |

### ICON (class-attribute, instance-attribute)

```
ICON: str = ''
```

Optional icon to prepend to the section header.

### format\_snake\_case\_to\_title\_case

```
format_snake_case_to_title_case(value: str) -> str
```

Format a snake\_case string to a Title Cased string with spaces, handling known network protocol or feature acronyms.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | A string value to be formatted. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `str` | The value formatted in Title Cased. |

> [!NOTE]
>
> **Example**
>
> - “hello\_world” becomes “Hello World”
> - “anta\_version” becomes “ANTA Version”

### format\_status

```
format_status(status: AntaTestStatus) -> str
```

Format result status with icon.

### format\_timedelta

```
format_timedelta(value: timedelta) -> str
```

Format a timedelta object into a human-readable string.

Handles positive timedelta values. Milliseconds are shown only if they are the sole component of a duration less than 1 second. Does not format “days”; 2 days will return 48 hours.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `timedelta` | The timedelta object to be formatted. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `str` | The timedelta object formatted to a human-readable string. |

### format\_value

```
format_value(value: Any) -> str
```

Format different types of values for display in the report.

Handles datetime, timedelta, lists, and other types by converting them to human-readable string representations.

Handles only positive timedelta values.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `Any` | A value of any type to be formatted. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `str` | The value formatted to a human-readable string. |

> [!NOTE]
>
> **Example**
>
> - datetime.now() becomes “YYYY-MM-DD HH:MM:SS.milliseconds”
> - timedelta(hours=1, minutes=5, seconds=30) becomes “1 hour, 5 minutes, 30 seconds”
> - \[“item1”, “item2”\] becomes “item1, item2”
> - 123 becomes “123”

### generate\_heading\_name

```
generate_heading_name() -> str
```

Generate a formatted heading name based on the class name.

Returns:

| Type | Description |
| --- | --- |
| `str` | Formatted header name. |

> [!NOTE]
>
> **Example**
>
> - `ANTAReport` will become `ANTA Report`.
> - `TestResultsSummary` will become `Test Results Summary`.

### generate\_rows

```
generate_rows() -> Generator[str, None, None]
```

Generate the rows of a markdown table for a specific report section.

Subclasses can implement this method to generate the content of the table rows.

### generate\_section (abstractmethod)

```
generate_section() -> None
```

Abstract method to generate a specific section of the markdown report.

Must be implemented by subclasses.

### generate\_table\_heading (staticmethod)

```
generate_table_heading(columns: list[str], align: str = ':-') -> list[str]
```

Generate a list with the table header and its alignment row.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `columns` | `list[str]` | List of column names to build the table header. | *required* |
| `align` | `str` | Markdown alignment string (e.g., ‘:-‘, ‘:-:’, ‘-:’). Defaults to left align. | `':-'` |

Returns:

| Type | Description |
| --- | --- |
| `list[str]` | A list with the table header and its alignment row. |

### safe\_markdown

```
safe_markdown(text: str | None) -> str
```

Escape markdown characters in the text to prevent markdown rendering issues.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text` | `str \| None` | The text to escape markdown characters from. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `str` | The text with escaped markdown characters. |

### write\_heading

```
write_heading(heading_level: int) -> None
```

Write a markdown heading to the markdown file.

The heading name used is the class name.

Handles adding the icon (if defined) and creating an explicit HTML anchor so TOC links work regardless of icons.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `heading_level` | `int` | The level of the heading (1-6). | *required* |

> [!NOTE]
>
> **Example**
>
> `## [icon] Test Results Summary <a id="test-results-summary"></a>`

### write\_table

```
write_table(table_heading: list[str], *, last_table: bool = False) -> None
```

Write a markdown table with a table heading and multiple rows to the markdown file.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `table_heading` | `list[str]` | List of strings to join for the table heading. | *required* |
| `last_table` | `bool` | Flag to determine if it’s the last table of the markdown file to avoid unnecessary new line. Defaults to False. | `False` |

## MDReportGenerator

Class responsible for generating a Markdown report based on the provided `ResultManager` object.

It aggregates different report sections, each represented by a subclass of `MDReportBase`, and sequentially generates their content into a markdown file.

This class provides two methods for generating the report:

- `generate`: Uses a single result manager instance to generate all sections defined in the `DEFAULT_SECTIONS` class variable list.
- `generate_sections`: A custom list of sections is provided. Each section uses its own dedicated result manager instance, allowing greater flexibility or isolation between section generations.

### generate (classmethod)

```
generate(results: ResultManager, md_filename: Path, extra_data: dict[str, Any] | None = None) -> None
```

Generate the sections of the markdown report defined in DEFAULT\_SECTIONS using a single result manager instance for all sections.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `results` | `ResultManager` | The ResultsManager instance containing all test results. | *required* |
| `md_filename` | `Path` | The path to the markdown file to write the report into. | *required* |
| `extra_data` | `dict[str, Any] \| None` | Optional extra data dictionary that can be used by the section generators to render additional data. | `None` |

### generate\_sections (classmethod)

```
generate_sections(sections: list[tuple[type[MDReportBase], ResultManager]], md_filename: Path, extra_data: dict[str, Any] | None = None) -> None
```

Generate the different sections of the markdown report provided in the sections argument with each section using its own result manager instance.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `sections` | `list[tuple[type[MDReportBase], ResultManager]]` | A list of tuples, where each tuple contains a subclass of `MDReportBase` and an instance of `ResultManager`. | *required* |
| `md_filename` | `Path` | The path to the markdown file to write the report into. | *required* |
| `extra_data` | `dict[str, Any] \| None` | Optional extra data dictionary that can be used by the section generators to render additional data. | `None` |

## RunOverview

```
RunOverview(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `MDReportBase`

Generate the `## Run Overview` section of the markdown report.

The `extra_data` dictionary containing the desired run information must be provided to the initializer to generate this section.

NOTE: If present, the `_report_options` key is ignored from the `extra_data` dictionary as it is used for other sections.

Configure the `section_data` attribute using `extra_data` if available.

### generate\_rows

```
generate_rows() -> Generator[str, None, None]
```

Generate the rows for the run overview table.

### generate\_section

```
generate_section() -> None
```

Generate the `## Run Overview` section of the markdown report.

## SummaryTotals

```
SummaryTotals(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `MDReportBase`

Generate the `### Summary Totals` section of the markdown report.

### generate\_rows

```
generate_rows() -> Generator[str, None, None]
```

Generate the rows of the summary totals table.

### generate\_section

```
generate_section() -> None
```

Generate the `### Summary Totals` section of the markdown report.

## SummaryTotalsDeviceUnderTest

```
SummaryTotalsDeviceUnderTest(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `MDReportBase`

Generate the `### Summary Totals Devices Under Tests` section of the markdown report.

### generate\_rows

```
generate_rows() -> Generator[str, None, None]
```

Generate the rows of the summary totals device under test table.

### generate\_section

```
generate_section() -> None
```

Generate the `### Summary Totals Devices Under Tests` section of the markdown report.

## SummaryTotalsPerCategory

```
SummaryTotalsPerCategory(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `MDReportBase`

Generate the `### Summary Totals Per Category` section of the markdown report.

### generate\_rows

```
generate_rows() -> Generator[str, None, None]
```

Generate the rows of the summary totals per category table.

### generate\_section

```
generate_section() -> None
```

Generate the `### Summary Totals Per Category` section of the markdown report.

## TestResults

```
TestResults(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `MDReportBase`

Generates the `## Test Results` section of the markdown report.

Configure the section behavior using `_report_options` from `extra_data` if available.

### generate\_atomic\_rows

```
generate_atomic_rows(result: TestResult) -> Generator[str, None, None]
```

Generate the rows for atomic results.

### generate\_rows

```
generate_rows() -> Generator[str, None, None]
```

Generate the rows of the all test results table.

### generate\_section

```
generate_section() -> None
```

Generate the `## Test Results` section of the markdown report.

## TestResultsSummary

```
TestResultsSummary(mdfile: TextIO, results: ResultManager, extra_data: dict[str, Any] | None = None)
```

Bases: `MDReportBase`

Generate the `## Test Results Summary` section of the markdown report.

### generate\_section

```
generate_section() -> None
```

Generate the `## Test Results Summary` section of the markdown report.
