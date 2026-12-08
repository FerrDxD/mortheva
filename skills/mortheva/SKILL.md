---
name: mortheva
description: >-
  Use when designing, reviewing, or building the interface and visual direction of a game
  - HUD, menus, document/narrative screens, case boards, art direction, colour and typography
  systems, game accessibility conformance, and FigCraft mocks of game UI. Also use when a game
  UI reads like a website (glass panels, hero metrics, landing-page layouts), when a team needs a
  design bible and a mock they can argue with, or when an accessibility plan must survive a
  console/platform certification review.
license: Apache-2.0
compatibility: Requires Python 3.x for scripts/search.py and scripts/build_data.py, and the FigCraft desktop app with its MCP server (127.0.0.1:7979 by default) for builds.
metadata:
  author: Maulana Ferdi
  version: "1.4.0"
---

# Mortheva

Game interface and art-direction design system, built from two disciplines that were proven on the web and re-grounded for games: **authored visual direction** (a thesis and hierarchy before palette selection), **craft floor** (verify by looking, refuse the category's defaults, the brief wins), and **searchable design intelligence** (one query contract, computed numbers, a conformance register with owners).

**Core principle: the player is inside the work, not visiting a page.** Every surface is an object in the fiction, and every number is measured — contrast computed, timings in milliseconds, sizes as a fraction of screen height.

## The five hard rules

These are the contract. They are not style preferences.

1. **The interface is diegetic.** A menu is a dossier cover, a HUD is a desk kit, a case board is a cork board. If a surface could be a webpage, the art direction is not finished.
2. **Sizes are a fraction of screen height at the reference resolution, and console is the stricter floor.** Body ≥ 2.41% (26 px @ 1080p), interactive target ≥ 3%, with the px equivalent written beside it. The PC floors are lower (18 px / 36 px) and under-specify a pad. "12px" with no reference is a rejection waiting to happen.
3. **Input parity is law.** Every affordance names its PC key *and* its pad button. Controller focus is a first-class object with a ring, a dwell time and a scroll rule.
4. **The accessibility plan is a register, not a paragraph.** Requirement, standard, applies, how, evidence, owner, status — no blank cells, no `OPEN` without an owner.
5. **Verify by looking, then by number, then by the register.** A screenshot, a bounds read, an audit by id, and the conformance rows. Adjectives are not evidence.

## How to design

- **The brief wins.** Honour pinned aesthetics, eras, materials, fonts, and palettes even when they conflict with an anti-pattern. Redirecting a clear brief toward your taste is failure.
- **Thesis before tokens.** Before searching palettes or choosing a ready-made art-direction row, write a visual thesis for this game and screen: one sentence naming the intended player feeling, the visual idea that carries it, and the resulting focal hierarchy. Then give that thesis a visible consequence in composition, value, color roles, material, or type. A mood adjective without a design consequence is not a thesis. Search data verifies and informs choices; it must not choose the direction for you.
- **Make hierarchy deliberate and testable.** State the primary, secondary, and tertiary focal targets in the order the player should notice them. For each, name the visual mechanism that creates that rank (scale, position, value, color, shape, or whitespace) and what nearby elements must do to support it. Assign every accent a semantic role and a scope; decorative accent use is not a role. Before building, identify likely focal collisions and specify which target wins. In the rendered review, check the actual screenshot against that order at the reference scale and at a reduced thumbnail/10-foot view; if two levels compete or the order changes, revise the direction or mock rather than declaring hierarchy by intent.
- **Explore, then choose against declared criteria.** First classify the brief: open direction or pinned aesthetic. For an open brief, derive and write 2–4 decision criteria from the brief and screen purpose before comparing routes. Keep them concrete (for example, supports player orientation, sustains dread, or keeps dialogue dominant), and do not retrofit them to favor a preferred route. Then present exactly three materially different routes that vary the underlying visual idea—not merely hue. For each route state its thesis, dominant material/value structure, focal hierarchy and accent roles, strongest fit and weakest fit against each criterion, one material trade-off, and one risk. Compare all routes against the same criteria without numeric scores. Recommend one by naming the criteria it serves best and the cost accepted; explain specifically why each alternative loses. Record one plausible change in the brief or screen purpose that would reverse the recommendation. If the brief pins the aesthetic, do not invent or score alternatives: articulate the committed direction's visual logic, how it serves the brief, its material trade-off and risk, and any unresolved tension without redirecting it.
- **Rules are guardrails, not art direction.** Contrast, legibility, input, motion, and conformance floors are hard constraints. “Safe”, “neutral”, “balanced”, and “harmonious” are not default goals. When a preferred choice fails a floor, preserve the thesis and change the implementation mechanism (e.g. reading plate, boundary, or state encoding) before neutralizing the whole palette.
- **Use restraint with intent.** Strong art direction is not maximal saturation or more colors. Prefer a small palette with explicit roles, but allow the focal moment to break the quiet when the thesis earns it. No accent, texture, or contrast jump is decorative by default: name its job or remove it.
- **Give every color a role and scope.** For each surface, name the semantic job of every used color (including accent, danger/warning, muted, focus, and disabled roles where present), which elements/states use it, and which competing roles it must not impersonate. Color alone must not carry a required state distinction when the brief or conformance contract requires another signal.
- **Ledger contrast per surface and state.** For every required foreground/background pairing, record the actual reading surface or plate, element and state, content class (primary, metadata, large, or non-text/boundary), computed ratio, applicable floor, and pass/fail. Measure derived plates and materially different states independently; never inherit a ratio from a palette row. A palette-level ratio does not prove every surface pairing.
- **Split the art note from the readability floor.** The world is free to be dim; the reading surface is not. Measure the actual reading surface only. If a pair fails, change the smallest affected role, plate, boundary, or state encoding; record the correction and remeasure. A failed pair is not resolved by omitting it, averaging it with other pairs, or flattening the whole palette.
- **One material per surface.** Paper, desk, void, or a world object — never two on one plate.
- **Never cite a guideline ID you did not verify this session.** Name the standard and its scope, verify the number against the live document, and leave the cell blank when you cannot reach it.
- **Every invented fact has an owner.** Write the assumption register before the art direction, not after.

## Search — the numbers come from data, not from you

Run from the skill directory; keep your shell in the project by using the quoted absolute path.

```bash
python scripts/search.py "<2-5 terms>" --domain <art|palette|type|hud|rule|conformance|engine>
python scripts/search.py "<genre> <mood> <keywords>" --design-system -p "<Project>"
```

Contract — the same discipline that keeps a design honest:

- One dominant intent, 2–5 meaningful terms. Pick the **smallest** mode that fits.
- **A 0-result is never dressed as data.** The script exits non-zero and prints no rows. Retry once narrower or with an explicit domain; if it still fails, say it and label any general guidance as a fallback.
- **Contrast in `palettes.csv` is computed, not asserted.** `scripts/build_data.py` fails the build if any palette breaks its floor (primary/metadata ≥ 4.5:1, accent/danger ≥ 3:1). Never hand-edit a ratio in the CSV.
- Palette-row contrast validates only that row's listed colors; it does not certify derived plates, surface-specific pairings, alternate states, or non-text boundaries. Compute and record those actual pairs independently.
- Dials tune `--design-system`: `--variance 1-10` (art variance), `--motion 1-10` (juice), `--density 1-10` (HUD density).

## Workflow — and who owns each step

The skill spans two agents. **Thalia owns the direction (steps 0–4); Ophelia owns the build (steps 5–6).** That split is what keeps the numbers alive: a direction decided in prose and rebuilt from memory loses them.

0. **Assumption register** *(Thalia)*. Resolution, safe area, target consoles, locale, save model, horror-tolerance axes. Nothing is silently defaulted.
1. **Visual thesis and route choice** *(Thalia)*. Classify the direction as open or pinned. Before searching, write the game/screen thesis, focal hierarchy (primary/secondary/tertiary and each mechanism), and color/material roles. For an open direction, derive 2–4 brief- and surface-specific criteria before comparing exactly three materially distinct routes; compare every route against those same criteria, state evidence-linked fits and trade-offs, recommend one, explain why each alternative loses, and name a reversal condition. For a pinned direction, explain its visual logic, trade-off, and risk without formal alternatives. Record the selected route and rationale.
2. **Art direction research** *(Thalia)*. Use `--design-system` and targeted data searches to test and sharpen the chosen thesis. The art-direction row is a reference, never a substitute for the thesis. Take the compatible world rule, surface rule, motion rule and anti-pattern list; if a row conflicts with the brief or thesis, explain the conflict and preserve the brief.
3. **Surfaces** *(Thalia)*. For each surface in the brief, `--domain hud` for its pattern rows, then write the nine lines from `references/modes.md`. Show how the thesis and hierarchy survive on each surface.
4. **Craft floor** *(Thalia)*. Read `references/craft-floor.md` before signing the direction; `references/conformance.md` for the register contract. Diagnose any failed floor at the smallest affected role/surface; do not flatten the whole system to solve one local contrast problem.
5. **Conformance register** *(Thalia)*. `--domain conformance`, then fill the row cells. This is the direction's evidence, not a replacement for its visual argument.
6. **Mock** *(Ophelia)*. FigCraft, one document, `document:` pinned, saved. Engine laws and command shapes: `references/engine-laws.md`, `references/commands.md`.
7. **Gate** *(Ophelia, with Thalia looking)*. The FigCraft gate plus the register review. Thalia checks the rendered hierarchy and color roles against the thesis and whether the selected route's promised advantage survives the mock—not only layout, contrast, and completeness. If the evidence undermines the choice, DIRECTION-2 revisits the recommendation against the declared criteria. The parent dispatches each hop — Thalia and Ophelia do not call each other.

**The direction beats the builder's defaults.** A line in a Thalia direction block overrides a `hyperboreas` default on the same axis (type budget, grid, base sizes, contrast floors, font families, materials, radii). Ophelia's structural rules — one auto-layout root, explicit fills, component sets, the call discipline, the gate — are *how* to build, not *what*, and they hold.

## The direction block

Thalia's deliverable. Numbered, imperative, every line carrying its number. Ophelia executes it without re-deciding anything.

```text
GAME: <name> — <genre> — <surfaces> — PC + console?
ROUTE CHOICE: <open | pinned> — <criteria written before comparison, or pinned brief anchor>
  A <thesis> — materials/values <...> — focal hierarchy/accents <...>
    criterion fit <...> — trade-off <...> — risk <...>
  B <same fields>
  C <same fields>
  SELECTED <route> — serves <criteria + evidence> — cost accepted <...>
  REJECTED <route>: <criterion-based reason> · <route>: <criterion-based reason>
  REVERSAL: <brief/screen-purpose change that changes the recommendation>
  (For pinned: give the brief anchor, visual logic, trade-off and risk; omit A/B/C.)
ART: <row id> — world rule / surfaces / motion (the three strings, verbatim)
PALETTE: <row id> — semantic roles <role: hex — scope/elements/states>; row ratios are
         evidence for listed palette pairs only, not every surface/state pairing.
COLOR LEDGER (repeat per surface and relevant state; actual pairs only):
  <surface/state> — role <...> — element <...> — class <primary|metadata|large|non-text>
    foreground <name/hex> over <actual plate/background name/hex> — measured <ratio>:1
    floor <ratio>:1 — <PASS|FAIL> — if FAIL: local correction <...> → remeasure <...>
  derived plates and boundaries: independently measure each actual foreground/background
    pair against its applicable floor; never inherit a ratio from the palette row.
TYPE: <pairing id> — display <family> / body <family> / data <family>
      legibility pack: <built | not built> (XAG 101 requires a sans-serif option)
      floors: body ≥ <%> (<px>@<res>) · metadata ≥ <%> (<px>) · large ≥ <%> (<px>) · target ≥ <%> (<px>)
SURFACES:
  1 <name> — <primary mode; crossing if any> — material system / sizing basis /
    safe-area box / input map / feedback timing / scale steps / accessibility path /
    authored moment / invented fact
  2 …
INPUT: <PC keys and pad buttons per affordance; focus ring <%> (<px>), dwell <ms>,
       scroll-into-view rule>
TIMING: acknowledge ≤ <ms> in <channels>; authored reveal <ms> <easing>;
        reduced-motion profile ≤ <ms> crossfade or instant
SCALE: <steps>; fixed chrome converts <rail→drawer, dock→sheet>; safe-area <93/90/5>
ASSUMPTIONS: <A-nn — owner — resolution condition> (none = "none")
REGISTER: <n> rows · done <n> · design-level <n> · PARTIAL <n> · OPEN <n> · unverified IDs <n>
REJECTION RISKS (in order, each a locked spec or a gap with an owner):
  1 <risk> — <locked spec | gap + owner>
  2 …
```

A line without its number is a mood. Ophelia reports an unexecutable line as `PARTIAL` with the quoted words — never a silent substitution, and never a taste standing in for the director's decision.

## Definition of done

- [ ] Assumption register written, every invented fact with an owner.
- [ ] Visual thesis names the player feeling, visual idea, and focal hierarchy; the thesis has a visible consequence in the design.
- [ ] First/second/third attention order is explicit, with a distinct hierarchy mechanism for each; each accent has a named role.
- [ ] Each focal level names its supporting and subordinate elements; likely collisions have a stated winner and an adjustment path.
- [ ] If direction was open, three materially distinct routes were compared and one selected with rejection reasons; if pinned, the thesis explains the committed direction without redirecting it.
- [ ] For open direction, 2–4 criteria derived from the brief and screen purpose are recorded before route comparison; each route is compared against the same criteria with fits, trade-off, and risk, and the recommendation names evidence, accepted cost, rejection reasons, and a reversal condition. No numeric score substitutes for reasoning.
- [ ] For pinned direction, no ceremonial alternatives or scores are added; its brief anchor, visual logic, trade-off, and risk are explicit.
- [ ] Every used color has a semantic role and element/state scope per surface; focus, disabled, warning/danger, and muted roles remain distinguishable where applicable, and color is not the sole required state signal.
- [ ] The per-surface/state color ledger covers required foreground/background pairs on actual reading surfaces, with class, computed ratio, applicable floor, and explicit pass/fail; derived plates and non-text boundaries are measured independently.
- [ ] Failed ledger pairs have local corrections and are remeasured; none are omitted, averaged away, or used to neutralize the entire palette.
- [ ] Rendered review confirms color-role use and required-text legibility on the actual surface; world darkness does not excuse dim text.
- [ ] Art direction row cited by id, with its world/surface/motion rules in the bible.
- [ ] Every brief surface has the nine mode lines; no surface could be a webpage.
- [ ] The direction block is numbered and every line carries its number.
- [ ] Contrast ledger has no unresolved failing pair; each actual required pairing is independently measured and meets its applicable floor.
- [ ] Type floor as % of screen height and px, at the reference resolution, in the spec — and it is the **console** floor for a console-first title (body ≥ 2.41%, large ≥ 4.81%).
- [ ] Input map shows PC **and** pad on every affordance; focus spec has numbers.
- [ ] Timing table in ms; feedback answers in three channels within 100 ms.
- [ ] Motion safety locked: ramp ≥ 400 ms, ≤ 3 Hz, reduced-motion profile, toggles with safe defaults.
- [ ] Scale steps 100/125/150/200% with the conversion rule for fixed chrome.
- [ ] Non-visual path designed for every spatial puzzle, as a component spec.
- [ ] No baked readable text; expansion budget +40% measured on a mock frame.
- [ ] Conformance register: no blank cells, no `OPEN` without owner + resolution condition.
- [ ] Every cited standard verified this session, or the ID cell left blank and marked.
- [ ] FigCraft gate passed: screenshot seen, bounds numbers, audit score by id, assert result (a throw with the refusal rationale for each rule driving the score), dark mode — and for a dark-first title the second mode is High Contrast, audited, because the base mode cannot surface 1:1-on-white pairs.
- [ ] Visual review names the actual primary/secondary/tertiary focal points in the screenshot, checks their order against the thesis at reference and thumbnail/10-foot views, and flags competing accents or unexplained hierarchy shifts; a clean layout alone does not pass.
- [ ] *(Ophelia)* Override line reported: which `hyperboreas` defaults the direction overrode, and to what values.
- [ ] *(Ophelia)* Every unexecutable direction line is `PARTIAL` with the quoted words — never a silent substitution.
- [ ] The mock saved and exported; an engine-law violation is reported, not absorbed.

## Red flags

Stop and fix if you catch yourself doing any of these:

- A glass panel over paper, or a productivity HUD clone.
- A menu that could be a webpage.
- "12px" with no reference resolution, or "44px touch target" on a 10-foot screen.
- An affordance with a pad hint but no key, or a key but no hint.
- A contrast claim with no number, or a number the data does not support.
- A spatial puzzle flagged PARTIAL with an owner and no component spec.
- Flashing described in prose instead of a locked spec with a frame-diff gate.
- Fixed chrome that only fits at 100%.
- A guideline number quoted from memory.
- An assumption absorbed into the design instead of the register.
- One easing for every transition, or a spring where ease-out was the rule.
- A screenshot you did not look at before claiming the mock is done.
- A guideline number quoted from memory — the ID must be verified this session or the cell stays blank and marked.
- A "feel" number doing the work of both the 100 ms acknowledge and the 400 ms reveal. They are two timings.

## Report template

```text
GAME: <name> — <genre> — <surfaces>
ART: <row id from art-directions.csv> — world rule / surfaces / motion
PALETTE: <row id> — surface <hex> · ink <hex> <ratio>:1 · metadata <ratio>:1 · accent <ratio>:1
TYPE: <pairing id> — display <family> / body <family> / data <family> · legibility pack <built|not built>
ASSUMPTIONS: <id — owner> (none = "none")
CONFORMANCE: <n> rows · done <n> · design-level <n> · PARTIAL <n> · OPEN <n> · unverified IDs <n>
TOP REJECTION RISKS: <the 4, in order, each with its locked spec or its gap>
MOCK: <file> · root <id> <w>×<h> · sections <n> · audit <score> <h>/<m>/<l> · assert <ok|throw>
COST: <figcraft calls> calls · <kb> KB read · <n> catalogue reads · <n> engine-law violations encountered
```

If you cannot fill a line, the work is not finished.

## References

- `references/modes.md` — the four surfaces and the nine lines every surface declares.
- `references/craft-floor.md` — the quality floor, the checks on the built result, and the defaults to refuse.
- `references/conformance.md` — the register contract, the standards honesty rule, the four review killers, the type floor table, the tolerance register.
- `references/engine-laws.md` — verified FigCraft laws (component properties, reads, design review, creation traps) and the mock gate.
- `references/commands.md` — every command shape this skill uses, the tool-vs-command split (`node.get` vs `get_node`), and the keys that are not fields. Read it instead of calling `list_commands`.
- `data/` — art directions, palettes (contrast computed), type pairings, HUD patterns, game UX rules by priority, the conformance register. `scripts/search.py` searches it; `scripts/build_data.py` builds it and fails on a contrast-floor breach; `scripts/tests/test_search.py` guards the contract.

## Origin

Built from the two disciplines that produced this merge, both written for the web and re-grounded for games: the **craft floor and mode discipline** of an interface-design skill (verify by looking, refuse the category's defaults, the brief wins over taste) and the **query contract, computed numbers and conformance register** of a UI/UX design-intelligence skill (one dominant intent, never present a 0-result as data, contrast computed rather than asserted). What neither carried — 10-foot sizing, controller focus as an object, motion-safety as a locked spec, the conformance register with owners — is what Mortheva adds.
