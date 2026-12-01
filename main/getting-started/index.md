This section shows how to use ANTA with basic configuration. All examples are based on Arista Test Drive (ATD) topology you can access by reaching out to your preferred SE.

### Installation

The easiest way to install ANTA package is to run Python (`>=3.11`) and its pip package to install:

```
pip install anta[cli]
```

For more details about how to install package, please see the [requirements and installation](<.././requirements-and-installation/index.md>) section.

### Configure Arista EOS devices

For ANTA to be able to connect to your target devices, you need to configure your management interface.

```
vrf instance MGMT
!
interface Management0
   description oob_management
   vrf MGMT
   ip address 192.168.0.10/24
!
```

Then, configure access to eAPI:

```
!
management api http-commands
   protocol https port 443
   no shutdown
   vrf MGMT
      no shutdown
   !
!
```

### Create your inventory

ANTA uses an inventory to list the target devices for the tests. You can create a file manually with this format:

```
---
anta_inventory:
  hosts:
    - name: dc1-leaf1a
      host: 172.16.1.101
      tags: [dc1, leaf]
    - name: dc1-leaf1b
      host: 172.16.1.102
      tags: [dc1, leaf]
    - name: dc1-leaf1c
      host: 172.16.1.151
      tags: [dc1, leaf]
    - name: dc1-leaf2a
      host: 172.16.1.103
      tags: [dc1, leaf]
    - name: dc1-leaf2b
      host: 172.16.1.104
      tags: [dc1, leaf]
    - name: dc1-leaf2c
      host: 172.16.1.152
      tags: [dc1, leaf]
    - name: dc1-spine1
      host: 172.16.1.11
      tags: [dc1, spine]
    - name: dc1-spine2
      host: 172.16.1.12
      tags: [dc1, spine]
```

> You can read more details about how to build your inventory [here](<../usage-inventory-catalog/index.md#device-inventory>)

### Test Catalog

To test your network, ANTA relies on a test catalog to list all the tests to run against your inventory. A test catalog references Python classes in a YAML file.

The structure to follow is like:

```
<anta_tests_submodule>:
  - <AntaTest subclass>:
      <AntaTest.Input field>:
        <AntaTest.Input field value>
```

> You can read more details about how to build your catalog [here](<../usage-inventory-catalog/index.md#test-catalog>)

Here is an example for basic tests:

```
---
anta.tests.software:
  - VerifyEOSVersion: # Verifies the device is running one of the allowed EOS version.
      versions: # List of allowed EOS versions.
        - 4.31.4M
        - 4.32.1F
        - 4.34.0F-41661064.4340F (engineering build)
      filters:
        tags: [leaf, spine]
  - VerifyTerminAttrVersion:
      versions:
        - v1.38.0
      filters:
        tags: [leaf, spine]

anta.tests.system:
  - VerifyUptime: # Verifies the device uptime is higher than a value.
      minimum: 1
      filters:
        tags: [leaf, spine]
  - VerifyNTP:
      filters:
        tags: [leaf, spine]

anta.tests.mlag:
  - VerifyMlagStatus:
      filters:
        tags: [leaf, spine]
  - VerifyMlagInterfaces:
      filters:
        tags: [leaf, spine]
  - VerifyMlagConfigSanity:
      filters:
        tags: [leaf, spine]

anta.tests.configuration:
  - VerifyZeroTouch: # Verifies ZeroTouch is disabled.
      filters:
        tags: [leaf, spine]
```

### Test your network

#### CLI

ANTA comes with a generic CLI entrypoint to run tests in your network. It requires an inventory file as well as a test catalog.

This entrypoint has multiple options to manage test coverage and reporting.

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

To run the NRFU, you need to select an output format amongst \[`csv`, `json`, `md-report`, `table`, `text`, `tpl-report`\].

For a first usage, `table` is recommended. By default, all test results for all devices are rendered, but it can be changed to a report per test case or per host.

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

> [!NOTE]
>
> The following examples show how to pass all the CLI options.
>
> See how to use environment variables instead in the [CLI overview](<../cli/overview/index.md#anta-environment-variables>)

##### Default report using table

```
anta nrfu \
    --username arista \
    --password arista \
    --inventory ./inventory.yml \
    `# uncomment the next two lines if you have an enable password `\
    `# --enable` \
    `# --enable-password <password>` \
    --catalog ./catalog.yml \
    `# table is default if not provided` \
    table
```

[![anta nrfu table output](<../imgs/getting-started/anta_nrfu_table.svg>)](<../imgs/getting-started/anta_nrfu_table.svg>)

##### Report in text mode

```
anta nrfu \
    --username arista \
    --password arista \
    --inventory ./inventory.yml \
    `# uncomment the next two lines if you have an enable password `\
    `# --enable` \
    `# --enable-password <password>` \
    --catalog ./catalog.yml \
    text
```

[![anta nrfu text output](<../imgs/getting-started/anta_nrfu_text.svg>)](<../imgs/getting-started/anta_nrfu_text.svg>)

##### Report in JSON format

```
anta nrfu \
    --username arista \
    --password arista \
    --inventory ./inventory.yml \
    `# uncomment the next two lines if you have an enable password `\
    `# --enable `\
    `# --enable-password <password> `\
    --catalog ./catalog.yml \
    json
```

[![anta nrfu json output](<../imgs/getting-started/anta_nrfu_json.svg>)](<../imgs/getting-started/anta_nrfu_json.svg>)

#### Basic usage in a Python script

```
# Copyright (c) 2023-2024 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Example script for ANTA.

usage:

python anta_runner.py
"""

from __future__ import annotations

import asyncio
import logging
import sys
from pathlib import Path

from anta.catalog import AntaCatalog
from anta.cli.nrfu.utils import anta_progress_bar
from anta.inventory import AntaInventory
from anta.logger import Log, setup_logging
from anta.models import AntaTest
from anta.result_manager import ResultManager
from anta.runner import main as anta_runner

# setup logging
setup_logging(Log.INFO, Path("/tmp/anta.log"))
LOGGER = logging.getLogger()
SCRIPT_LOG_PREFIX = "[bold magenta][ANTA RUNNER SCRIPT][/] "  # For convenience purpose - there are nicer way to do this.


# NOTE: The inventory and catalog files are not delivered with this script
USERNAME = "admin"
PASSWORD = "admin"
CATALOG_PATH = Path("/tmp/anta_catalog.yml")
INVENTORY_PATH = Path("/tmp/anta_inventory.yml")

# Load catalog file
try:
    catalog = AntaCatalog.parse(CATALOG_PATH)
except Exception:
    LOGGER.exception("%s Catalog failed to load!", SCRIPT_LOG_PREFIX)
    sys.exit(1)
LOGGER.info("%s Catalog loaded!", SCRIPT_LOG_PREFIX)

# Load inventory
try:
    inventory = AntaInventory.parse(INVENTORY_PATH, username=USERNAME, password=PASSWORD)
except Exception:
    LOGGER.exception("%s Inventory failed to load!", SCRIPT_LOG_PREFIX)
    sys.exit(1)
LOGGER.info("%s Inventory loaded!", SCRIPT_LOG_PREFIX)

# Create result manager object
manager = ResultManager()

# Launch ANTA
LOGGER.info("%s  Starting ANTA runner...", SCRIPT_LOG_PREFIX)
with anta_progress_bar() as AntaTest.progress:
    # Set dry_run to True to avoid connecting to the devices
    asyncio.run(anta_runner(manager, inventory, catalog, dry_run=False))

LOGGER.info("%s ANTA run completed!", SCRIPT_LOG_PREFIX)

# Manipulate the test result object
for test_result in manager.results:
    LOGGER.info("%s %s:%s:%s", SCRIPT_LOG_PREFIX, test_result.name, test_result.test, test_result.result)
```
