# mortheva

**Game interface and art direction, led by a visual thesis and verified with numbers.**

A design system for game UI: a visual thesis and focal hierarchy before palette
selection, HUD and menu surfaces, art direction, colour and
typography, motion and feedback, 10-foot sizing, controller input parity, and an
accessibility conformance register that survives a certification review.

Two ideas hold it together:

- **The player is inside the work, not visiting a page.** Every surface is an
  object in the fiction — a menu is a dossier cover, a HUD is a desk kit, a board
  is a cork board.
- **Direction before data.** Thalia starts from the intended player feeling and
  the visual idea that carries it. Searchable palettes and patterns test and sharpen
  that direction; they do not replace the art-direction decision.
- **Every number is measured, not asserted.** Contrast ratios are computed by a
  build script that fails when a palette breaks its floor. A type floor is a
  fraction of screen height at the reference resolution, because "12px" with no
  reference is a rejection waiting to happen.

<p align="center">
  <img src="assets/mortheva-banner.jpg" alt="Mortheva - Game Design System" width="100%">
</p>

| File | Goes to | What it is |
|---|---|---|
| `skills/mortheva/SKILL.md` | `<config>/skills/mortheva/SKILL.md` | The skill: visual thesis, hard rules, workflow, gate, DoD |
| `skills/mortheva/references/modes.md` | `…/references/modes.md` | The four game surfaces, and the nine lines each declares |
| `skills/mortheva/references/craft-floor.md` | `…/references/craft-floor.md` | The quality floor and the defaults to refuse |
| `skills/mortheva/references/conformance.md` | `…/references/conformance.md` | Register contract, the four review killers, the type floor table |
| `skills/mortheva/references/engine-laws.md` | `…/references/engine-laws.md` | Verified FigCraft laws and the mock gate |
| `skills/mortheva/references/commands.md` | `…/references/commands.md` | Command shapes, so no catalogue reads are needed |
| `skills/mortheva/data/*.csv` | `…/data/` | Art directions, palettes, type pairings, HUD patterns, rules, register |
| `skills/mortheva/scripts/` | `…/scripts/` | `search.py` (the query tool), `build_data.py` (rebuilds the data), tests |
| `agents/thalia.md` | `<config>/agents/thalia.md` | The director agent: reads and decides, never writes |

## Install

### Any agent — the skill

```bash
npx skills add FerrDxD/mortheva             # install the skill
npx skills add FerrDxD/mortheva --list      # inspect before installing
npx skills add FerrDxD/mortheva -a codex    # target one agent
```

The CLI copies the whole skill folder, so `references/`, `data/`, and `scripts/`
travel with `SKILL.md` — the search tool works straight after installing.

> **Heads up:** `npx skills add` installs the skill only. The `agents/thalia.md`
> director profile travels with the OpenCode bundled installer below and the Claude
> Code plugin route — on Codex, Gemini CLI, and Cursor you get the skill without
> Thalia.

### Thalia alone

```bash
npx . --agent-only          # or: node bin/install.js --agent-only
```

Installs `agents/thalia.md` only, with the same rules: refuses to overwrite (exit
`2`, then `--force` with a `.bak`), and `--verify` / `--uninstall` work on that scope.

### OpenCode — bundled installer

```bash
npx .                       # or: node bin/install.js
```

Installs the skill (18 files, data and scripts included) **and** the Thalia agent
into an OpenCode config directory. Flags: `--force`, `--verify`, `--uninstall`,
`--agent-only`, `--dest <dir>`.

Destination: `$OPENCODE_CONFIG_DIR`, else `$XDG_CONFIG_HOME/opencode`, else
`~/.config/opencode` — the same layout on Windows and Unix. OpenCode picks skills
up live; a new agent may need `/reload`.

### Claude Code — native plugin

```
/plugin install mortheva@mortheva
```

`.claude-plugin/plugin.json` declares both the skill and the agent.

## Using the search tool

Run from the installed skill directory:

```bash
python scripts/search.py "<2-5 terms>" --domain <art|palette|type|hud|rule|conformance|engine>
python scripts/search.py "<genre> <mood> <keywords>" --design-system -p "<Project>"
```

- One dominant intent, 2–5 meaningful terms.
- A 0-result is never dressed as data: the script exits non-zero and prints no
  rows. Retry once narrower, or with an explicit domain.
- Contrast in `palettes.csv` is **computed, not asserted**. `scripts/build_data.py`
  fails the build if any palette breaks its floor (primary/metadata ≥ 4.5:1,
  accent/danger ≥ 3:1). Never hand-edit a ratio.
- Dials tune `--design-system`: `--variance 1-10`, `--motion 1-10`, `--density 1-10`.

## Requirements

- Python 3.x for `scripts/search.py`, `scripts/build_data.py`, and the tests.
- Node ≥ 22.20 for `npx skills`; Node ≥ 16 for the bundled installer.
- The skill installs without FigCraft, but builds need it: the FigCraft desktop
  app with its MCP server (127.0.0.1:7979 by default).

## What the skill contains

- **Visual thesis** — player feeling, authored visual idea, focal hierarchy, and
  semantic color/material roles before palette search. Open briefs compare three
  genuinely different routes; pinned briefs are articulated without redirection.
- **Hierarchy review** — primary/secondary/tertiary focal targets, their visual
  mechanisms and accent scopes; screenshot checked against the intended order at
  both reference and thumbnail/10-foot views.
- **Route choice** — open briefs compare three distinct directions against shared
  criteria declared up front, including trade-offs and reversal conditions; pinned
  aesthetics are explained without forced alternatives or arbitrary scores.
- **Color and readability** — semantic color roles per surface plus a measured ledger
  for actual text/background pairs, states, and derived plates; local fixes preserve
  the palette's visual intent while respecting existing contrast floors.
- **Modes** — the four game surfaces (Menu/Persuade, HUD/Operate, Narrative/Read,
  World/Experience) and the nine lines every surface must declare.
- **Craft floor** — checks on the built result (contrast, type floor, 10-foot
  targets, input parity, motion safety, safe area, scale steps, baked text) and the
  category defaults to refuse.
- **Conformance register** — requirement, standard, applies, how, evidence, owner,
  status; no blank cells, no `OPEN` without an owner.
- **Searchable data** — 12 art directions, 14 palettes with computed contrast,
  10 type pairings, 14 HUD patterns, 29 game UX rules, a 25-row conformance
  register, 12 verified engine laws, 5 derived plates with both modes.
- **Engine laws** — component properties, reads, design review, creation traps,
  and the mock gate.

## Repository layout

```
skills/mortheva/
  SKILL.md                  the skill
  references/               modes · craft-floor · conformance · engine-laws · commands
  data/                     art directions · palettes · types · HUD patterns · rules · register · plates · engine laws
  scripts/                  search.py · build_data.py · tests/
agents/thalia.md            the director agent (OpenCode + Claude Code plugin)
bin/install.js              OpenCode installer (no dependencies)
```

## Verify an install

```bash
node bin/install.js --verify                                  # files match the package
python skills/mortheva/scripts/tests/test_search.py            # the data contract still holds
```

## License

Apache 2.0. See `LICENSE`.
