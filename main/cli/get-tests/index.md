### `anta get tests`

`anta get tests` helps you discover tests and render catalog examples from their documentation. The default, broad `anta.tests` discovery omits security advisory tests because they are normally selected from the built-in catalog with [`anta psirt`](<../../security-advisory/usage/index.md>). To inspect their catalog examples explicitly, use `--module anta.tests.advisories`.

#### Command overview

```
$ anta get tests --help
Usage: anta get tests [OPTIONS]

  Show ANTA tests with catalog examples retrieved from their documentation.

Options:
  --module TEXT  Filter tests by module name.  [default: anta.tests]
  --test TEXT    Filter by specific test name. If module is specified,
                 searches only within that module.
  --short        Display test names without their inputs.
  --count        Print only the number of tests found.
  --help         Show this message and exit.
```

> [!TIP]
>
> By default, `anta get tests` retrieves every non-advisory test available in ANTA. Security advisory tests are rendered only when the requested module is `anta.tests.advisories` or one of its submodules.

#### Examples

##### Default usage

```
anta get tests
```

[![anta get tests default output](<../../imgs/anta_get_tests.svg>)](<../../imgs/anta_get_tests.svg>)

##### Filtering using `--module`

To retrieve all the tests from `anta.tests.stun`:

```
anta get tests --module anta.tests.stun
```

[![anta get tests filtered by module](<../../imgs/anta_get_tests_module_antatestsstun.svg>)](<../../imgs/anta_get_tests_module_antatestsstun.svg>)

##### Filtering using `--test`

```
anta get tests --test VerifyTacacsSourceIntf
```

[![anta get tests filtered by exact test name](<../../imgs/anta_get_tests_test_VerifyTacacsSourceIntf.svg>)](<../../imgs/anta_get_tests_test_VerifyTacacsSourceIntf.svg>)

> [!TIP]
>
> You can filter tests by providing a prefix - ANTA will return all tests that start with your specified string.

```
anta get tests --test VerifyTacacs
```

[![anta get tests filtered by test-name prefix](<../../imgs/anta_get_tests_test_VerifyTacacs.svg>)](<../../imgs/anta_get_tests_test_VerifyTacacs.svg>)

##### Count the tests

```
anta get tests --count
```

[![anta get tests count](<../../imgs/anta_get_tests_count.svg>)](<../../imgs/anta_get_tests_count.svg>)

### `anta get commands`

`anta get commands` returns the EOS commands used by the targeted tests. Unlike `anta get tests`, this command includes security advisory tests so operators can identify every EOS command ANTA may execute.

Within each test, identical command or template text is displayed once in its original order, even when the entries use different eAPI versions, revisions, or output formats. This only affects the displayed list; internal command entries remain unchanged. Each test retains its own command list in the output. The `--unique` flag still lists unique command text across all selected tests.

#### Command overview

```
$ anta get commands --help
Usage: anta get commands [OPTIONS]

  Print all EOS commands used by the selected ANTA tests.

  It can be filtered by module, test or using a catalog. If no filter is
  given, all built-in ANTA tests commands are retrieved.

Options:
  --module TEXT                 Filter commands by module name.  [default:
                                anta.tests]
  --test TEXT                   Filter by specific test name. If module is
                                specified, searches only within that module.
  -c, --catalog FILE            Path to the test catalog file  [env var:
                                ANTA_CATALOG]
  --catalog-format [yaml|json]  Format of the catalog file, either 'yaml' or
                                'json'  [env var: ANTA_CATALOG_FORMAT]
  --unique                      Print only the unique commands.
  --help                        Show this message and exit.
```

> [!TIP]
>
> By default, `anta get commands` retrieves commands from all built-in tests, including security advisory tests. Use `--module anta.tests.advisories` to show only advisory commands.

#### Examples

##### Default usage

```
anta get commands
```

[![anta get commands default output](<../../imgs/anta_get_commands.svg>)](<../../imgs/anta_get_commands.svg>)

##### Filtering using `--module`

To retrieve all the commands from the tests in `anta.tests.stun`:

```
anta get commands --module anta.tests.stun
```

[![anta get commands filtered by module](<../../imgs/anta_get_commands_module_antatestsstun.svg>)](<../../imgs/anta_get_commands_module_antatestsstun.svg>)

##### Filtering using `--test`

```
anta get commands --test VerifyBGPExchangedRoutes
```

[![anta get commands filtered by exact test name](<../../imgs/anta_get_commands_test_VerifyBGPExchangedRoutes.svg>)](<../../imgs/anta_get_commands_test_VerifyBGPExchangedRoutes.svg>)

> [!TIP]
>
> You can filter tests by providing a prefix - ANTA will return all tests that start with your specified string.

```
anta get commands --test VerifyTacacs
```

[![anta get commands filtered by test-name prefix](<../../imgs/anta_get_commands_test_VerifyTacacs.svg>)](<../../imgs/anta_get_commands_test_VerifyTacacs.svg>)

##### Filtering using `--catalog`

To retrieve all the commands from the tests in the [Getting Started catalog](<../../getting-started/index.md#test-catalog>):

```
anta get commands --catalog docs/snippets/getting-started/catalog.yml
```

[![anta get commands from a catalog](<../../imgs/anta_get_commands_catalog_docs_snippets_gettingstarted_catalogyml.svg>)](<../../imgs/anta_get_commands_catalog_docs_snippets_gettingstarted_catalogyml.svg>)

##### Output using `--unique`

Using the `--unique` flag will output only the list of unique commands that will be run which can be useful to configure a AAA system.

For instance, with the previous catalog:

```
anta get commands --catalog docs/snippets/getting-started/catalog.yml --unique
```

[![anta get unique commands from a catalog](<../../imgs/anta_get_commands_catalog_docs_snippets_gettingstarted_catalogyml_unique.svg>)](<../../imgs/anta_get_commands_catalog_docs_snippets_gettingstarted_catalogyml_unique.svg>)
