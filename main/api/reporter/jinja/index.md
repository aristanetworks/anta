> [!WARNING]
>
> **Deprecated import**
>
> `ReportJinja` has been moved. Import it from `anta.reporter.jinja_reporter`. Direct import from `anta.reporter` will be removed in ANTA v2.0.0.

## ReportJinja

```
ReportJinja(template_path: Path)
```

Report builder based on a Jinja2 template.

### render

```
render(data: list[dict[str, Any]], *, trim_blocks: bool = True, lstrip_blocks: bool = True) -> str
```

Build a report based on a Jinja2 template.

Report is built based on a J2 template provided by user. Data structure sent to template is:

> [!NOTE]
>
> **Example**
>
> ```
> >>> print(ResultManager.json)
> [
>     {
>         name: ...,
>         test: ...,
>         result: ...,
>         messages: [...]
>         categories: ...,
>         description: ...,
>     }
> ]
> ```

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `data` | `list[dict[str, Any]]` | List of results from `ResultManager.results`. | *required* |
| `trim_blocks` | `bool` | enable trim\_blocks for J2 rendering. | `True` |
| `lstrip_blocks` | `bool` | enable lstrip\_blocks for J2 rendering. | `True` |

Returns:

| Type | Description |
| --- | --- |
| `str` | Rendered template |
