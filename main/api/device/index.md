## DeviceVersion

Bases: `Protocol`

Contract implemented by software version representations attached to an AntaDevice.

### \_\_str\_\_

```
__str__() -> str
```

Return the normalized software version string.

### to\_dict

```
to_dict() -> dict[str, str | int]
```

Return the version components as a JSON-compatible dictionary.

## AntaDeviceCapabilities (dataclass)

```
AntaDeviceCapabilities(supports_session_auth: bool = False, supports_ssl: bool = False)
```

Declares the optional features a device implementation supports.

Subclasses of AntaDevice set this as a ClassVar to advertise which ANTA capabilities they implement. The base default is all-False.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `supports_session_auth` | `bool` | Whether the device supports eAPI cookie-session authentication. |
| `supports_ssl` | `bool` | Whether the device accepts SSL parameters from an ANTA inventory. |

## SSLParameters (dataclass)

```
SSLParameters(ciphers: str | None = None, verify: bool = False, check_hostname: bool = False)
```

Parameters used to build an SSL context for an HTTPS eAPI connection.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `ciphers` | `str \| None` | OpenSSL cipher list. None uses the Python defaults. |
| `verify` | `bool` | Whether to verify the peer certificate. Defaults to False. |
| `check_hostname` | `bool` | Whether to verify that the certificate matches the device hostname. Defaults to False and requires `verify=True`. |

### create\_ssl\_context

```
create_ssl_context(*, trust_env: bool = True) -> SSLContext
```

Build an HTTPX-compatible SSL context from these parameters.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `trust_env` | `bool` | Use the SSL certificate environment variables supported by HTTPX. | `True` |

Returns:

| Type | Description |
| --- | --- |
| `SSLContext` | Configured SSL context. |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | If the cipher list is invalid or selects no supported cipher. |

## AntaDevice

```
AntaDevice(name: str, tags: set[str] | None = None, *, disable_cache: bool = False)
```

Bases: `ABC`

Abstract class representing a device in ANTA.

An implementation of this class must override the abstract coroutines `_collect()` and `refresh()`.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `name` | `str` | Device name. |
| `is_online` | `bool` | True if the device IP is reachable and a port can be open. |
| `established` | `bool` | True if remote command execution succeeds. |
| `hw_model` | `str \| None` | Hardware model of the device. |
| `version` | `DeviceVersion \| None` | Software version of the device, if available. |
| `tags` | `set[str]` | Tags for this device. |
| `cache` | `AntaCache \| None` | In-memory cache for this device (None if cache is disabled). |
| `cache_locks` | `defaultdict[str, Lock] \| None` | Dictionary mapping keys to asyncio locks to guarantee exclusive access to the cache if not disabled. Deprecated, will be removed in ANTA v2.0.0, use self.cache.locks instead. |
| `max_connections` | `int \| None` | For informational/logging purposes only. Can be used by the runner to verify that the total potential connections of a run do not exceed the system file descriptor limit. This does **not** affect the actual device configuration. None if not available. |
| `capabilities` | `AntaDeviceCapabilities` | Class-level declaration of which optional features this device type supports. Subclasses override this to advertise their capabilities. |

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | Device name. | *required* |
| `tags` | `set[str] \| None` | Tags for this device. | `None` |
| `disable_cache` | `bool` | Disable caching for all commands for this device. | `False` |

### cache\_statistics (property)

```
cache_statistics: dict[str, Any] | None
```

Return the device cache statistics for logging purposes.

### max\_connections (property)

```
max_connections: int | None
```

Maximum number of concurrent connections allowed by the device. Can be overridden by subclasses, returns None if not available.

### version (property, writable)

```
version: DeviceVersion | None
```

Software version of the device, if available.

### \_collect (abstractmethod, async)

```
_collect(command: AntaCommand, *, collection_id: str | None = None) -> None
```

Collect device command output.

This abstract coroutine can be used to implement any command collection method for a device in ANTA.

The `_collect()` implementation needs to populate the `output` attribute of the `AntaCommand` object passed as argument.

If a failure occurs, the `_collect()` implementation is expected to catch the exception and implement proper logging, the `output` attribute of the `AntaCommand` object passed as argument would be `None` in this case.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `command` | `AntaCommand` | The command to collect. | *required* |
| `collection_id` | `str \| None` | An identifier used to build the eAPI request ID. | `None` |

### collect (async)

```
collect(command: AntaCommand, *, collection_id: str | None = None) -> None
```

Collect the output for a specified command.

When caching is activated on both the device and the command, this method prioritizes retrieving the output from the cache. In cases where the output isn’t cached yet, it will be freshly collected and then stored in the cache for future access. The method employs asynchronous locks based on the command’s UID to guarantee exclusive access to the cache.

When caching is NOT enabled, either at the device or command level, the method directly collects the output via the private `_collect` method without interacting with the cache.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `command` | `AntaCommand` | The command to collect. | *required* |
| `collection_id` | `str \| None` | An identifier used to build the eAPI request ID. | `None` |

### collect\_commands (async)

```
collect_commands(commands: list[AntaCommand], *, collection_id: str | None = None) -> None
```

Collect multiple commands.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `commands` | `list[AntaCommand]` | The commands to collect. | *required* |
| `collection_id` | `str \| None` | An identifier used to build the eAPI request ID. | `None` |

### copy (async)

```
copy(sources: list[Path], destination: Path, direction: Literal['to', 'from'] = 'from') -> None
```

Copy files to and from the device, usually through SCP.

It is not mandatory to implement this for a valid AntaDevice subclass.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `sources` | `list[Path]` | List of files to copy to or from the device. | *required* |
| `destination` | `Path` | Local or remote destination when copying the files. Can be a folder. | *required* |
| `direction` | `Literal['to', 'from']` | Defines if this coroutine copies files to or from the device. | `'from'` |

### disconnect (async)

```
disconnect() -> None
```

Disconnect the device and close any open connections.

It is not mandatory to implement this for a valid AntaDevice subclass. If disconnection logic is not needed, implement this method as `pass`. Subclasses should document the concrete resources they close.

NOTE: In ANTA 2.0, this method will be made abstract and must be implemented by all subclasses.

### refresh (abstractmethod, async)

```
refresh() -> None
```

Update attributes of an AntaDevice instance.

This coroutine must update the following attributes of AntaDevice:

- `is_online`: When the device IP is reachable and a port can be open.
- `established`: When a command execution succeeds.
- `hw_model`: The hardware model of the device.

Implementations may additionally populate `platform` with an object implementing the `DevicePlatform` protocol. Consumers must remain compatible with implementations that only populate `hw_model`.

## AsyncEOSDevice

```
AsyncEOSDevice(host: str, username: str, password: str, name: str | None = None, enable_password: str | None = None, port: int | None = None, ssh_port: int = 22, tags: set[str] | None = None, timeout: float | None = None, proto: Literal['http', 'https'] = 'https', *, enable: bool = False, insecure: bool = False, disable_cache: bool = False, use_session_auth: bool = False, ssl_params: SSLParameters | None = None)
```

Bases: `AntaDevice`

Implementation of AntaDevice for EOS using the `asynceapi` library, which is built on HTTPX.

Call `disconnect()` to close the eAPI httpx client. Call `refresh()` to re-establish the eAPI connection; it automatically recreates `_client` if it has been closed.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `name` | `str` | Device name. |
| `is_online` | `bool` | True if the device IP is reachable and a port can be open. |
| `established` | `bool` | True if remote command execution succeeds. |
| `hw_model` | `str` | Hardware model of the device. |
| `platform` | `DevicePlatform \| None` | Structured platform identity discovered during refresh. |
| `tags` | `set[str]` | Tags for this device. |
| `enable` | `bool` | When True, commands are collected in privileged (enable) mode. |
| `ssl_params` | `SSLParameters \| None` | Per-device SSL parameters. None inherits the global SSL cipher setting. |

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `host` | `str` | Device FQDN or IP. | *required* |
| `username` | `str` | Username to connect to eAPI and SSH. | *required* |
| `password` | `str` | Password to connect to eAPI and SSH. | *required* |
| `name` | `str \| None` | Device name. | `None` |
| `enable_password` | `str \| None` | Password used to gain privileged access on EOS. | `None` |
| `port` | `int \| None` | eAPI port. Defaults to 80 is proto is ‘http’ or 443 if proto is ‘https’. | `None` |
| `ssh_port` | `int` | SSH port. | `22` |
| `tags` | `set[str] \| None` | Tags for this device. | `None` |
| `timeout` | `float \| None` | Global timeout value in seconds for outgoing eAPI calls. None means no timeout. | `None` |
| `proto` | `Literal['http', 'https']` | eAPI protocol. Value can be ‘http’ or ‘https’. | `'https'` |
| `enable` | `bool` | Collect commands using privileged mode. | `False` |
| `insecure` | `bool` | Disable SSH Host Key validation. | `False` |
| `disable_cache` | `bool` | Disable caching for all commands for this device. | `False` |
| `use_session_auth` | `bool` | Use eAPI cookie-session authentication for this device. | `False` |
| `ssl_params` | `SSLParameters \| None` | SSL parameters for HTTPS eAPI connections. None inherits `ANTA_SSL_CIPHERS`. | `None` |

### capabilities (class-attribute, instance-attribute)

```
capabilities = AntaDeviceCapabilities(supports_session_auth=True, supports_ssl=True)
```

Features supported by this device type.

### max\_connections (property)

```
max_connections: int | None
```

Maximum number of concurrent connections allowed by the device. Returns None if not available.

### ssl\_params (property)

```
ssl_params: SSLParameters | None
```

Explicit per-device SSL parameters, or None when global defaults are inherited.

### use\_session\_auth (property)

```
use_session_auth: bool
```

Whether eAPI cookie-session authentication is enabled for this device.

### \_collect (async)

```
_collect(command: AntaCommand, *, collection_id: str | None = None) -> None
```

Collect device command output from EOS using asynceapi.

Supports outformat `json` and `text` as output structure. Gain privileged access using the `enable_password` attribute of the `AntaDevice` instance if populated.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `command` | `AntaCommand` | The command to collect. | *required* |
| `collection_id` | `str \| None` | An identifier used to build the eAPI request ID. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `RuntimeError` | If the eAPI client is closed. Call `refresh()` first to reconnect. |

### copy (async)

```
copy(sources: list[Path], destination: Path, direction: Literal['to', 'from'] = 'from') -> None
```

Copy files to and from the device using asyncssh.scp().

The SSH connection is established transiently and closed safely via an `async with` context.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `sources` | `list[Path]` | List of files to copy to or from the device. | *required* |
| `destination` | `Path` | Local or remote destination when copying the files. Can be a folder. | *required* |
| `direction` | `Literal['to', 'from']` | Defines if this coroutine copies files to or from the device. | `'from'` |

### disconnect (async)

```
disconnect() -> None
```

Close the eAPI httpx client.

Safe to call even if the client is already closed. Use `refresh()` to reconnect.

### refresh (async)

```
refresh() -> None
```

Update attributes of an AsyncEOSDevice instance.

If the eAPI client has been closed (e.g. after a `disconnect()` call), it is automatically recreated before attempting to reach the device.

Updates the following attributes:

- `is_online`: True when the eAPI HTTP endpoint responds successfully.
- `established`: True when `show version` succeeds and provides a valid hardware model.
- `hw_model`: Hardware model parsed from `show version`.
- `platform`: Structured system and module identity parsed from EOS inventory commands.
- `version`: EOS version parsed from `show version`, or `None` when unavailable or invalid.
