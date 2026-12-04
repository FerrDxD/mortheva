# Conformance register

The accessibility plan is a deliverable with owners, not a paragraph. `data/conformance.csv` is the register; this file is the contract for filling it and for the four things that decide whether a design survives review.

## The register contract

Every row is: `requirement | standard | applies | how satisfied | evidence | owner | status`.

- **`applies`** is `yes`, `pending platform`, `pending locale`, `pending counsel`, or `no` with a reason. "Maybe" is not a value.
- **`how`** is a mechanism (crossfade ≤ 80 ms, drawer conversion), never an intention.
- **`evidence`** is an artifact a reviewer can read: a mock frame, a matrix, a CI gate. "We will test it" is not evidence.
- **`owner`** is a named human role, not the team. The design lead cannot own a runtime capture.
- **`status`** is one of `done`, `design-level done`, `PARTIAL`, `OPEN`. Design-level done means the design specifies it and the build has not yet proven it.

A review-ready register has **no blank cells and no `OPEN` without an owner and a resolution condition**.

## Standards, and the honesty rule

Name the standard and its scope; never quote a guideline number you did not verify this session.

- Xbox Accessibility Guidelines — console conformance. Verify the goal/topic number against the live document before citing it.
- PlayStation Accessibility feature set — controller, screen reader, subtitle, contrast platform features. Verify per target.
- European Accessibility Act / EN 301 549 — scope determination for game software belongs to publisher counsel; record the question, do not answer it.
- WCAG 2.2 — applies to game UI text and controls by analogy; cite the criterion, not a WCAG level as a certification claim.

If you cannot reach the live document (offline, paywalled), say which standard you are applying by name, leave the ID blank, and mark the row `OPEN - ID unverified`. A fabricated ID is a worse defect than a missing one.

## The four review killers

These are what a reviewer rejects first. Each is a **locked spec**, not a note in the doc.

1. **Flash and photosensitivity.** Blackouts ramp ≥ 400 ms, alternation ≤ 3 Hz, no full-screen alternation, the toggle default **off**. Evidence is a frame-diff gate in CI, not a sentence.
2. **The reference unit.** "12 px" is meaningless until the reference resolution and the %-of-screen-height floor are written into the publisher spec. Write body ≥ 1.9% of screen height at 1920×1080 reference, with the px equivalent, and get the producer to confirm.
3. **Dim atlas text.** Measure the *reading surface*, not the world. The world is free to be dim; any text a player must read is not.
4. **Spatial puzzles with no non-visual path.** A string board must be browsable as text. Design the linear alternative as a component with a spec, not as a note with an owner.

## The type floor as a fraction

Absolute px is the second thing a reviewer rejects, because every platform reads it against you. Express the floor as a fraction, then give the px at the reference.

**Console is the stricter floor, and a console-first title obeys it.** Verified live against XAG 101: console 1080p minimum body height is **26 px = 2.41% of screen height**, and console large-scale is **52 px = 4.81%**. The PC numbers are lower (18 px / 36 px), so a PC-derived floor under-specifies every string on a pad. Take the console row for console-first, the PC row for mouse-only, and state which one the spec uses.

| role | console % (px) | PC % (px) | contrast floor | note |
|---|---|---|---|---|
| body / readable | ≥ 2.41% (26 px @1080) | ≥ 1.67% (18 px @1080) | 4.5:1 | XAG 101 minimum body height |
| metadata / hints | ≥ 1.85% (20 px @1080) | ≥ 1.3% (14 px) | 4.5:1 | must clear the reading floor |
| large / display | ≥ 4.81% (52 px @1080) | ≥ 3.33% (36 px) | 3:1 | XAG 101 large-scale; changes which floor applies |
| interactive target | ≥ 3.0% (32 px) | ≥ 3.0% (32 px) | 3:1 boundary | 6% at 200% |

Scale steps multiply these. At 200% the console body is 52 px = 4.81% — which is why the target row and the conversion rule must be read together: a 3-slot dock plus hints inside a 972 px production box is only satisfiable because the rail converts to a drawer and the dock to a bottom sheet.

## Two XAG corrections the floor creates

- **Tracking.** Per-role tracking (classification label +20, stamp +8) applies to **one- and two-line labels**, which XAG 101 exempts. A text block of three lines or more takes letter spacing ≥ 0.12× its font size. Body copy gets 0 per-role tracking *and* the XAG minimum.
- **Alignment.** Body copy is left/right aligned per the player's language preference, never centred and never fully justified (XAG 101). Centre is for stamps, titles and one- to two-word labels only.

## Dark-first games

A dark-first title has no "Dark" second mode. Name the second mode `High Contrast` and run the prescribed mechanism anyway — `variable.setMode {ids:[page]}` → screenshot → `design.audit {ids:[root], modes:{"<collection>":"High Contrast"}}` → switch back. The High-Contrast audit is **mandatory, not optional**: a measured run used it to catch two 1:1 text-on-white pairs that the base mode structurally cannot surface, plus a hairline token that had to invert on white card stock.

## The tolerance register

Horror tolerance is an accessibility axis, not a master slider. Each row has a safe default:

| axis | default | note |
|---|---|---|
| full-screen flashes | off | any sting sits behind this |
| sound stings | on at reduced level | duplicated visually |
| camera shake / drift | off | reduced motion already covers it |
| redaction reveal | on | never gates a required clue |
| jump-scare luminance ramp | ≥ 400 ms | measured, not copied |