# Modes — the four game surfaces

A game's interface is four surfaces with four different jobs. Naming the surface first is what stops a menu from being built like a dashboard and a HUD from being built like a landing page.

Choose the surface from the *moment the player is in*, not from the product, and persist it in the design doc header. A horror game's storefront page is still Persuade; its tutorial overlay is Read.

| Surface | The player is… | Success looks like | Rules that dominate |
|---|---|---|---|
| **Menu / Persuade** | deciding and entering | the mood sells, the choice is obvious | diegetic object, focus band, input parity, one authored entrance |
| **HUD / Operate** | acting inside the world | never blocking the play area, instant read | 10-foot sizing, feedback ≤ 100 ms, no overlap of the action space |
| **Narrative / Read** | reading and understanding | the document owns the centre, the HUD lives in margins | type floor, text column ≤ 66 ch, subtitle spec, plate contrast |
| **World / Experience** | inside the world | the interface recedes, the world leads | material rule, lamp and darkness, motion safety, no chrome |

## What each surface must declare

Every surface in the design doc carries these eight lines. A missing line is an unfinished surface, not a detail for later.

1. **Material system** — one material system per plate (cork field *and* its fastening system, paper *and* its pin, desk *and* its drawer). Two plates never share one material.
2. **Sizing basis** — everything as % of screen height at the reference resolution, with the px equivalent.
3. **Safe-area box** — 93 / 90 / 5% drawn, or the runtime inset rule if the platform API is confirmed.
4. **Input map** — PC keys *and* pad buttons for every affordance, with focus order.
5. **Feedback timing** — the three channels and their milliseconds.
6. **Scale steps** — what converts at 125 / 150 / 200%.
7. **Accessibility path** — reduced motion, colour safety, non-visual alternative, tolerance toggles.
8. **The authored moment** — the one moment that sells the world, with its own timing. A 100 ms acknowledge is not it.
9. **The invented fact** — what you assumed, with an owner who can confirm it.

## Crossing surfaces

- **A surface may cross modes; declare it.** A case board is Menu by placement but carries readable cards that obey the Narrative floor. Declare the primary mode, write the crossing note, and **obey the stricter floor**. The mode table never overrides a readability floor.
- **The HUD must never cover the action space.** Reserve the play area as a box on every mock; chrome lives in the margins. If the brief demands overlay, the overlay is the *focus* moment, not the default.
- **Focus mode is a hold, not a toggle that can trap.** Release restores; the fade is instant (≤ 80 ms) under reduced motion.
- **A menu is an object in the fiction.** A dossier cover, a locker door, a case file. If the menu could be a webpage, the art direction is not finished.
- **The world's darkness is free; the reading surface is not.** Split the layer explicitly and measure the reading surface only.
- **The acknowledge and the reveal are two timings.** Every action answers in three channels within 100 ms; an authored reveal (a 400 ms wipe, a 300 ms tear) is its own moment with its own number. Never describe them as one.

## Anti-crossing

- One plate borrowing another plate's material (a glass menu inside a paper world).
- A HUD sized for a mouse and retro-fitted for a pad.
- A narrative surface with a fixed-width text box (the column must grow with UI scale).
- A world overlay that persists after the moment that earned it.
- A single "45px feel" number doing the work of both the acknowledge and the reveal.