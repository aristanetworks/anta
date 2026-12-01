This section describes all the available tests provided by the ANTA package.

### Available Tests

Here are the tests that we currently provide:

- [AAA](<../../api/tests/aaa/index.md>)
- [Adaptive Virtual Topology](<../../api/tests/avt/index.md>)
- [BFD](<../../api/tests/bfd/index.md>)
- [Configuration](<../../api/tests/configuration/index.md>)
- [Connectivity](<../../api/tests/connectivity/index.md>)
- [CVX](<../../api/tests/cvx/index.md>)
- [EVPN](<../../api/tests/evpn/index.md>)
- [Field Notices](<../../api/tests/field_notices/index.md>)
- [Flow Tracking](<../../api/tests/flow_tracking/index.md>)
- [GreenT](<../../api/tests/greent/index.md>)
- [Hardware](<../../api/tests/hardware/index.md>)
- [Interfaces](<../../api/tests/interfaces/index.md>)
- [LANZ](<../../api/tests/lanz/index.md>)
- [Logging](<../../api/tests/logging/index.md>)
- [MLAG](<../../api/tests/mlag/index.md>)
- [Multicast](<../../api/tests/multicast/index.md>)
- [Profiles](<../../api/tests/profiles/index.md>)
- [PTP](<../../api/tests/ptp/index.md>)
- [Router Path Selection](<../../api/tests/path_selection/index.md>)
- [Routing Generic](<../../api/tests/routing.generic/index.md>)
- [Routing BGP](<../../api/tests/routing.bgp/index.md>)
- [Routing ISIS](<../../api/tests/routing.isis/index.md>)
- [Routing OSPF](<../../api/tests/routing.ospf/index.md>)
- [Security](<../../api/tests/security/index.md>)
- [Services](<../../api/tests/services/index.md>)
- [SNMP](<../../api/tests/snmp/index.md>)
- [Software](<../../api/tests/software/index.md>)
- [STP](<../../api/tests/stp/index.md>)
- [STUN](<../../api/tests/stun/index.md>)
- [System](<../../api/tests/system/index.md>)
- [VLAN](<../../api/tests/vlan/index.md>)
- [VXLAN](<../../api/tests/vxlan/index.md>)

> [!TIP]
>
> You can use `anta get tests` from the CLI to list non-advisory tests with catalog examples. Security advisory tests are omitted by default but can be inspected by explicitly targeting `--module anta.tests.advisories`; their EOS commands also remain available through `anta get commands`. Refer to [documentation](<../../cli/get-tests/index.md>) for more options.

### Using the Tests

All these tests can be imported in a [catalog](<../../usage-inventory-catalog/index.md>) to be used by [the ANTA CLI](<../../cli/nrfu/index.md>) or in your [own framework](<../../advanced_usages/as-python-lib/index.md>).

### Atomic result support

Tests marked with the following badge in the documentation support **Atomic Results**: ![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

This means that when `anta nrfu <command>` is run with the `--expand` flag (currently supported for `table` and `text`), the report expands the test results to show one entry per input.

For instance, consider a catalog containing two reachability checks:

atomic-results-catalog.yml

```
---
anta.tests.connectivity:
  - VerifyReachability:
      hosts:
        - source: Management0
          destination: 172.16.1.12
          vrf: MGMT
        - source: Management0
          destination: 192.0.2.1
          vrf: MGMT
```

**Normal Run:**

```
anta nrfu --device dc1-spine1 --catalog docs/snippets/atomic-results-catalog.yml table
```

[![anta nrfu table](<../../imgs/anta_nrfu_device_dc1spine1_catalog_docs_snippets_atomicresultscatalogyml_table.svg>)](<../../imgs/anta_nrfu_device_dc1spine1_catalog_docs_snippets_atomicresultscatalogyml_table.svg>)

**Expanded Run:**

```
anta nrfu --device dc1-spine1 --catalog docs/snippets/atomic-results-catalog.yml table --expand
```

[![anta nrfu expanded table](<../../imgs/anta_nrfu_device_dc1spine1_catalog_docs_snippets_atomicresultscatalogyml_table_expand.svg>)](<../../imgs/anta_nrfu_device_dc1spine1_catalog_docs_snippets_atomicresultscatalogyml_table_expand.svg>)

> [!WARNING]
>
> If the command collection fails for any reason, the results for that test will not be expanded. This includes command collection failures based on [known EOS errors](<../commands/index.md#anta.constants.KNOWN_EOS_ERRORS> "            KNOWN_EOS_ERRORS") tracked by ANTA.

> [!NOTE]
>
> **Info**
>
> If you would like a test to support atomic results, please [open an issue on GitHub](<https://github.com/aristanetworks/anta/issues>)
