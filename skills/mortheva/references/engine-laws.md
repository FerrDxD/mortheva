# Engine laws (FigCraft, verified)

Every row below was verified against the engine's catalogue or observed in a real build. They are free to you; the builds that found them paid for them.

Read `references/commands.md`-style shapes from the search instead of guessing. Two builds measured here used **zero** unfiltered catalogue reads after these laws were written down.

## The document is pinned or it is wrong

Every call takes `document: <id>` (from `file.new`'s `{index}`, `file.open`'s result, or `doc.list`). An unpinned call acts on the **front tab**, and the front tab flips when another file comes forward. One measured run built a whole page tree inside the wrong document and spent 45 calls repairing it. Save after the foundation batch and again after the page tree — an unsaved document that closes is gone.

## Component properties

| Law | Consequence |
|---|---|
| `instance.setProperties {ids?, properties{variant: value}}` sets **variant and text** properties in one call | Every component property change goes here. Never `node.set` text on an instance. |
| `edit.duplicate` on a **main** component gives an instance; duplicating a **variant** layer makes a new variant that loses its property bindings | Duplicate the set (or `instance.create`) and set properties; never copy variant layers. A build lost row text exactly this way. |
| `component.createSet {ids:[frames]}` makes each layer a component in one call, variants `Property 1=<layer name>` | Name the variant frames by value (`Primary`, `Stamp Neutral`) — a frame named `Variant=Primary` yields `Property 1=Variant=Primary`. |
| `createSet` leaves three artifacts: name `Component 1`, a `#9747FF` stroke, `cornerRadius 5` | Strip all three in the same batch and rename the property with `component.editProperty`. |
| `combineVariants` does not split an `A=B` variant name | Two dimensions become one property with the combined options; `addProperty {type:"variant"}` adds a second property but with a single `Default` option. |

## Reads

| Law | Consequence |
|---|---|
| `node.get {id, fields?, outline?}` — no `ids`, no `depth` | A subtree read is the **tool** `get_node {id, depth, fields}`. The command cannot do depth. |
| `fields` is exact; an unknown key is an error; `sizingH`/`sizingV` are not fields | Ask for 3–5 fields. `["name","type","absoluteBounds","layout","sizing"]` is the bounds set — dropping `name` or `type` makes the instance-parity checks pass vacuously. |
| A full `inspect_document` returned 9–27 KB and truncates anyway | Two per build maximum; the same inventory with `fields:["name","type"]` is ~2 KB. |
| `object.resizeToFit {ids:[root]}` can override `sizingH` | It shrank a 1440 root to 1280 in one measured run. Re-measure after it and restore the brief's width. |

## Design review

| Law | Consequence |
|---|---|
| `design.audit {ids:[...]}` replaces `scope` | Editing a master on `_components` makes that page current, so `scope:"page"` grades the masters and misses the screen. |
| `design.assert` **fails by throwing** | Catch it; the message carries the score and count. A throw is the gate doing its job. |
| `design.fix` can lower a stroke's paint opacity to ~8%, and re-binding does not clear it | `node.set {ids, stroke:"none"}` then `variable.bind {field:"stroke", variable}`, then read the paint back. |
| `node.set {strokes}` accepts an array of **colour strings** only | Paint objects and `$var` inside the array are rejected. Use `stroke` (singular) for a `$var`. There is no key that writes a paint opacity. |

## Creation traps

| Law | Consequence |
|---|---|
| `textAlignVertical` values are `top`, `middle`, `bottom` — **not `center`** | `center` is rejected. Vertical centring is `mainAlign`/`crossAlign` anyway. |
| `clip` is not a child param of `node.create` | Set it on the frame afterwards with `node.set`/`set_properties`. |
| A rectangle cannot contain children (`can't contain children`) | Wrap it (pattern A) or create the container yourself. |
| `node.get`/`get_node` `fields` are exact keys; **`fill` is not a field** (`fills` is), `sizingH`/`sizingV` are not fields (`sizing` is) | An unknown key is an error, and one call per miss is not free. |
| `document:` takes a document **id** from `doc.list`; `file.new` returns `{index}`, which is **not** the id | One rejected batch cost a `doc.list` in a measured run. |

## Cost of catalogue reads

A measured run spent ~220 KB across 9 **filtered** `list_commands` calls, because the `variable` and `mode` filters re-print `node.set`'s whole parameter list. The shapes you need are in `references/commands.md`; read that instead. Budget zero catalogue reads for a mock that follows the gate.

## Icons in a text-only harness

There is no drawing tool for icons, so a text-only harness states the icon as **spec, not glyph**: a name, a grid (24 px), a stroke (1.5–2 px, butt caps), and the geometry in words. In the mock, render the label plus a brass-stamped shape (ellipse + letter) — never Ⓐ/Ⓑ/Ⓨ, never an emoji. The icon set is authored later by whoever owns assets; the design must not pretend it exists.

## Tokens

| Law | Consequence |
|---|---|
| `variable.create` has no `codeSyntax`; `variable.update` has no value | Create with `values:{Light,Dark}`, then update `codeSyntax`, batched. |
| `$var` accepts a variable **name or id** — and a name was rejected as "no such variable" twice in one run, on names created minutes earlier | Read `variable.list` once (10 KB) and use the id form for the rest of the build. |

## The FigCraft gate for a mock

One measured gate, in this order, and no call outside it:

1. `screenshot {ids:[root], maxSize:1600}` — look once, fix everything it shows.
2. `get_node {id:root, depth:5, fields:["name","type","absoluteBounds","layout","sizing"]}` + the bounds script (overlap > 1px, height spread > 1px, width split > 2px in a `fill` row).
3. `design.audit {ids:[root], preset:"strict"}` → score, counts, `byRule`.
4. `design.fix {ids:[root]}` once → re-audit → re-screenshot (the opacity trap above).
5. `design.assert {ids:[root], failOn:"high", minScore:80}` — throw is a result.
6. Dark mode: `variable.setMode {ids:[page]}` → screenshot → `design.audit {modes:{"HB/Color":"Dark"}}` → switch back.
7. Export `export {ids:[root]}` for circulation, and save the file.

The FigCraft gate proves the mock is honest. The conformance register proves the game is playable. Both are required; neither substitutes for the other.