# Commands — verified shapes

Read this instead of calling `list_commands`. A measured run spent ~220 KB across nine **filtered** catalogue calls to rediscover shapes that belong here; an unfiltered call is 132 KB. Every shape below was read from the engine's own catalogue or verified in a live build.

The tool surface is small: `create_node`, `set_properties`, `get_node`, `inspect_document`, `batch`, `run_command`, `screenshot`, `export`, `save_file`, `undo`, `redo`, `select`. Everything else is a command id through `run_command` or a step inside `batch`.

## Pin the document

Every tool takes `document` (a document **id** from `doc.list`, or what `file.open` returns). `file.new` returns `{index}`, which is **not** an id — read `doc.list` after it. An unpinned call acts on the front tab, and the front tab flips when another file comes forward. `save_file` needs a path the first time; an unsaved document that closes is gone.

## node.create / create_node

```
node.create {type, name?, parent?, x?, y?, props?, children?, text?}
```

- `type`: `frame | rectangle | ellipse | polygon | star | line | arrow | text | vector | section | component | slice`.
- `children` take the same keys minus `parent`, nested to any depth; the result mirrors the tree (`{id, children:[{id, children}]}`), so a batch step reads it with `field:"children/1/id"`.
- `props` takes any `node.set` key. `clip` is **not** a child param — set it on the frame afterwards.
- A **rectangle cannot contain children** (`can't contain children`). Wrap it, or create the container.
- **Text is born `#000000`.** `props:{fill:{$var:"color/text/fg"}}` at creation, or you have written raw hex on a game surface.
- `textAlignVertical` values are `top | middle | bottom` — not `center`. Centre with layout instead.

## node.set / set_properties

Flat keys as a command; the tool wraps them: `set_properties {ids, props:{...}}`. Calling the tool with flat keys fails with ``missing field `props` ``.

`name, visible, locked, opacity, blend, x, y, width, height, rotation, absoluteRotation, fill, fills, stroke, strokes, strokeWeight, strokeAlign (inside|center|outside), cornerRadius, effects, clip, layout (null|horizontal|vertical|grid), gap, padding, mainAlign, crossAlign, wrap, contentAlign, sizingH / sizingV (fixed|hug|fill), constraints, characters, fontFamily, fontStyle, fontSize, lineHeight (auto|px|"150%"), letterSpacing (px|"2%"), textAlign, textAlignVertical (top|middle|bottom), textAutoResize (widthAndHeight|height|none|truncate)`.

Traps:

- `crossAlign` has **no `stretch`** (`min|center|max|baseline`). Stretch with `sizingH:"fill"`.
- `stroke` (singular) takes a colour or `{$var: name or id}`. `strokes` (array) takes **colour strings only** — paint objects and `$var` inside it are rejected. There is no key that writes a paint opacity.
- A rejected `{$var}` is almost always a variable that does not exist yet in the document you pinned.

## get_node / node.get

`get_node {id, depth?, fields?, maxBytes?, offset?, outline?}`. The command `node.get {id, fields?, outline?}` has **no `ids` and no `depth`** — a subtree read is the tool.

`fields` is an exact, case-sensitive key list; an unknown key is an error. **`fill` is not a field — `fills` is**; `sizingH`/`sizingV` are not fields — `sizing` is. The bounds set: `["name","type","absoluteBounds","layout","sizing"]`.

A full `inspect_document` returned 9–27 KB and truncates anyway; the same inventory with `fields:["name","type"]` is ~2 KB.

## batch

```
batch {commands:[{command, as?, params?}], label?, onError?}
```

One undo step. `onError:"abort"` (default) rolls back on the first failure; `"continue"` rolls back only the failed step and reports `{step, command, ok, result|error}` per step.

Name a step with `as` and reference it later: `{"$ref":"name"}` is that step's `id`, `{"$step":n}` the same by position, and `field` selects a part (`"ids/0"`, `"children/1/id"`). **`batch` runs every engine command** — `node.create`, `instance.create`, `component.*`, `variable.*`, `page.*`, and the reads — not just `node.set`.

## Tokens

```
variable.createCollection {name, modes?[names]}
variable.create {collection, name, type, value | values{mode: value}, description?}
variable.update {variable, name?, description?, codeSyntax?{WEB?, iOS?, ANDROID?}}
variable.set {variable, mode?, value | {alias}}
variable.bind {ids?, field, variable(id or name)}
variable.list   (5–12 KB, can truncate)      variable.setMode {ids?, collection, mode?}
```

- `variable.create` has **no `codeSyntax`**; `variable.update` has **no value**. The pair is the recipe; one batch does it for every token.
- `$var` accepts a name or an id, **and a name was rejected as "no such variable" twice in one run** on names created minutes earlier. Read `variable.list` once (10 KB) and use the id form (`VariableID:n`) for the rest of the build.
- `variable.bind` field: `fill` (text and fills), `stroke`, `fills/<i>/color`, `cornerRadius`, `fontSize`, `characters`, ...

## Pages

```
page.add {name?}      page.rename {id?, name}      page.delete {id?}      page.select {id | index}
page.list             page.setBackground {id?, color (or {$var})}
object.moveToPage {ids?, page}   ← page is a node id, never a name
```

**Editing a master on `_components` makes that page current** — which is why audits use `ids`.

## Components

```
component.create {ids?}                 component.createMultiple {ids?}
component.createSet {ids?}              components, variants "Property 1=<name>"
component.combineVariants {ids?}        needs components, not frames; no A=B splitting
component.addVariant {id?, property?, value?}
component.addProperty {id?, name, type: boolean|text|instanceSwap|variant|slot, layer?, default?}
component.editProperty {id?, name, newName?, value?, index?, default?}
component.bindProperty {layer?, property, field?: visible|characters|mainComponent|slot}
component.properties {id?}              component.list {}
```

`createSet` is one call where `createMultiple` + `combineVariants` is two, and it leaves the **same three artifacts**: the set named `Component 1`, a `#9747FF` stroke, `cornerRadius 5`. Strip all three in the same batch; rename `Property 1` with `editProperty`.

Name the variant frames by value only (`Primary`, `Stamp Neutral`) — a frame named `Variant=Primary` yields `Property 1=Variant=Primary`.

## Instances

```
instance.create {component, x?, y?, parent?}
instance.setProperties {ids?, properties{variant/text property: value}}
```

`instance.setProperties` sets variant **and** text properties in one call; put every property change there, never `node.set` text on an instance. `edit.duplicate` on a **main** gives an instance; duplicating a **variant** layer makes a new variant that loses its bindings.

## Structure and deletion

```
node.find {root?, name?, type?, text?, component?, orphaned?, limit?}  → {ids, total}   (never selects)
edit.delete {ids?}                       → {deleted, hidden, orphaned?}
object.resizeToFit {ids?}                 frames grow/shrink to their contents
export {ids?}   save_file {path}   undo {}   redo {}
```

`node.delete` does **not** exist — the command is `edit.delete`.

## Design review

```
design.configure {preset?: recommended|strict|accessibility, grid?: 1-64, radii?: [px], brand?: [hex], disabled?: [rules]}
design.audit   {ids? | scope?, rules?, minSeverity?, preset?, modes?, limit?}   → {score, counts, byRule, findings, unchecked}
design.fix     {ids? | scope?, rules?, preset?, exact?, limit?, dryRun?}       → {changed, before, after}
design.assert  {ids? | scope?, rules?, preset?, failOn?, minScore?, limit?, allowSkipped?}  → {ok, score, counts}
```

- `ids` replaces `scope` — **always pass ids**.
- `design.assert` **fails by throwing**; catch it, the message carries the score and count.
- `design.fix` lowers a stroke's paint opacity to ~8% on a raw stroke, and **re-binding does not clear the override**: `node.set {ids, stroke:"none"}` → `variable.bind {field:"stroke", variable}` → read the paint back.
- `color.contrast` is narrower than the conformance requirement: it does not see a 1:1 hairline on a white plate. Fix those on the measured reasoning, not the tool's.