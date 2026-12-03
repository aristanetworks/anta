ANTA provides a powerful Command-Line Interface (CLI) to perform a wide range of operations. This document provides a comprehensive overview of ANTA CLI usage and its commands.

ANTA can also be used as a Python library, allowing you to build your own tools based on it. Visit this [page](<../../advanced_usages/as-python-lib/index.md>) for more details.

> [!NOTE]
>
> **Security advisory workflows**
>
> For ANTA PSIRT usage, see the [ANTA PSIRT CLI](<../../security-advisory/usage/index.md>) documentation.

To start using the ANTA CLI, open your terminal and type `anta`.

### Invoking ANTA CLI

```
$ anta --help
Usage: anta [OPTIONS] COMMAND [ARGS]...

  Arista Network Test Automation (ANTA) CLI.

Options:
  --help                          Show this message and exit.
  --version                       Show the version and exit.
  --log-file FILE                 Send the logs to a file. If logging level is
                                  DEBUG, only INFO or higher will be sent to
                                  stdout.  [env var: ANTA_LOG_FILE]
  -l, --log-level [critical|error|warning|info|debug]
                                  ANTA logging level  [env var:
                                  ANTA_LOG_LEVEL; default: INFO]

Commands:
  check  Commands to validate configuration files.
  debug  Commands to execute EOS commands on remote devices.
  exec   Commands to execute various scripts on EOS devices.
  get    Commands to get information from or generate inventories.
  nrfu   Run ANTA tests on selected inventory devices.
  psirt  [PREVIEW] Run ANTA tests for Arista security advisories.
```

### ANTA environment variables

Certain parameters are required and can be either passed to the ANTA CLI or set as an environment variable (ENV VAR).

To pass the parameters via the CLI:

```
anta nrfu -u admin -p arista123 -i inventory.yaml -c tests.yaml
```

To set them as environment variables:

```
export ANTA_USERNAME=admin
export ANTA_PASSWORD=arista123
export ANTA_INVENTORY=inventory.yml
export ANTA_CATALOG=tests.yml
```

Then, run the CLI without options:

```
anta nrfu
```

> [!NOTE]
>
> All environment variables may not be needed for every command.
>
> Refer to `<command> --help` for a comprehensive list of environment variables.

Below are the environment variables usable with the `anta nrfu` command:

| Variable Name | Purpose | Required | Default |
| --- | --- | --- | --- |
| ANTA\_USERNAME | The username to use in the inventory to connect to devices. | Yes | \- |
| ANTA\_PASSWORD | The password to use in the inventory to connect to devices. | Yes | \- |
| ANTA\_INVENTORY | The path to the inventory file. | Yes | \- |
| ANTA\_CATALOG | The path to the catalog file. | Yes | \- |
| ANTA\_ENABLE\_PASSWORD | The optional enable password, when this variable is set, ANTA\_ENABLE or `--enable` is required. | No | \- |
| ANTA\_ENABLE | Whether it is necessary to go to enable mode on devices. | No | False |
| ANTA\_PROMPT | Prompt for passwords if they are not provided. | No | False |
| ANTA\_TIMEOUT | The global timeout value for eAPI command requests. See [Device Connection and Refresh](<../../usage-inventory-catalog/index.md#device-connection-and-refresh>) for the timeout stages during inventory refresh. | No | 30.0 |
| ANTA\_INSECURE | Whether or not to use insecure mode when connecting to the EOS devices HTTP API. | No | False |
| ANTA\_DISABLE\_CACHE | A variable to disable caching for all ANTA tests (enabled by default). | No | False |
| ANTA\_USE\_SESSION\_AUTH | Enable or disable session-based authentication globally. When set to `true`, forces session auth on for all capable devices. When set to `false`, forces it off. When unset, defers to the per-device inventory value. | No | \- |
| ANTA\_INVENTORY\_FORMAT | Format of the inventory file. `json` or `yaml`. | No | `yaml` |
| ANTA\_CATALOG\_FORMAT | Format of the catalog file. `json` or `yaml`. | No | `yaml` |
| ANTA\_TAGS | A list of tags to filter which tests to run on which devices. | No | \- |
| ANTA\_NRFU\_IGNORE\_STATUS | Exit code will always be 0. | No | False |
| ANTA\_NRFU\_IGNORE\_ERROR | Exit code will be 0 if no test failed or 4 if any test failed. | No | False |
| ANTA\_NRFU\_DRY\_RUN | Run `anta nrfu` command but stop before running the tests. | No | False |
| ANTA\_DISCONNECT\_INVENTORY | Disconnect inventory devices once the test run is complete. | No | True |
| ANTA\_LOG\_LEVEL | The ANTA logging level: `CRITICAL`, `ERROR`, `WARNING`, `INFO` or `DEBUG`. | No | `INFO` |
| ANTA\_LOG\_FILE | Send the logs to a file. | No | \- |

> [!NOTE]
>
> Caching can be disabled with the global parameter `--disable-cache`. For more details about how caching is implemented in ANTA, please refer to [Caching in ANTA](<../../advanced_usages/caching/index.md>).

### ANTA Exit Codes

ANTA CLI utilizes the following exit codes:

- `Exit code 0` - All tests passed successfully.
- `Exit code 1` - An internal error occurred while executing ANTA.
- `Exit code 2` - A usage error was raised.
- `Exit code 3` - Tests were run, but at least one test returned an error.
- `Exit code 4` - Tests were run, but at least one test returned a failure.

To ignore the test status, use `anta nrfu --ignore-status`, and the exit code will always be 0.

To ignore errors, use `anta nrfu --ignore-error`, and the exit code will be 0 if no test failed or 4 if any test failed.

### Shell Completion

You can enable shell completion for the ANTA CLI:

If you use ZSH shell, add the following line in your `~/.zshrc`:

```
eval "$(_ANTA_COMPLETE=zsh_source anta)" > /dev/null
```

With bash, add the following line in your `~/.bashrc`:

```
eval "$(_ANTA_COMPLETE=bash_source anta)" > /dev/null
```
