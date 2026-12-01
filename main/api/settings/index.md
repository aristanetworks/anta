## anta.settings

Settings for ANTA.

### DEFAULT\_HTTPX\_TRUST\_ENV (module-attribute)

```
DEFAULT_HTTPX_TRUST_ENV = True
```

Default value for the trust\_env parameter of the HTTPX client.

### DEFAULT\_MAX\_CONCURRENCY (module-attribute)

```
DEFAULT_MAX_CONCURRENCY = 50000
```

Default value for the maximum number of concurrent tests in the event loop.

### DEFAULT\_NOFILE (module-attribute)

```
DEFAULT_NOFILE = 16384
```

Default value for the maximum number of open file descriptors for the ANTA process.

### DEFAULT\_SSL\_CIPHERS (module-attribute)

```
DEFAULT_SSL_CIPHERS: str | None = None
```

Default value for the SSL cipher list.

### AntaHttpxSettings

Bases: `BaseSettings`

Environment variables for configuring the ANTA HTTPX client.

When initialized, relevant environment variables are loaded. If not set, default values are used.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `trust_env` | `bool` | Environment variable: ANTA\_HTTPX\_TRUST\_ENV<br><br>Set to False to disable the use of environment variables by the HTTPX client. Defaults to True. |

### AntaRunnerSettings

Bases: `BaseSettings`

Environment variables for configuring the ANTA runner.

When initialized, relevant environment variables are loaded. If not set, default values are used.

On POSIX systems, also adjusts the process soft limit based on the `ANTA_NOFILE` environment variable while respecting the system hard limit, meaning the new soft limit cannot exceed the system’s hard limit.

On non-POSIX systems (Windows), sets the limit to `sys.maxsize`.

The adjusted limit is available with the `file_descriptor_limit` property after initialization.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `nofile` | `PositiveInt` | Environment variable: ANTA\_NOFILE<br><br>The maximum number of open file descriptors for the ANTA process. Defaults to 16384. |
| `max_concurrency` | `PositiveInt` | Environment variable: ANTA\_MAX\_CONCURRENCY<br><br>The maximum number of concurrent tests that can run in the event loop. Defaults to 50000. |

#### file\_descriptor\_limit (property)

```
file_descriptor_limit: PositiveInt
```

The maximum number of file descriptors available to the process.

#### set\_and\_compute\_file\_descriptor\_limit

```
set_and_compute_file_descriptor_limit() -> AntaRunnerSettings
```

Execute the system call to set the file descriptor limit and computes the effective limit.

### AntaSslSettings

Bases: `BaseSettings`

Environment variables for configuring SSL connections.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `ciphers` | `str \| None` | Environment variable: ANTA\_SSL\_CIPHERS<br><br>OpenSSL cipher list applied to HTTPS connections. None uses the Python defaults. |

### get\_httpx\_settings (cached)

```
get_httpx_settings() -> AntaHttpxSettings
```

Return the cached ANTA HTTPX settings loaded from environment variables.

Returns:

| Type | Description |
| --- | --- |
| `AntaHttpxSettings` | The HTTPX settings instance populated from `ANTA_HTTPX_*` environment variables. |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | If any `ANTA_HTTPX_*` environment variable has an invalid value. |

### get\_ssl\_settings (cached)

```
get_ssl_settings() -> AntaSslSettings
```

Return the cached ANTA SSL settings loaded from environment variables.

Returns:

| Type | Description |
| --- | --- |
| `AntaSslSettings` | The SSL settings instance populated from `ANTA_SSL_*` environment variables. |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | If any `ANTA_SSL_*` environment variable has an invalid value. |
