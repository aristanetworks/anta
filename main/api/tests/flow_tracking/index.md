### Tests

### VerifyHardwareFlowTrackerStatus

Verifies the hardware flow tracking state.

This test performs the following checks:

1. Confirms that hardware flow tracking is running.
2. For each specified flow tracker:

   - Confirms that the tracker is active.
   - Optionally, checks the tracker interval/timeout configuration.
   - Optionally, verifies the tracker exporter configuration

**Expected Results**

- Success: The test will pass if all of the following conditions are met:

  - Hardware flow tracking is running.
  - For each specified flow tracker:

    - The flow tracker is active.
    - The tracker interval/timeout matches the expected values, if provided.
    - The exporter configuration matches the expected values, if provided.
- Failure: The test will fail if any of the following conditions are met:

  - Hardware flow tracking is not running.
  - For any specified flow tracker:

    - The flow tracker is not active.
    - The tracker interval/timeout does not match the expected values, if provided.
    - The exporter configuration does not match the expected values, if provided.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.flow_tracking:
>   - VerifyHardwareFlowTrackerStatus:
>       trackers:
>         - name: FLOW-TRACKER
>           record_export:
>             on_inactive_timeout: 70000
>             on_interval: 300000
>           exporters:
>             - name: CV-TELEMETRY
>               local_interface: Loopback0
>               template_interval: 3600000
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `trackers` | `list[FlowTracker]` | List of flow trackers to verify. | *\-* |

### Input models

### Exporter

Model representing the exporter used for flow record export.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | The name of the exporter. | *\-* |
| `local_interface` | `str` | The local interface used by the exporter to send flow records. | *\-* |
| `template_interval` | `int` | The template interval, in milliseconds, for the exporter to refresh the flow template. | *\-* |

### FlowTracker

Flow Tracking model representing the tracker details.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | The name of the flow tracker. | *\-* |
| `record_export` | `RecordExport \| None` | Configuration for record export, specifying details about timeouts. | `None` |
| `exporters` | `list[Exporter] \| None` | A list of exporters associated with the flow tracker. | `None` |

### RecordExport

Model representing the record export configuration for a flow tracker.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `on_inactive_timeout` | `int` | The timeout in milliseconds for exporting flow records when the flow becomes inactive. | *\-* |
| `on_interval` | `int` | The interval in milliseconds for exporting flow records. | *\-* |
