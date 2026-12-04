# Contributing to mortheva

Thanks for helping. This repo has more moving parts than a skill usually does, because
the numbers are code: the palette contrast ratios, the type floors, and the
conformance register are generated, not typed.

Coupled surfaces: the skill, its references, the `data/` CSVs, the `scripts/` that
build and search them, the Thalia agent, the OpenCode installer, and the install
manifests. A change in one usually needs a matching change in another.

## Before you start

- Python 3.x for `scripts/search.py`, `scripts/build_data.py`, and the tests.
- Node.js ≥ 16 for `bin/install.js`; Node.js ≥ 22.20 for `npx skills`.
- No dependencies, no build step, no network access at runtime.
- Work from a clone; keep `main` as the default branch.
- **Commit identity:** let the global git config apply
  (`FerrDxD <kaptengaming67@gmail.com>`). Do not set a repo-local `user.name` /
  `user.email` — commits made with an unlinked email are not attributed to the
  GitHub account and disappear from the contributors list.
- **Do not run `bin/install.js` before `package.json` exists** in the repo root.
  Without it, Node resolves the nearest `package.json` above it; if that file has
  `"type": "module"` the installer is loaded as an ES module and dies with
  `ReferenceError: require is not defined`. The repo's own `package.json` is what
  pins CommonJS.
- **Never edit a payload file through PowerShell.** Windows PowerShell 5.1 reads and
  writes non-ASCII as ANSI: it adds a BOM that breaks the installer's shebang and
  double-encodes em-dashes into `â€"`. Use a byte-safe copy (`Copy-Item`, or Python
  with `encoding="utf-8", newline=""`), then verify with Python — the console
  renders the same bytes as garbage.

## Where things live

| Path | Change it when |
|---|---|
| `skills/mortheva/SKILL.md` | Hard rules, workflow, gate, DoD. Source of truth. |
| `skills/mortheva/references/modes.md` | The four surfaces, the nine lines each declares. |
| `skills/mortheva/references/craft-floor.md` | The quality floor, the checks, the defaults to refuse. |
| `skills/mortheva/references/conformance.md` | The register contract, the type floor table, the review killers. |
| `skills/mortheva/references/engine-laws.md` | Verified FigCraft laws, the mock gate. |
| `skills/mortheva/references/commands.md` | Command shapes. |
| `skills/mortheva/data/*.csv` | **Only via `scripts/build_data.py`.** Never hand-edit. |
| `skills/mortheva/scripts/build_data.py` | The data's source of truth — palettes, rules, register, engine laws. |
| `skills/mortheva/scripts/search.py` | The query contract, the domains, the design-system mode. |
| `skills/mortheva/scripts/tests/` | The data contract tests. |
| `agents/thalia.md` | The OpenCode director agent profile. |
| `bin/install.js` | Installer behaviour or its payload lists (`SKILL_PAYLOAD`, `AGENT_PAYLOAD`). |
| `package.json` | npm metadata, `files`, version, scripts. |

## The data is generated

`data/*.csv` are build artifacts of `scripts/build_data.py`:

```bash
python skills/mortheva/scripts/build_data.py    # rebuild; FAILS on a contrast-floor breach
```

Rules for editing the data:

- **Edit the generator, never the CSV.** Hand-editing a CSV is overwritten on the
  next build and silently drifts from the floors.
- **Contrast is computed.** `palettes.csv` carries WCAG relative-luminance ratios
  computed at build time. The build exits `1` when any palette breaks its floor
  (primary/metadata ≥ 4.5:1, accent/danger ≥ 3:1) — that gate is the point.
- **Add a mode-2 value with the plate.** `derived-plates.csv` needs both
  `hex_night` and `hex_highcontrast`: a boundary or focus token that clears on one
  mode and not the other is a defect, and the first version of this data had exactly
  that bug (a white boundary on a white plate, 1.00:1).
- **A new data file needs three updates:** `SKILL_PAYLOAD` in `bin/install.js`,
  `files` in `package.json`, and the repository layout in `README.md`.

## Skill authoring rules

- `SKILL.md` must keep valid YAML frontmatter. `name` matches the folder name;
  `description` is 1–1024 characters and is a **pure trigger**: it starts with
  "Use when…" and never summarizes the skill's workflow, because an agent that
  reads a workflow summary follows it instead of reading the skill.
- If `description` spans lines, use a folded scalar (`>-`). An unquoted
  `description: … glass panels: hero metrics …` is a YAML parse error and
  `npx skills add` skips the skill entirely.
- Keep the skill host-neutral: host packaging belongs in manifests or the installer.
- Keep `SKILL.md` under ~500 lines; move detail into `references/`, one level deep.
- Follow the existing style: imperative steps, hard rules, rationalizations, and an
  evidence-based verification section.

## Versioning

Bump in lockstep when skill content, data, or install behaviour changes:

- `package.json` → `version`
- `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`
- `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`
- `plugin.json`
- `skills/mortheva/SKILL.md` → `metadata.version`

## Checks before opening a PR

```bash
npm test                                                 # installer dry-run + data contract tests
node bin/install.js --verify --dest <temp>               # installed files match the package
node bin/install.js --agent-only --dry-run               # agent-only scope still works
python skills/mortheva/scripts/build_data.py              # data rebuilds, floors hold
python skills/mortheva/scripts/tests/test_search.py       # the search contract holds
npx skills add . --list                                  # discoverable by the skills CLI
npm pack --dry-run                                       # manifests, data, scripts are in the package
git diff --check                                         # no whitespace errors
```

Also parse every JSON manifest, keep `SKILL.md` frontmatter valid, and confirm the
installer's payload matches the files on disk. No generated files or secrets
(`node_modules/`, `.smoke*/`, `*.bak`, `__pycache__/`, `*.pyc`, `skills-lock.json`, `.env`).

## Commits and PRs

- Conventional Commits: `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`,
  `perf:`. One logical change per commit.
- Do not rewrite or force-push `main` without explicit approval.
- In the PR description, name the install surface affected (universal skills CLI,
  Codex, Gemini CLI, Claude Code, OpenCode) and the checks you ran.

## License

By contributing you agree that your changes are licensed under Apache 2.0. See
`LICENSE`.