## AntaInventory

Bases: `dict[str, AntaDevice]`

Inventory abstraction for ANTA framework.

### devices (property)

```
devices: list[AntaDevice]
```

List of AntaDevice in this inventory.

### max\_potential\_connections (property)

```
max_potential_connections: int | None
```

Max potential connections of this inventory.

### add\_device

```
add_device(device: AntaDevice) -> None
```

Add a device to final inventory.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `device` | `AntaDevice` | Device object to be added. | *required* |

### connect\_inventory (async)

```
connect_inventory() -> None
```

Run `refresh()` coroutines for all AntaDevice objects in this inventory.

### disconnect\_inventory (async)

```
disconnect_inventory() -> None
```

Run `disconnect()` coroutines for all AntaDevice objects in this inventory.

### dump

```
dump() -> AntaInventoryInput
```

Dump the AntaInventory to an AntaInventoryInput.

Each hosts is dumped individually.

### get\_inventory

```
get_inventory(*, established_only: bool = False, tags: set[str] | None = None, devices: set[str] | None = None) -> AntaInventory
```

Return a filtered inventory.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `established_only` | `bool` | Whether or not to include only established devices. | `False` |
| `tags` | `set[str] \| None` | Tags to filter devices. | `None` |
| `devices` | `set[str] \| None` | Names to filter devices. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `AntaInventory` | An inventory with filtered AntaDevice objects. |

### is\_base\_class

```
is_base_class(device: AntaDevice) -> TypeIs[AntaDevice]
```

Check the type of device, return True if the device is an AntaDevice.

### parse (staticmethod)

```
parse(filename: str | Path, username: str, password: str, enable_password: str | None = None, timeout: float | None = None, file_format: Literal['yaml', 'json'] = 'yaml', *, enable: bool = False, insecure: bool = False, disable_cache: bool = False, use_session_auth: bool | None = None) -> AntaInventory
```

Create an AntaInventory instance from an inventory file.

The inventory devices are AsyncEOSDevice instances.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `filename` | `str \| Path` | Path to device inventory YAML file. | *required* |
| `username` | `str` | Username to use to connect to devices. | *required* |
| `password` | `str` | Password to use to connect to devices. | *required* |
| `enable_password` | `str \| None` | Enable password to use if required. | `None` |
| `timeout` | `float \| None` | Global timeout value in seconds for outgoing eAPI calls. None means no timeout. | `None` |
| `file_format` | `Literal['yaml', 'json']` | Whether the inventory file is in JSON or YAML. | `'yaml'` |
| `enable` | `bool` | Whether or not the commands need to be run in enable mode towards the devices. | `False` |
| `insecure` | `bool` | Disable SSH Host Key validation. | `False` |
| `disable_cache` | `bool` | Disable cache globally. | `False` |
| `use_session_auth` | `bool \| None` | Session authentication override. `True` forces session auth on for all devices, `False` (`--no-session-auth`) forces it off regardless of inventory settings, `None` (unset) defers to the per-device inventory value. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `InventoryRootKeyError` | Root key of inventory is missing. |
| `InventoryIncorrectSchemaError` | Inventory file is not following AntaInventory Schema. |

## AntaInventoryInput

Bases: `BaseModel`

Device inventory input model.

### to\_json

```
to_json() -> str
```

Return a JSON representation string of this model.

Returns:

| Type | Description |
| --- | --- |
| `    The JSON representation string of this model.` |  |

### yaml

```
yaml() -> str
```

Return a YAML representation string of this model.

Returns:

| Type | Description |
| --- | --- |
| `str` | The YAML representation string of this model. |

## AntaInventoryHost

Bases: `AntaInventoryBaseModel`

Host entry of AntaInventoryInput.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `host` | `Hostname \| IPvAnyAddress` | IP Address or FQDN of the device. |
| `port` | `Port \| None` | Custom eAPI port to use. |
| `name` | `str \| None` | Custom name of the device. |
| `tags` | `set[str]` | Tags of the device. |
| `disable_cache` | `bool` | Disable cache for this device. |
| `use_session_auth` | `bool` | Use session based authentication for this device if supported. |
| `ssl_params` | `SSLParameters \| None` | SSL parameters for this device. |

## AntaInventoryNetwork

Bases: `AntaInventoryBaseModel`

Network entry of AntaInventoryInput.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `network` | `IPvAnyNetwork` | Subnet to use for scanning. |
| `tags` | `set[str]` | Tags of the devices in this network. |
| `disable_cache` | `bool` | Disable cache for all devices in this network. |
| `use_session_auth` | `bool` | Use session based authentication for all devices if supported in this network. |
| `ssl_params` | `SSLParameters \| None` | SSL parameters for all devices in this network. |

## AntaInventoryRange

Bases: `AntaInventoryBaseModel`

IP Range entry of AntaInventoryInput.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `start` | `IPvAnyAddress` | IPv4 or IPv6 address for the beginning of the range. |
| `stop` | `IPvAnyAddress` | IPv4 or IPv6 address for the end of the range. |
| `tags` | `set[str]` | Tags of the devices in this IP range. |
| `disable_cache` | `bool` | Disable cache for all devices in this IP range. |
| `use_session_auth` | `bool` | Use session based authentication for all devices if supported in this IP range. |
| `ssl_params` | `SSLParameters \| None` | SSL parameters for all devices in this IP range. |

## exceptions

Manage Exception in Inventory module.

### InventoryIncorrectSchemaError

Bases: `Exception`

Error when user data does not follow ANTA schema.

### InventoryRootKeyError

Bases: `Exception`

Error raised when inventory root key is not found.
