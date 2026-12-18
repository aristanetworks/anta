---
title: Security Advisory Tests
hide:
  - tags
tags:
  - API
  - Tests
  - Security
---

<!--
  ~ Copyright (c) 2023-2026 Arista Networks, Inc.
  ~ Use of this source code is governed by the Apache License 2.0
  ~ that can be found in the LICENSE file.
  -->

This page documents each security advisory test currently implemented in ANTA.
See the [Security Advisory Tests Overview](tests-overview.md) for the support
matrix.

Each test's expected results use the advisory assessment states described in
[Security Advisory Reports](reports.md#interpret-results). Standard ANTA test
statuses map these states as follows: Not Affected and Mitigated are success,
Affected and Inconclusive are failure, and Error is error.

::: anta.tests.advisories

    options:
      extra:
          anta_hide_test_module_description: true
      members:
        - SA240
        - SA231
        - SA229
        - SA225
        - SA224
        - SA223
        - SA222
        - SA221
        - SA220
        - SA219
        - SA218
        - SA217
        - SA216
        - SA215
        - SA214
        - SA213
        - SA212
        - SA211
        - SA210
        - SA209
        - SA208
        - SA207
        - SA206
        - SA205
        - SA201
        - SA178
        - SA177
        - SA176
        - SA175
        - SA174
        - SA173
        - SA172
        - SA171
        - SA170
        - SA169
        - SA168
        - SA167
        - SA166
        - SA165
        - SA164
        - SA163
        - SA162
        - SA161
        - SA160
        - SA159
        - SA158
        - SA157
        - SA156
        - SA155
        - SA154
        - SA153
        - SA152
        - SA151
        - SA150
        - SA149
        - SA147
        - SA146
        - SA142
        - SA140
        - SA117
      filters:
        - "^SA"
      merge_init_into_class: false
      show_bases: false
      show_docstring_examples: false
      show_labels: true
      show_root_heading: false
      show_root_toc_entry: false
      show_symbol_type_heading: false
      show_symbol_type_toc: false
