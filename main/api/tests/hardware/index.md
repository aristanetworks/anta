### Tests

## VerifyAbsenceOfLinecards

Verifies that specific linecards are not present in the device inventory.

This is useful for confirming that hardware has been successfully decommissioned.

**Expected Results**

- Success: The test will pass if all provided linecard serial numbers are found.
- Failure: The test will fail if any of the provided linecard serial numbers are found.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyAbsenceOfLinecards:
>       serial_numbers:
>         - VJM24220VJ1
>         - VJM24230VJ2
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `serial_numbers` | `list[str]` | A list of linecard serial numbers that should NOT be in the device. | *\-* |

## VerifyAdverseDrops

Verifies there are no adverse drops exceeding defined thresholds.

Compatible with Arista 7280R, 7500R, 7800R and 7700R series platforms supporting hardware counters.

> [!NOTE]
>
> The `ReassemblyErrors` counter on a FAP can increment as a direct symptom of `FCS errors` on one of its ingress interfaces. This test can be configured to not fail on `ReassemblyErrors` if this correlation is found, treating them as an expected side effect of the initial FCS errors.

**Expected Results**

- Success: The test will pass if all adverse drop counters are within their defined thresholds.
- Failure: The test will fail if any adverse drop counter exceeds its threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyAdverseDrops:
>       thresholds:  # Optional
>         minute: 3
>         ten_minute: 20
>         hour: 100
>         day: 500
>         week: 1000
>       always_fail_on_reassembly_errors: false
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `thresholds` | `AdverseDropThresholds` | Adverse drop counter thresholds. | `Field(default_factory=AdverseDropThresholds)` |
| `always_fail_on_reassembly_errors` | `bool` | If False, the test will not fail on \`ReassemblyErrors\` if the same FAP reports FCS errors on one of its interfaces. | `True` |

## VerifyChassisHealth

Verifies the health of the hardware chassis components.

Compatible with Arista 7280R, 7500R, 7800R and 7700R series platforms.

**Expected Results**

- Success: The test will pass if all linecards and fabric cards are initialized and the number of fabric interrupts does not exceed the specified threshold.
- Failure: The test will fail if any linecards or fabric card is not initialized, or if the count of fabric interrupts is over the threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyChassisHealth:
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `max_fabric_interrupts` | `int` | The maximum number of allowed fabric interrupts. | `0` |

## VerifyEnvironmentCooling

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the status of power supply fans and all fan trays.

**Expected Results**

- Success: The test will pass if all fans have a status within the accepted states and if a speed limit is provided, their speed is within that limit.
- Failure: The test will fail if any fan status is not in the accepted states or if any fan configured speed exceeds the speed limit, if provided.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyEnvironmentCooling:
>       states:
>         - ok
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `states` | `list[PowerSupplyFanStatus]` | List of accepted states of fan status. | *\-* |
| `configured_fan_speed_limit` | `PositiveInteger \| None` | The upper limit for the configured fan speed. | `None` |

## VerifyEnvironmentPower

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the power supplies state and input voltage.

**Expected Results**

- Success: All power supplies (or at least `min_count`) are in an accepted state and meet the minimum voltage requirement on the selected input feeds.
- Failure: Any power supply (or fewer than `min_count`) is not in an accepted state or does not meet the minimum voltage requirement on the selected input feeds.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyEnvironmentPower:
>       states:
>         - ok
>       min_input_voltage: 50 # Optional
>       input_voltage_feeds: A # Optional; requires min_input_voltage
>       min_count: 1 # Optional
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `states` | `list[PowerSupplyStatus]` | List of accepted states for power supplies. | *\-* |
| `min_input_voltage` | `PositiveInteger \| None` | Optional minimum input voltage (Volts) to verify. | `None` |
| `input_voltage_feeds` | `Literal['A', 'B', 'any', 'both']` | Input voltage feeds that must meet the inclusive \`min\_input\_voltage\` threshold. - "A": Feed A must meet the threshold. - "B": Feed B must meet the threshold (fails if Feed B is missing). - "any": At least one feed must meet the threshold. - "both": Both feeds must meet the threshold. | `'A'` |
| `min_count` | `PositiveInteger \| None` | Optional minimum number of power supplies required to match the accepted states and voltage. If not provided, all power supplies must match. | `None` |

## VerifyEnvironmentSystemCooling

Verifies the device’s system cooling status.

**Expected Results**

- Success: The test will pass if the system cooling status is OK: ‘coolingOk’.
- Failure: The test will fail if the system cooling status is NOT OK.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyEnvironmentSystemCooling:
> ```

## VerifyHardwareCapacityUtilization

Verifies hardware capacity utilization.

> [!WARNING]
>
> When `strict_mode: true`, some EOS features max out hardware tables by design, which will cause failures in this mode.

**Expected Results**

- Success: The test will pass if all checked hardware tables are below their defined capacity utilization thresholds.
- Failure: The test will fail if any of the checked hardware tables are above their capacity utilization threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyHardwareCapacityUtilization:
>       capacity_utilization_threshold: 90
>       strict_mode: true
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `capacity_utilization_threshold` | `Percent` | Fails the test if the utilization of any checked hardware table exceeds this threshold. | `90` |
| `strict_mode` | `bool` | If True, check all tables. If False (default), only check tables with a configured threshold alert. | `False` |

## VerifyInventory

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the physical hardware inventory of the device.

By default, this test checks that all slots for the following component types are populated: **power supply**, **fan tray**, **fabric card**, **line card** and **supervisor**.

For more granular checks, specific `requirements` can be provided.

**Expected Results**

- Success: The test will pass if the device inventory meets the requirements.
- Failure: The test will fail if any component does not meet the requirements.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyInventory:
>       # Verify at least 2 power supplies are installed
>       # Strictly check that all fabric card slots are filled
>       # Other components types (fan trays, line cards, supervisors) are ignored
>       requirements:
>         power_supplies: 2
>         fabric_cards: all
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `requirements` | `HardwareInventory \| None` | Specifies the required hardware inventory. If not provided, all supported components are checked. | `None` |

## VerifyModuleStatus

Verifies the operational status and power stability of all modules in a modular chassis.

> [!WARNING]
>
> It is **crucial** to set the `supervisor_mode` input correctly to match the hardware chassis. Running this test in the wrong mode will result in a failure. Inventory and catalog tags can be used to run the test in different modes on different hardware chassis.

**Expected Results**

- Success: The test will pass if:

  - A dual-supervisor system has one `active` and one `standby` supervisor.
  - A single-supervisor system has one `active` supervisor.
  - All other modules are in the expected state.
  - All module risers report stable power.
- Failure: The test will fail if any of the above conditions are not met.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyModuleStatus:
>       # To accept 'ok' or 'poweredOff' statuses for linecards
>       module_statuses:
>         - ok
>         - poweredOff
>       # To test a single-supervisor chassis
>       supervisor_mode: single
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `module_statuses` | `list[ModuleStatus]` | List of accepted statuses for modules other than supervisors (linecards, switch cards, etc.). | `Field(default=['ok'])` |
| `supervisor_mode` | `Literal['single', 'dual']` | Expected supervisor configuration. | `Field(default='dual')` |

## VerifyPCIeErrors

Verifies PCIe device error counters.

**Expected Results**

- Success: The test will pass if the correctable, non-fatal, and fatal error counts for all PCIe devices are below their defined thresholds.
- Failure: The test will fail if any PCIe device has a correctable, non-fatal, or fatal error count above its defined threshold.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyPCIeErrors:
>       thresholds:  # Optional
>         correctable_errors: 10000
>         non_fatal_errors: 30
>         fatal_errors: 30
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `thresholds` | `PCIeThresholds` | Maximum allowed PCIe error counts. | `Field(default_factory=PCIeThresholds)` |

## VerifySupervisorRedundancy

Verifies the redundancy protocol configured on the active supervisor.

**Expected Results**

- Success: The test will pass if the expected redundancy protocol is configured and operational, and if switchover is ready.
- Failure: The test will fail if the expected redundancy protocol is not configured, not operational, or if switchover is not ready.
- Skipped: The test will be skipped if the peer supervisor card is not inserted.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifySupervisorRedundancy:
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `redundancy_proto` | `Literal['sso', 'rpr', 'simplex']` | Configured redundancy protocol. | `'sso'` |

## VerifyTemperature

Verifies if the device temperature is within acceptable limits.

**Expected Results**

- Success: The test will pass if the system temperature is `temperatureOk` and if checked, all sensor statuses and temperatures are within operational limits.
- Failure: The test will fail if the system temperature is not `temperatureOk` or if any checked sensor reports a hardware fault or high temperature.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyTemperature:
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `check_temp_sensors` | `bool` | If True, also verifies the hardware status and temperature of individual sensors. | `False` |
| `failure_margin` | `PositiveInteger` | "Proactive failure margin in °C. The test will fail if the current temperature is above the overheat threshold minus this margin. | `Field(default=5)` |

## VerifyTransceiversManufacturers

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies if all the transceivers come from approved manufacturers.

> [!TIP]
>
> Set `allow_not_present: true` to skip ports with no transceiver present and avoid false failures.

**Expected Results**

- Success: The test will pass if all transceivers are from approved manufacturers.
- Failure: The test will fail if some transceivers are from unapproved manufacturers.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyTransceiversManufacturers:
>       manufacturers:
>         - Arista Networks
>         - Arastra, Inc.
>       allow_not_present: true
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `manufacturers` | `list[str]` | List of approved transceivers manufacturers. | *\-* |
| `allow_not_present` | `bool` | Allow ports with no transceiver present. | `False` |

## VerifyTransceiversTemperature

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies if all the transceivers are operating at an acceptable temperature.

**Expected Results**

- Success: The test will pass if all transceivers status are OK: ‘ok’.
- Failure: The test will fail if some transceivers are NOT OK.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.hardware:
>   - VerifyTransceiversTemperature:
> ```

### Input models

### AdverseDropThresholds

Thresholds for adverse drop counters over various time periods.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `minute` | `int` | Threshold for the last minute. | `Field(default=0, alias='dropInLastMinute', description='Last minute')` |
| `ten_minute` | `int` | Threshold for the last ten minutes. | `Field(default=0, alias='dropInLastTenMinute', description='Last 10 minutes')` |
| `hour` | `int` | Threshold for the last hour. | `Field(default=0, alias='dropInLastOneHour', description='Last hour')` |
| `day` | `int` | Threshold for the last day. | `Field(default=0, alias='dropInLastOneDay', description='Last day')` |
| `week` | `int` | Threshold for the last week. | `Field(default=0, alias='dropInLastOneWeek', description='Last week')` |

### HardwareInventory

Specifies the required hardware inventory.

For each field, providing a value of `None` (or omitting it) will skip the check for that specific hardware component category.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `power_supplies` | `int \| Literal['all'] \| None` | Required power supplies. Use 'all' to enforce that all slots are filled. | `None` |
| `fan_trays` | `int \| Literal['all'] \| None` | Required fan trays. Use 'all' to enforce that all slots are filled. | `None` |
| `fabric_cards` | `int \| Literal['all'] \| None` | Required fabric cards. Use 'all' to enforce that all slots are filled. | `None` |
| `line_cards` | `int \| Literal['all'] \| None` | Required line cards. Use 'all' to enforce that all slots are filled. | `None` |
| `supervisors` | `int \| Literal['all'] \| None` | Required supervisors. Use 'all' to enforce that all slots are filled. | `None` |

### PCIeThresholds

Thresholds for PCIe device error counters.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `correctable_errors` | `int` | Threshold for correctable errors. | `Field(default=0, alias='correctableErrors', description='Correctable errors')` |
| `non_fatal_errors` | `int` | Threshold for non-fatal errors. | `Field(default=0, alias='nonFatalErrors', description='Non-fatal errors')` |
| `fatal_errors` | `int` | Threshold for fatal errors. | `Field(default=0, alias='fatalErrors', description='Fatal errors')` |
