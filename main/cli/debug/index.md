The ANTA CLI includes a set of debugging tools, making it easier to build and test ANTA content. This functionality is accessed via the `debug` subcommand and offers the following options:

- Executing a command on a device from your inventory and retrieving the result.
- Running a templated command on a device from your inventory and retrieving the result.

These tools are especially helpful in building the tests, as they give a visual access to the output received from the eAPI. They also facilitate the extraction of output content for use in unit tests, as described in our [contribution guide](<../../contribution/index.md>).

> [!WARNING]
>
> The `debug` tools require a device from your inventory. Thus, you must use a valid [ANTA Inventory](<../../usage-inventory-catalog/index.md#device-inventory>).

### DEBUG command overview

```
$ anta debug --help
Usage: anta debug [OPTIONS] COMMAND [ARGS]...

  Commands to execute EOS commands on remote devices.

Options:
  --help  Show this message and exit.

Commands:
  run-cmd       Run arbitrary command to an ANTA device.
  run-template  Run arbitrary templated command to an ANTA device.
```

### Executing an EOS command

You can use the `run-cmd` entrypoint to run a command, which includes the following options:

#### Command overview

```
$ anta debug run-cmd --help
Usage: anta debug run-cmd [OPTIONS]

  Run arbitrary command to an ANTA device.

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
  --ofmt [json|text]              EOS eAPI format to use. can be text or json
  -v, --version [1|latest]        EOS eAPI version
  -r, --revision INTEGER          eAPI command revision
  -d, --device TEXT               Device from inventory to use  [required]
  -c, --command TEXT              Command to run  [required]
  --help                          Show this message and exit.
```

> [!TIP]
>
> `username`, `password`, `enable-password`, `enable`, `timeout` and `insecure` values are the same for all devices

#### Example

This example illustrates how to run the `show interfaces description` command with a `JSON` format (default):

```
anta debug run-cmd --command "show interfaces description" --device dc1-spine1
```

[![anta debug run command results](<../../imgs/anta_debug_run_cmd_dc1_spine1.svg>)](<../../imgs/anta_debug_run_cmd_dc1_spine1.svg>)

### Executing an EOS command using templates

The `run-template` entrypoint allows the user to provide an [`f-string`](<https://realpython.com/python-f-strings/#f-strings-a-new-and-improved-way-to-format-strings-in-python>) templated command. It is followed by a list of arguments (key-value pairs) that build a dictionary used as template parameters.

#### Command overview

```
$ anta debug run-template --help
Usage: anta debug run-template [OPTIONS] PARAMS...

  Run arbitrary templated command to an ANTA device.

  Takes a list of arguments (keys followed by a value) to build a dictionary
  used as template parameters.

  Example
  -------
      anta debug run-template -d leaf1a -t 'show vlan {vlan_id}' vlan_id 1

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
  --ofmt [json|text]              EOS eAPI format to use. can be text or json
  -v, --version [1|latest]        EOS eAPI version
  -r, --revision INTEGER          eAPI command revision
  -d, --device TEXT               Device from inventory to use  [required]
  -t, --template TEXT             Command template to run. E.g. 'show vlan
                                  {vlan_id}'  [required]
  --help                          Show this message and exit.
```

> `username`, `password`, `enable-password`, `enable`, `timeout` and `insecure` values are the same for all devices

#### Example

This example uses the `show vlan {vlan_id}` command in a `JSON` format:

```
anta debug run-template --template "show vlan {vlan_id}" vlan_id 1 --device dc1-leaf1a
```

[![anta debug run template results](<../../imgs/anta_debug_run_template_dc1_leaf1a.svg>)](<../../imgs/anta_debug_run_template_dc1_leaf1a.svg>)

#### Example of multiple arguments

> [!WARNING]
>
> If multiple arguments of the same key are provided, only the last argument value will be kept in the template parameters.

```
anta debug run-template --ofmt text --template "ping {dst} source {src}" dst 8.8.8.8 src Loopback0 --device dc1-spine1
```

[![anta debug ping template results](<../../imgs/anta_debug_ping_dc1_spine1.svg>)](<../../imgs/anta_debug_ping_dc1_spine1.svg>)

When a parameter is repeated, only its final value is used:

```
anta debug run-template --ofmt text --template "ping {dst} source {src}" dst 8.8.8.8 src Management0 dst 1.1.1.1 src Loopback0 --device dc1-spine1
```

[![anta debug ping template with repeated parameters](<../../imgs/anta_debug_ping_duplicate_params_dc1_spine1.svg>)](<../../imgs/anta_debug_ping_duplicate_params_dc1_spine1.svg>)
