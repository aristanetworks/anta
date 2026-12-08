<!--
  ~ Copyright (c) 2026 Arista Networks, Inc.
  ~ Use of this source code is governed by the Apache License 2.0
  ~ that can be found in the LICENSE file.
  -->

# Regenerating documentation output snapshots

This maintainer runbook describes how to refresh ANTA CLI output embedded in the documentation. It is intentionally kept outside the public documentation because its private lab paths and capture workflow are intended for maintainers, not ANTA users.

## Choose the capture type

- Keep `--help` output as searchable text. Run `uv run --extra cli python docs/scripts/generate_doc_snippets.py` to update the text files under `docs/snippets/` and the literal help block in `README.md`. The README cannot use a snippet include because the same file is rendered on PyPI.
- Use `docs/scripts/generate_snippet.py --format svg` for terminal output shown in documentation pages.
- Use `--format txt` only when a new searchable text snippet is required.

The capture options must come before `anta`:

```bash
uv run --extra cli python docs/scripts/generate_snippet.py \
  --format svg \
  --max-results 5 \
  anta ...
```

`--max-results` limits NRFU results before a report is rendered. Use it for long table, text, or JSON examples, but omit it when every result is intentionally visible, such as a small grouped report or a CSV/Markdown example. `--max-lines` limits recorded terminal lines while preserving the final status line; use it for verbose commands whose output is not backed by a `ResultManager`.

The script prints the path to the generated file. The filename is derived from the complete ANTA command, so update the Markdown image reference if the command changes. Do not manually edit generated SVG content.

## Load the documentation lab

Private lab files live in the main checkout's ignored `.personal/` directory so they are available to stacked worktrees without being committed. Resolve that directory from Git's common directory, load the environment, and verify the expected inputs before connecting:

TODO: Make these fixtures available to maintainers so snapshots can be regenerated from any environment and potentially automated in CI.

```bash
ANTA_PRIVATE_DIR="$(cd "$(git rev-parse --git-common-dir)/.." && pwd)/.personal"

test -f "$ANTA_PRIVATE_DIR/doc_env"
test -f "$ANTA_PRIVATE_DIR/doc_inventory.yml"
test -f "$ANTA_PRIVATE_DIR/doc_catalog.yml"

set -a
source "$ANTA_PRIVATE_DIR/doc_env"
set +a
```

Run the capture commands from the worktree root. For example:

```bash
uv run --extra cli python docs/scripts/generate_snippet.py \
  --format svg \
  --max-results 5 \
  anta \
  --inventory "$ANTA_PRIVATE_DIR/doc_inventory.yml" \
  --catalog "$ANTA_PRIVATE_DIR/doc_catalog.yml" \
  nrfu --tags leaf table
```

Use the command displayed in the target documentation page as the source of truth. Match its device, tag, catalog, and report options exactly. Do not regenerate PSIRT snapshots unless the PSIRT lab is available and you have confirmed its expected advisory state.

## Regenerate README animations

The animated README examples are recorded as timestamped [asciinema](https://asciinema.org/) casts and converted locally to GIF with [agg](https://docs.asciinema.org/manual/agg/). Install asciinema 3.2.1 and agg 1.9.0; the generation and rendering scripts reject other versions to avoid output drift. Then load the documentation lab as described above. Export the private documentation environment so the recording shell inherits the inventory and credentials without showing them:

```bash
source "$ANTA_PRIVATE_DIR/doc_env"

bash .github/asciinema/generate.sh nrfu
bash .github/asciinema/generate.sh psirt
```

The NRFU recording runs a bare `anta nrfu` command against all eight documentation devices and a compact showcase catalog selected from `examples/tests.yaml`. The explicit allowlist is tracked in `.github/asciinema/prepare_nrfu_catalog.py`; the source example catalog is never modified. Keep the selection fast and visually varied—the animation is not intended to demonstrate catalog coverage. The cast filter removes warning/error noise, initially shows one success and one failure row, pauses for readability, then rapidly prints the remaining real table rows and lets the terminal scroll naturally. Its 22-row canvas keeps the settings, startup INFO logs, live progress, and initial table visible together. The PSIRT recording runs the complete built-in advisory catalog on an 18-row canvas, captures its logs and Markdown-report terminal flow, and removes the generated `psirt.md` from its temporary working directory. Both recordings enable privileged execution so the catalogs can run without privilege-error noise. Rich file hyperlinks are removed from both casts so local worktree paths are not committed.

Silent intervals are capped at 0.5 seconds in both the cast metadata and local GIF conversion. NRFU renders at 2x speed and its progress phase is normalized to two visible seconds. PSIRT renders at normal speed, including the typed command, with its progress phase normalized to 4.5 seconds. These fixed timings prevent lab performance from controlling either GIF's duration. The cast files are committed alongside the generator, so either GIF can be rendered again without lab access:

```bash
bash .github/asciinema/render.sh nrfu
bash .github/asciinema/render.sh psirt
```

The workflow never uploads recordings or generated images. If PSIRT capture validation fails, `generate.sh` exits before overwriting the committed `.cast` file or GIF, so the last good artifacts remain in the tree.

Review both GIFs for legibility, spinner/progress motion, the final result or saved-report message, and accidental disclosure before committing them. Keep `docs/imgs/anta-nrfu.svg`: published PyPI releases reference that filename even after the README moves to the GIF.

## Documentation-only custom tests

The custom-test example is reproducible with the committed package under `docs/fixtures/`; it does not require installing a public Python package. Add that directory to `PYTHONPATH` only for the capture command:

```bash
PYTHONPATH=docs/fixtures uv run --extra cli python docs/scripts/generate_snippet.py \
  --format svg \
  --max-results 5 \
  anta \
  --inventory "$ANTA_PRIVATE_DIR/doc_inventory.yml" \
  --catalog docs/snippets/custom-tests-catalog.yml \
  nrfu --device dc1-spine1 text
```

Keep this implementation detail in maintainer instructions or Markdown source comments; the public custom-test page should explain how custom tests work, not how ANTA's documentation fixture is configured.

## Review and validate

Before committing a regenerated snapshot:

1. Compare the snapshot with the command and surrounding explanation on the page.
2. Confirm the capture contains the command header and final outcome, uses reasonable result or line limits, and does not expose passwords, tokens, private addresses, or unrelated environment details.
3. Reference local SVGs with `class="img_center"`, `loading=lazy`, and the established page width.
4. Remove report files produced only as command side effects, but keep the generated SVG under `docs/imgs/`.
5. Check `git status` and the diff to ensure `.personal/`, generated reports, and `site/` are not staged.

Run the focused tests and documentation checks:

Before running the strict documentation build, commit any new Markdown pages and ensure the checkout has full Git history. Pages without Git history cause the strict build to fail. See [Testing documentation](../docs/contribution.md#testing-documentation) in the contribution guide.

```bash
uv run --no-default-groups --extra cli --group test pytest tests/docs/test_generate_snippet.py tests/docs/test_doc_output_examples.py tests/docs/test_asciinema.py
prek run --files <changed-file> [<changed-file> ...]
uv run --group doc zensical build --clean --strict
```
