---
title: Environment Variables
hide:
  - tags
tags:
  - Configuration
---

<!--
  ~ Copyright (c) 2023-2026 Arista Networks, Inc.
  ~ Use of this source code is governed by the Apache License 2.0
  ~ that can be found in the LICENSE file.
  -->
---

ANTA exposes several environment variables that allow you to configure its behavior. These variables are automatically read during the initialization and preparation phases, ensuring the environment is configured correctly before any tests are executed.

## Summary

| Variable | Default | Consumed By | Description |
| -------- | ------- | ----------- | ----------- |
| `ANTA_HTTPX_TRUST_ENV` | `true` | AsyncEOSDevice | Configures the `trust_env` parameter for the underlying HTTPX client. When false, HTTPX ignores environment variables for proxy and SSL settings. See the [HTTPX documentation](https://www.python-httpx.org/environment_variables/) for details. |
| `ANTA_SSL_CIPHERS` | unset | AsyncEOSDevice | OpenSSL cipher list used by HTTPS eAPI connections without explicit per-device `ssl_params`. Custom ciphers may reduce TLS security. |
| `ANTA_NOFILE` | `16384` | ANTA runner | Maximum number of open file descriptors for the ANTA process. The soft limit is set to the lower of this value and the system hard limit, so it is also lowered if the current soft limit is higher. Ignored on non-POSIX systems such as Windows. |
| `ANTA_MAX_CONCURRENCY` | `50000` | ANTA runner | Maximum number of tests that can run concurrently in the event loop. See the [FAQ](../faq.md) for guidance on tuning this value. |
| `ANTA_DEBUG` | `false` | ANTA | Enables ANTA Debug Mode when set to `true`. It is read when ANTA is imported, so it applies to Python library usage as well as the CLI. It produces a lot of logs, see the [troubleshooting documentation](../troubleshooting.md#anta_debug-environment-variable) before using it. |

!!! note
    Most `anta` CLI options, such as the credentials, inventory and catalog, can also be set with an environment variable. They are listed in the [CLI overview](../cli/overview.md#anta-environment-variables).

!!! warning
    Avoid exporting `ANTA_PASSWORD` and `ANTA_ENABLE_PASSWORD` in shared shells or committing them to scripts. Prefer `--prompt` or a secrets manager when possible.

---

## Example Usage

The examples below show common scenarios where environment variables can be used to adjust ANTA's behavior.

### Disabling proxy environment variable passthrough

```bash
export ANTA_HTTPX_TRUST_ENV=false
anta nrfu table
```

### Configuring SSL ciphers globally

```bash
export ANTA_SSL_CIPHERS="AES256-SHA:DHE-RSA-AES256-SHA:AES128-SHA:DHE-RSA-AES128-SHA"
anta nrfu table
```

`ANTA_SSL_CIPHERS` applies to every HTTPS inventory entry that does not define `ssl_params`. Prefer upgrading EOS or configuring an EOS server-side SSL profile instead of enabling legacy ciphers when possible.

### Tuning the runner for a large fabric

```bash
export ANTA_NOFILE=32768
export ANTA_MAX_CONCURRENCY=20000
anta nrfu table
```

---
