ANTA provides a set of commands for performing NRFU tests on devices. These commands are under the `anta nrfu` namespace and offer multiple output format options:

- [Text report](<#performing-nrfu-with-text-rendering>)
- [Table report](<#performing-nrfu-with-table-rendering>)
- [JSON report](<#performing-nrfu-with-json-rendering>)
- [Custom template report](<#performing-nrfu-with-custom-reports>)
- [CSV report](<#performing-nrfu-and-saving-results-in-a-csv-file>)
- [Markdown report](<#performing-nrfu-and-saving-results-in-a-markdown-file>)

See [ANTA Test Reports](<../../reports/anta/index.md>) for help choosing a format and for the corresponding Python reporter APIs.

### NRFU Command overview

```
$ anta nrfu --help
Usage: anta nrfu [OPTIONS] [COMMAND] [ARGS]...

  Run ANTA tests on selected inventory devices.

Options:
  -u, --username TEXT             Username to connect to EOS  [env var:
                                  ANTA_USERNAME; required]
  -p, --password TEXT             Password to connect to EOS that must be
                                  provided. It can be prompted using '--
                                  prompt' option.  [env var: ANTA_PASSWORD]
  --enable-password TEXT          Password to access EOS Privileged EXEC mode.
                                  It can be prompted using '--prompt' option.
                                  Requires '--enable' option.  [env var:
                                  ANTA_ENABLE_PASSWORD]
  --enable                        Some commands may require EOS Privileged
                                  EXEC mode. This option tries to access this
                                  mode before sending a command to the device.
                                  [env var: ANTA_ENABLE]
  -P, --prompt                    Prompt for passwords if they are not
                                  provided.  [env var: ANTA_PROMPT]
  --timeout FLOAT                 Global API timeout. This value will be used
                                  for all devices.  [env var: ANTA_TIMEOUT;
                                  default: 30.0]
  --insecure                      Disable SSH Host Key validation.  [env var:
                                  ANTA_INSECURE]
  --disable-cache                 Disable cache globally.  [env var:
                                  ANTA_DISABLE_CACHE]
  --use-session-auth / --no-session-auth
                                  Enable or explicitly disable eAPI session
                                  authentication globally. When unset, per-
                                  device inventory values apply.  [env var:
                                  ANTA_USE_SESSION_AUTH]
  -i, --inventory FILE            Path to the inventory YAML file.  [env var:
                                  ANTA_INVENTORY; required]
  --inventory-format [yaml|json]  Format of the inventory file, either 'yaml'
                                  or 'json'  [env var: ANTA_INVENTORY_FORMAT]
  --tags TEXT                     List of tags using comma as separator:
                                  tag1,tag2,tag3.  [env var: ANTA_TAGS]
  -c, --catalog FILE              Path to the test catalog file  [env var:
                                  ANTA_CATALOG; required]
  --catalog-format [yaml|json]    Format of the catalog file, either 'yaml' or
                                  'json'  [env var: ANTA_CATALOG_FORMAT]
  -d, --device TEXT               Run tests on a specific device. Can be
                                  provided multiple times.
  -t, --test TEXT                 Run a specific test. Can be provided
                                  multiple times.
  --ignore-status                 Exit code will always be 0.  [env var:
                                  ANTA_NRFU_IGNORE_STATUS]
  --ignore-error                  Ignore test errors when determining the exit
                                  code.  [env var: ANTA_NRFU_IGNORE_ERROR]
  --hide [success|failure|error|skipped]
                                  Hide results by type: success / failure /
                                  error / skipped.
  --dry-run                       Run anta nrfu command but stop before
                                  starting to execute the tests. Considers all
                                  devices as connected.  [env var:
                                  ANTA_NRFU_DRY_RUN]
  --disconnect / --no-disconnect  Disconnect inventory devices once the test
                                  run is complete.  [env var:
                                  ANTA_DISCONNECT_INVENTORY; default:
                                  disconnect]
  --help                          Show this message and exit.

Commands:
  csv         ANTA command to check network state with CSV report.
  json        ANTA command to check network state with JSON results.
  md-report   ANTA command to check network state with Markdown report.
  table       ANTA command to check network state with table results.
  text        ANTA command to check network state with text results.
  tpl-report  ANTA command to check network state with templated report.
```

> `username`, `password`, `enable-password`, `enable`, `timeout` and `insecure` values are the same for all devices

All commands under the `anta nrfu` namespace require a catalog yaml file specified with the `--catalog` option and a device inventory file specified with the `--inventory` option.

> [!TIP]
>
> Issuing the command `anta nrfu` will run `anta nrfu table` without any option.

#### Tag management

The `--tags` option can be used to target specific devices in your inventory and run only tests configured with this specific tags from your catalog. Refer to the [dedicated page](<../tag-management/index.md>) for more information.

#### Device and test filtering

Options `--device` and `--test` can be used to target one or multiple devices and/or tests to run in your environment. The options can be repeated. Example: `anta nrfu --device leaf1a --device leaf1b --test VerifyUptime --test VerifyReloadCause`.

#### Hide results

Option `--hide` can be used to hide test results in the output or report file based on their status. The option can be repeated. Example: `anta nrfu --hide error --hide skipped`.

### Performing NRFU with text rendering

The `text` subcommand provides a straightforward text report for each test executed on all devices in your inventory.

#### Command overview

```
$ anta nrfu text --help
Usage: anta nrfu text [OPTIONS]

  ANTA command to check network state with text results.

Options:
  -x, --expand  Flag to indicate if atomic results should be shown.  [env var:
                ANTA_NRFU_TEXT_EXPAND]
  --help        Show this message and exit.
```

#### Example

```
anta nrfu --device dc1-leaf1a text
```

[![anta nrfu text results](<../../imgs/anta_nrfu_device_dc1leaf1a_text.svg>)](<../../imgs/anta_nrfu_device_dc1leaf1a_text.svg>)

### Performing NRFU with table rendering

The `table` command under the `anta nrfu` namespace offers a clear and organized table view of the test results, suitable for filtering. It also has its own set of options for better control over the output.

#### Command overview

```
$ anta nrfu table --help
Usage: anta nrfu table [OPTIONS]

  ANTA command to check network state with table results.

Options:
  --group-by [device|test]        Group result by test or device.
  --sort-by [name|test|categories|description|result|messages]
                                  Sort test results.
  -x, --expand                    Flag to indicate if atomic results should be
                                  shown.  [env var: ANTA_NRFU_TABLE_EXPAND]
  --help                          Show this message and exit.
```

The `--group-by` option shows a summarized view of the test results per host or per test.

#### Examples

```
anta nrfu --tags leaf table
```

[![anta nrfu table results](<../../imgs/anta_nrfu_tags_leaf_table.svg>)](<../../imgs/anta_nrfu_tags_leaf_table.svg>)

For larger setups, you can also group the results by host or test to get a summarized view:

```
anta nrfu table --group-by device
```

[![anta nrfu table grouped by device](<../../imgs/anta_nrfu_table_groupby_device.svg>)](<../../imgs/anta_nrfu_table_groupby_device.svg>)

```
anta nrfu table --group-by test
```

[![anta nrfu table grouped by test](<../../imgs/anta_nrfu_table_groupby_test.svg>)](<../../imgs/anta_nrfu_table_groupby_test.svg>)

To get more specific information, it is possible to filter on a single device or a single test:

```
anta nrfu --device dc1-spine1 table
```

[![anta nrfu table filtered by device](<../../imgs/anta_nrfu_device_dc1spine1_table.svg>)](<../../imgs/anta_nrfu_device_dc1spine1_table.svg>)

```
anta nrfu --test VerifyZeroTouch table
```

[![anta nrfu table filtered by test](<../../imgs/anta_nrfu_test_VerifyZeroTouch_table.svg>)](<../../imgs/anta_nrfu_test_VerifyZeroTouch_table.svg>)

### Performing NRFU with JSON rendering

The JSON rendering command in NRFU testing will generate an output of all test results in JSON format.

#### Command overview

```
$ anta nrfu json --help
Usage: anta nrfu json [OPTIONS]

  ANTA command to check network state with JSON results.

  If no `--output` is specified, the output is printed to stdout.

Options:
  -o, --output FILE  Path to save report as a JSON file  [env var:
                     ANTA_NRFU_JSON_OUTPUT]
  --help             Show this message and exit.
```

The `--output` option allows you to save the JSON report as a file. If specified, no output will be displayed in the terminal. This is useful for further processing or integration with other tools.

#### Example

```
anta nrfu --tags leaf json
```

[![anta nrfu json results](<../../imgs/anta_nrfu_tags_leaf_json.svg>)](<../../imgs/anta_nrfu_tags_leaf_json.svg>)

### Performing NRFU and saving results in a CSV file

The `csv` command in NRFU testing is useful for generating a CSV file with all tests result. This file can be easily analyzed and filtered by operator for reporting purposes.

#### Command overview

```
$ anta nrfu csv --help
Usage: anta nrfu csv [OPTIONS]

  ANTA command to check network state with CSV report.

Options:
  --csv-output FILE  Path to save report as a CSV file  [env var:
                     ANTA_NRFU_CSV_CSV_OUTPUT; required]
  --help             Show this message and exit.
```

#### Example

```
anta nrfu --tags leaf csv --csv-output nrfu.csv
```

[![anta nrfu csv results](<../../imgs/anta_nrfu_tags_leaf_csv_csvoutput_nrfucsv.svg>)](<../../imgs/anta_nrfu_tags_leaf_csv_csvoutput_nrfucsv.svg>)

### Performing NRFU and saving results in a Markdown file

The `md-report` command in NRFU testing generates a comprehensive Markdown report containing various sections, including detailed statistics for devices and test categories.

#### Command overview

```
$ anta nrfu md-report --help
Usage: anta nrfu md-report [OPTIONS]

  ANTA command to check network state with Markdown report.

Options:
  --md-output FILE  Path to save the report as a Markdown file  [env var:
                    ANTA_NRFU_MD_REPORT_MD_OUTPUT; required]
  -x, --expand      Flag to indicate if atomic results should be shown.  [env
                    var: ANTA_NRFU_MD_REPORT_EXPAND]
  --help            Show this message and exit.
```

#### Example

```
anta nrfu --tags leaf md-report --md-output nrfu.md
```

[![anta nrfu md-report results](<../../imgs/anta_nrfu_tags_leaf_mdreport_mdoutput_nrfumd.svg>)](<../../imgs/anta_nrfu_tags_leaf_mdreport_mdoutput_nrfumd.svg>)

### Performing NRFU with custom reports

ANTA offers a CLI option for creating custom reports. This leverages the Jinja2 template system, allowing you to tailor reports to your specific needs.

#### Command overview

```
$ anta nrfu tpl-report --help
Usage: anta nrfu tpl-report [OPTIONS]

  ANTA command to check network state with templated report.

Options:
  -tpl, --template FILE  Path to the template to use for the report  [env var:
                         ANTA_NRFU_TPL_REPORT_TEMPLATE; required]
  -o, --output FILE      Path to save report as a file  [env var:
                         ANTA_NRFU_TPL_REPORT_OUTPUT]
  --help                 Show this message and exit.
```

The `--template` option is used to specify the Jinja2 template file for generating the custom report.

The `--output` option allows you to choose the path where the final report will be saved.

#### Example

```
anta nrfu --tags leaf tpl-report --template ./custom_template.j2
```

[![anta nrfu custom report results](<../../imgs/anta_nrfu_tags_leaf_tplreport_template__custom_templatej2.svg>)](<../../imgs/anta_nrfu_tags_leaf_tplreport_template__custom_templatej2.svg>)

The template `./custom_template.j2` is a simple Jinja2 template:

```
{% for d in data %}
* {{ d.test }} is [{{ "green" if d.result == "success" else "red" }}]{{ d.result | upper }}[/] for {{ d.name }}
{% endfor %}
```

The Jinja2 template has access to all `TestResult` elements and their values, as described in this [documentation](<../../api/result/index.md#anta.result_manager.models.TestResult> "            TestResult").

You can also save the report result to a file using the `--output` option:

```
anta nrfu --tags leaf tpl-report --template ./custom_template.j2 --output nrfu-tpl-report.txt
```

An excerpt of the resulting file might look like this:

```
cat nrfu-tpl-report.txt
* VerifyMlagInterfaces is [red]FAILURE[/] for dc1-leaf1a
* VerifyEOSVersion is [green]SUCCESS[/] for dc1-leaf1a
* VerifyMlagConfigSanity is [green]SUCCESS[/] for dc1-leaf1a
* VerifyUptime is [green]SUCCESS[/] for dc1-leaf1a
... 44 results omitted ...
```

### Dry-run mode

It is possible to run `anta nrfu --dry-run` to execute ANTA up to the point where it should communicate with the network to execute the tests. When using `--dry-run`, all inventory devices are assumed to be online. This can be useful to check how many tests would be run using the catalog and inventory.

[![anta nrfu dry-run results](<../../imgs/anta_nrfu_dryrun.svg>)](<../../imgs/anta_nrfu_dryrun.svg>)
