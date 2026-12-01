ANTA is a Python library that can be used in user applications. This section describes how you can leverage ANTA Python modules to help you create your own NRFU solution.

> [!TIP]
>
> If you are unfamiliar with asyncio, refer to the Python documentation relevant to your Python version - [https://docs.python.org/3/library/asyncio.html](<https://docs.python.org/3/library/asyncio.html>)

### [AntaDevice](<../../api/device/index.md#anta.device.AntaDevice> "            AntaDevice") Abstract Class

A device is represented in ANTA as an instance of a subclass of the [AntaDevice](<../../api/device/index.md#anta.device.AntaDevice> "            AntaDevice") abstract class. There are a few abstract methods that need to be implemented by child classes:

- The [collect()](<../../api/device/index.md#anta.device.AntaDevice.collect> "            collect            async   ") coroutine is in charge of collecting outputs of [AntaCommand](<../../api/commands/index.md#anta.models.AntaCommand> "            AntaCommand") instances.
- The [refresh()](<../../api/device/index.md#anta.device.AntaDevice.refresh> "            refresh            abstractmethod       async   ") coroutine is in charge of updating attributes of the [AntaDevice](<../../api/device/index.md#anta.device.AntaDevice> "            AntaDevice") instance. These attributes are used by [AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") to filter out unreachable devices or by [AntaTest](<../../api/tests/anta_test/index.md#anta.models.AntaTest> "            AntaTest") to skip devices based on their hardware models.

The optional `version` attribute accepts any software version object implementing the `DeviceVersion` protocol. Implementations provide normalized text and JSON-compatible dictionary representations through `str(version)` and `version.to_dict()` respectively.

The optional `platform` attribute likewise accepts any platform identity object implementing the `DevicePlatform` protocol. Implementations provide a normalized model string and JSON-compatible structured identity through `str(platform)` and `platform.to_dict()` respectively. Custom device implementations may continue to populate only `hw_model` when structured platform identity is unavailable.

The [copy()](<../../api/device/index.md#anta.device.AntaDevice.copy> "            copy            async   ") coroutine is used to copy files to and from the device. It does not need to be implemented if tests are not using it.

#### [AsyncEOSDevice](<../../api/device/index.md#anta.device.AsyncEOSDevice> "            AsyncEOSDevice") Class

The [AsyncEOSDevice](<../../api/device/index.md#anta.device.AsyncEOSDevice> "            AsyncEOSDevice") class is an implementation of [AntaDevice](<../../api/device/index.md#anta.device.AntaDevice> "            AntaDevice") for Arista EOS. It uses `asynceapi` for eAPI and the [AsyncSSH](<https://github.com/ronf/asyncssh>) library for SCP. `asynceapi` is ANTA’s fork and packaged client derived from [aio-eapi](<https://github.com/jeremyschulman/aio-eapi>).

- The [\_collect()](<../../api/device/index.md#anta.device.AsyncEOSDevice._collect> "            _collect            async   ") coroutine collects [AntaCommand](<../../api/commands/index.md#anta.models.AntaCommand> "            AntaCommand") outputs using eAPI.
- The [refresh()](<../../api/device/index.md#anta.device.AsyncEOSDevice.refresh> "            refresh            async   ") coroutine tries to open a TCP connection on the eAPI port and update the `is_online` attribute accordingly. If the TCP connection succeeds, it sends a `show version` command to gather the hardware model and EOS version of the device and updates the `established`, `hw_model`, `platform`, and `version` attributes. A missing or invalid `modelName` leaves the device unestablished, preserving the existing refresh contract. For systems identified as modular chassis, refresh also collects `show module` once and augments `platform` with normalized module identities. Fixed and unrecognized system types do not receive this additional command. If module evidence is unavailable, the device remains established with an empty module list.
- The [copy()](<../../api/device/index.md#anta.device.AsyncEOSDevice.copy> "            copy            async   ") coroutine copies files to and from the device using the SCP protocol.

ANTA uses the term `use_session_auth` as a device-agnostic concept: it signals that the device should maintain an authenticated session across multiple requests rather than re-authenticating on every call. [AsyncEOSDevice](<../../api/device/index.md#anta.device.AsyncEOSDevice> "            AsyncEOSDevice") implements this via eAPI cookie-session authentication — when `use_session_auth` is set to `True` in the constructor (default: `False`), `asynceapi` establishes an HTTP session and reuses the session cookie across eAPI calls, reducing authentication overhead.

### [AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") Class

The [AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") class is a subclass of the standard Python type [dict](<https://docs.python.org/3/library/stdtypes.html#dict>). The keys of this dictionary are the device names, the values are [AntaDevice](<../../api/device/index.md#anta.device.AntaDevice> "            AntaDevice") instances.

[AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") provides methods to interact with the ANTA inventory:

- The [add\_device()](<../../api/inventory/index.md#anta.inventory.AntaInventory.add_device> "            add_device") method adds an [AntaDevice](<../../api/device/index.md#anta.device.AntaDevice> "            AntaDevice") instance to the inventory. Adding an entry to [AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") with a key different from the device name is not allowed.
- The [get\_inventory()](<../../api/inventory/index.md#anta.inventory.AntaInventory.get_inventory> "            get_inventory") returns a new [AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") instance with filtered out devices based on the method inputs.
- The [connect\_inventory()](<../../api/inventory/index.md#anta.inventory.AntaInventory.connect_inventory> "            connect_inventory            async   ") coroutine will execute the [refresh()](<../../api/device/index.md#anta.device.AntaDevice.refresh> "            refresh            abstractmethod       async   ") coroutines of all the devices in the inventory.
- The [disconnect\_inventory()](<../../api/inventory/index.md#anta.inventory.AntaInventory.disconnect_inventory> "            disconnect_inventory            async   ") coroutine will execute the [disconnect()](<../../api/device/index.md#anta.device.AntaDevice.disconnect> "            disconnect            async   ") coroutines of all the devices in the inventory.
- The [parse()](<../../api/inventory/index.md#anta.inventory.AntaInventory.parse> "            parse            staticmethod   ") static method creates an [AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") instance from a YAML file and returns it. The devices are [AsyncEOSDevice](<../../api/device/index.md#anta.device.AsyncEOSDevice> "            AsyncEOSDevice") instances.

> [!WARNING]
>
> When using ANTA as a Python library, inventory and device objects are owned by the caller. If you reuse the same [AntaInventory](<../../api/inventory/index.md#anta.inventory.AntaInventory> "            AntaInventory") or [AntaDevice](<../../api/device/index.md#anta.device.AntaDevice> "            AntaDevice") objects across multiple runs or runners, do not enable `disconnect=True` on a run that overlaps with other work using those objects. Instead, call [disconnect\_inventory()](<../../api/inventory/index.md#anta.inventory.AntaInventory.disconnect_inventory> "            disconnect_inventory            async   ") once all runs using that inventory are complete. The `disconnect=True` runner option is intended for cases where a single run owns the inventory lifecycle.

### Consuming test result statuses

[`AntaTestStatus`](<../../api/result/index.md#anta.result_manager.models.AntaTestStatus> "            AntaTestStatus") can gain new members in a minor ANTA release. This is an additive API change, but consumers that exhaustively match known status values must still account for values introduced by newer ANTA versions. When consuming serialized results, use a fallback handler instead of assuming that every status is already known. The fallback can log, preserve, or reject the unknown value according to the application’s compatibility policy.

### Examples

#### Parse an ANTA inventory file

```
# Copyright (c) 2024 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Script that parses an ANTA inventory file, connects to devices and print their status."""

import asyncio

from anta.inventory import AntaInventory


async def main(inv: AntaInventory) -> None:
    """Read an AntaInventory and try to connect to every device in the inventory.

    Print a message for every device connection status
    """
    await inv.connect_inventory()

    for device in inv.values():
        if device.established:
            print(f"Device {device.name} is online")
        else:
            print(f"Could not connect to device {device.name}")


if __name__ == "__main__":
    # Create the AntaInventory instance
    inventory = AntaInventory.parse(
        filename="inventory.yaml",
        username="arista",
        password="@rista123",
    )

    # Run the main coroutine
    res = asyncio.run(main(inventory))
```

> [!NOTE]
>
> **How to create your inventory file**
>
> Please visit this [dedicated section](<../../usage-inventory-catalog/index.md>) for how to use inventory and catalog files.

#### Run EOS commands

```
# Copyright (c) 2024 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Script that runs a list of EOS commands on reachable devices."""

from __future__ import annotations

import asyncio
from pprint import pprint

from anta.inventory import AntaInventory
from anta.models import AntaCommand


async def main(inv: AntaInventory, commands: list[str]) -> dict[str, list[AntaCommand]]:
    """Run a list of commands against each valid device in the inventory.

    Take an AntaInventory and a list of commands as string
    1. try to connect to every device in the inventory
    2. collect the results of the commands from each device

    Returns
    -------
    dict[str, list[AntaCommand]]
        a dictionary where key is the device name and the value is the list of AntaCommand ran towards the device
    """
    await inv.connect_inventory()

    # Make a list of coroutine to run commands towards each connected device
    coros = []
    # dict to keep track of the commands per device
    result_dict = {}
    for name, device in inv.get_inventory(established_only=True).items():
        anta_commands = [AntaCommand(command=command, ofmt="json") for command in commands]
        result_dict[name] = anta_commands
        coros.append(device.collect_commands(anta_commands))

    # Run the coroutines
    await asyncio.gather(*coros)

    return result_dict


if __name__ == "__main__":
    # Create the AntaInventory instance
    inventory = AntaInventory.parse(
        filename="inventory.yaml",
        username="arista",
        password="@rista123",
    )

    # Create a list of commands with json output
    command_list = ["show version", "show ip bgp summary"]

    # Run the main asyncio  entry point
    res = asyncio.run(main(inventory, command_list))

    pprint(res)
```
