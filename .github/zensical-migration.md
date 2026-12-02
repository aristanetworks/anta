<!--
  ~ Copyright (c) 2026 Arista Networks, Inc.
  ~ Use of this source code is governed by the Apache License 2.0
  ~ that can be found in the LICENSE file.
  -->

# Zensical documentation status

**Baseline:** Zensical `0.1.3`; based on `upstream/main` at `7df649dbc`. **Updated:** December 2, 2026.

Keep this as a short current-state tracker: what is in place, what was deliberately left out, and outstanding work. Versions refer to ANTA's implementation or verification, not the upstream feature's introduction. Preserve the reason, the condition for reconsidering it, and a PR or compact finding where needed to understand a decision later; a chronological experiment log is unnecessary.

## In place

| What | Since / verified with | Decision rationale |
| --- | --- | --- |
| Zensical site, search, navigation, code copying, and mkdocstrings API pages | 0.0.46 — [#1522](https://github.com/aristanetworks/anta/pull/1522) | Migration is complete; retain the working documentation features. |
| Compatible Mike fork and deployment helpers | 0.0.46 — #1522 | Preserve version order, stable aliases, prerelease cleanup, and historical final builds. Keep until an upstream replacement covers these requirements. |
| Native TOML configuration | 0.0.62 — [#1752](https://github.com/aristanetworks/anta/pull/1752) | Use the supported Zensical configuration format. |
| Native Git revision dates | 0.1.3 | Replace the local extension with native `git-revision-date-localized` support; remove its package, CI installation steps, watch path, and Pyright dependency. Retain rename following and accept native author timestamps and dates that include metadata/license-only changes. Main and updated strict builds passed; local previews preserved the home and AAA article content outside date footers. |
| Custom lightbox fit/zoom and Mermaid fullscreen/zoom | Retained and fixed with 0.0.68 — [#1809](https://github.com/aristanetworks/anta/pull/1809) | Native behavior did not cover the required interactions. Fixed slow-drag handling and delayed diagram initialization after navigation. |
| Redirect convention for moved pages/headings | 0.0.68 — #1809 | Preserve published links when content moves; add mappings when a real move occurs. |
| Python >=3.11 for documentation tooling, independent of library support | 0.0.68 — #1809 | Match Zensical's requirement without changing ANTA's supported Python versions. Keep the doc dependency group compatible with the tooling requirement. |
| Authored API object links through autorefs, with centralized MD052 labels | Shipped with 0.0.69 — [#1828](https://github.com/aristanetworks/anta/pull/1828); first validated on 0.0.68 | Resolve object destinations from the API inventory; retain ordinary overview-page links. |
| Live rebuilds for included snippets and Mermaid | 0.0.69 — #1828 | Explicit README/examples watch paths fix external-source rebuilds. All five edit/restore probes passed. |
| Native LLM documentation exports | Enabled on 0.1.0; verified on 0.1.3 | Generate `llms.txt` and per-page rendered Markdown for AI ingestion. Export all documentation pages so linked pages remain available; CI checks coverage, uniqueness, output existence, and version-local index links. Curate section order and descriptions, with advisory design decisions separate from usage guidance. Relative export links preserve the selected Mike version despite `canonical_version = "stable"`. Zensical 0.1.3 applies `docs/scripts/preprocess_llms.py` after resolving API references and before converting a separate export copy to Markdown. The hook retains API labels and icon-bearing link text, and removes duplicate Mermaid zoom sources. Native 0.1.3 fixes HTML-entity decoding in the index and Markdown. API references retain their link text and destination files, but their HTML object anchors are absent from exported Markdown: raw retrieval works, while object-level navigation in rendered Markdown does not. Browser HTML, templates, CSS, and zoom helpers are unchanged. Mermaid source remains in fenced blocks; image retention is selective. Recheck native cleanup when upgrading so the hook can be reduced when upstream behavior improves. |
| Site-root LLM discovery | Enabled with native exports | Generate `/llms.txt` during deployment with absolute links to available version indexes; prefer stable when available and identify main as development. Do not copy a version index to the root because its relative page links would resolve outside that version. |
| Keep custom API implementation listings marked as source content | Shipped in [#1853](https://github.com/aristanetworks/anta/pull/1853) on 0.0.71; export behavior verified on 0.0.70 | Retain the standard `mkdocstrings-source` class on both custom source wrappers. Export validation reduced BGP implementation listings from 33 to 0 while keeping all 24 examples/expected-results sections and unchanged HTML source content. Keep implementation listings out of the LLM exports while retaining API examples. |
| Exclude build-only scripts from published output | 0.0.70 — [#1840](https://github.com/aristanetworks/anta/pull/1840), merged | Exclude only `scripts/**`; the output comparison retained all intended documentation and browser assets. |
| Curated test/input-model API coverage and type links | BGP shipped in [#1853](https://github.com/aristanetworks/anta/pull/1853); remaining modules implemented here on 0.0.71 | Expanded the BGP audit across all 32 curated test modules. Module-qualified annotations restore 21 links in total shadowed by compatibility attributes; add the missing OSPF input-model section and descriptions for three omitted input fields. Preserve runtime schemas, compatibility aliases, and curated pages. |

## Deliberately not adopted

These are decisions, not an implementation backlog. Revisit only for a concrete need or a relevant upstream improvement.

| What | Current decision and short rationale |
| --- | --- |
| API backlinks | Disabled: repeated “Referenced by” blocks clutter long API pages. Revisit selective/collapsed backlinks if readers need reverse navigation. |
| Copy as Markdown | Keep the page action disabled; LLM ingestion uses the native exports above. |
| Combined LLM export | Leave `full_output` unset: relative links are scoped to each exported page and would resolve incorrectly in a combined file. Revisit when version-specific absolute export URLs can be configured independently of HTML canonical URLs. |
| Wholesale API page generation | Keep curated pages: pairing, examples, filters, compatibility notes, and stable URLs matter more than removing boilerplate. |
| GitHub alerts / Obsidian callouts | Keep standard admonitions: no shared-source requirement warrants another syntax. |
| Replacing custom zoom or Mike helpers | Keep working implementations until native alternatives meet the same requirements. |
| Social cards | Deferred: no agreed branding/use case to justify the assets and build cost. |
| Instant link previews | Deferred: no demonstrated navigation benefit to justify possible clutter and overlay conflicts. |
| Blog / RSS | Deferred: no publication owner or feed date/version policy. |
| Table reader | Deferred: useful with an authoritative dataset; moving manually maintained rows alone does not prevent drift. |
| Audio / video | Deferred: no identified explanation needing media and its accessibility/asset costs. |

## Left to do

After this PR merges, no further implementation is scheduled. The remaining work is conditional maintenance.

| Action | Status / scope |
| --- | --- |
| Revisit upstream replacements during tooling upgrades | Conditional: Mike compatibility and zoom interactions. |

For routine upgrades, update the Zensical pin in the doc dependency group and refresh `uv.lock`, then run a clean strict build. Documentation CI and deployment fetch full Git history for native revision dates. Strict builds report untracked pages with no eligible history; commit new pages before the final strict build. Check inventory coverage and type links when adding tests or input models. Check browser interactions when the UI or helpers change; use a disposable Mike preview when version URLs or deployment behavior change. Existing maintainer browser testing and DOM regression checks do not establish exhaustive browser/touch coverage. Never use the production publishing wrapper for a local preview.
