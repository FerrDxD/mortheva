#!/usr/bin/env python3
"""Builds Mortheva's data CSVs. Run from the skill root: python scripts/build_data.py

Every contrast number in palettes.csv is computed here with the WCAG relative
luminance formula, so the file cannot hold an invented ratio. Regenerate after
editing any hex pair.
"""
import csv, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


def lum(hexstr):
    h = hexstr.lstrip("#")
    if len(h) == 8:
        h = h[:6]
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def write(name, header, rows):
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    return len(rows)


# ---------------------------------------------------------------- palettes
# (id, name, surface, ink_primary, ink_metadata, accent, danger, muted,
#  dark_first, note)
PALETTES = [
    ("pal-archive", "Bureaucratic Archive", "#121009", "#D8CBB0", "#A4916D", "#C7A34A", "#B03A2E", "#6E5F45", "yes",
     "paper/bone/brass; horror-by-darkness, never by saturation"),
    ("pal-cosmic", "Cosmic Dread", "#0A0A12", "#E8E8F5", "#8989A8", "#7FD4E8", "#E85D6E", "#5E5E78", "yes",
     "cold desaturated blue; accent is the only living colour"),
    ("pal-industrial", "Industrial Grit", "#1A1713", "#D6CBB8", "#9A8E7B", "#E07B39", "#C8443A", "#6E6250", "yes",
     "oxide orange over soot; rust is progress, not danger"),
    ("pal-neonnoir", "Neon Noir", "#0B0E14", "#DCE3F0", "#8B96AC", "#39D4C8", "#FF4D6A", "#5D6779", "yes",
     "two accents max: cyan signal, magenta alarm"),
    ("pal-cathedral", "Cathedral Stone", "#16130F", "#EDE3D2", "#A89880", "#D4A93C", "#C8443A", "#736654", "yes",
     "gold leaf on cold stone; light comes from one window"),
    ("pal-melancholy", "Sunlit Melancholy", "#F2EAD8", "#2B251C", "#5A4E3C", "#B8763A", "#9E3B2E", "#7A6B55", "no",
     "light-first; dread is in the empty chair, not the palette"),
    ("pal-fable", "Soft Fable", "#101A16", "#E6F2EA", "#9CB5A6", "#F2C14E", "#E2654F", "#6B8577", "yes",
     "warm lamp against deep forest; safe but never flat"),
    ("pal-brutalsignal", "Brutal Signal", "#0D0D0D", "#F2F2F2", "#9A9A9A", "#FFE600", "#FF3B00", "#5C5C5C", "yes",
     "one acid accent; value contrast carries the hierarchy"),
    ("pal-ossuary", "Ossuary", "#100E0C", "#D9CFC2", "#8E8272", "#C2703D", "#B03A2E", "#5C5346", "yes",
     "bone and ochre; nothing shines, everything is old"),
    ("pal-deepwater", "Deep Water", "#05121A", "#D6E8F0", "#7D97A6", "#4FC3E8", "#E8604A", "#4E6673", "yes",
     "pressure blues; the accent is a light from above"),
    ("pal-signalflaw", "Signal Flaw", "#0A0A0A", "#EAEAEA", "#8C8C8C", "#FF5A1F", "#C8102E", "#5A5A5A", "yes",
     "broadcast coding; accent only on fault and focus"),
    ("pal-verdant", "Verdant Decay", "#0E1210", "#DCE6DC", "#8FA393", "#A8C256", "#C4453B", "#5F6F63", "yes",
     "green is alive and wrong at once; use sparingly"),
    ("pal-ember", "Ember", "#140D0A", "#F0DCC8", "#A88B72", "#E8A33D", "#C0392B", "#6E5847", "yes",
     "firelight; the warm accent is also the warning"),
    ("pal-polybureau", "Poly Bureau", "#131316", "#E4E4EA", "#95959F", "#8B7CF6", "#E0526B", "#63636D", "yes",
     "institutional violet; suits filings, forms, bureaucracy"),
]


def palette_rows():
    out = []
    for (pid, name, surface, ink, meta, accent, danger, muted, dark, note) in PALETTES:
        out.append([
            pid, name, surface, ink, meta, accent, danger, muted,
            f"{contrast(ink, surface):.2f}", f"{contrast(meta, surface):.2f}",
            f"{contrast(accent, surface):.2f}", f"{contrast(danger, surface):.2f}",
            dark, note,
        ])
    return out


# --------------------------------------------------------- art directions
# (id, name, world_rule, surface_rule, palette_ref, type_ref, motion_ref,
#  anti_pattern, genre_fit)
ART = [
    ("art-bureaucracy", "Bureaucratic Archive",
     "the interface is a document, not an app; every surface is paper, ink and low lamplight",
     "menu = master dossier cover; HUD = the archivist's desk kit; board = a cork board",
     "pal-archive", "ty-cinzel-elite", "no springs; ease-out only; paper tick sounds",
     "bright productivity UI, glass panels, emoji as stamps",
     "narrative horror, archival mystery, cold war"),
    ("art-cosmic", "Cosmic Dread",
     "the void is a material; light comes from one impossible source",
     "HUD = an instrument readout that lies; menu = an observatory log page",
     "pal-cosmic", "ty-martian", "slow drift only; nothing bounces",
     "star-field cliches, purple gradients as default",
     "cosmic horror, deep space, existential"),
    ("art-industrial", "Industrial Grit",
     "the building is the antagonist; every surface has been used",
     "HUD = a work order pinned to a wall; menu = a locker door",
     "pal-industrial", "ty-anton", "mechanical: hard stops, no overshoot",
     "clean sci-fi holograms, orange as default warning everywhere",
     "industrial, survival, dystopian"),
    ("art-neonnoir", "Neon Noir",
     "two accents, no more: signal cyan, alarm magenta",
     "HUD = a windshield readout; menu = a case file on a terminal",
     "pal-neonnoir", "ty-spacefraun", "glow fades at 80-120ms; never pulse",
     "rain-on-glass cliche, both accents used decoratively",
     "cyberpunk, detective, thriller"),
    ("art-cathedral", "Cathedral Stone",
     "gold leaf on cold stone; light from one window",
     "HUD = a reliquary label; menu = a pilgrimage registry",
     "pal-cathedral", "ty-garamondish", "candle-flicker <=1.5Hz; nothing fast",
     "generic fantasy ornament, gold text on everything",
     "period, religious, mythic"),
    ("art-melancholy", "Sunlit Melancholy",
     "dread lives in the empty chair, not the palette",
     "HUD = a kitchen table; menu = a photograph album",
     "pal-melancholy", "ty-spectral", "almost none; let the light move",
     "sepia overlay, vignette as a substitute for composition",
     "drama, memory, quiet horror"),
    ("art-fable", "Soft Fable",
     "warm lamp against deep forest; safe but never flat",
     "HUD = a satchel pocket; menu = a storybook cover",
     "pal-fable", "ty-unica", "springy but slow; weight, not speed",
     "toy-plastic saturation, bouncy UI on every action",
     "fairy tale, cozy, family"),
    ("art-brutalsignal", "Brutal Signal",
     "one acid accent; value contrast carries the hierarchy",
     "HUD = a broadcast lower third; menu = a transmitter panel",
     "pal-brutalsignal", "ty-bebas", "hard cuts; no easing at all",
     "neon overload, glitch as decoration rather than meaning",
     "arcade, punk, sports"),
    ("art-ossuary", "Ossuary",
     "bone and ochre; nothing shines, everything is old",
     "HUD = a cataloguer's index card; menu = a bone drawer label",
     "pal-ossuary", "ty-cinzel-elite", "dust settles; nothing animates quickly",
     "skull iconography, gratuitous gore as a style",
     "gothic, archaeological, folk horror"),
    ("art-deepwater", "Deep Water",
     "pressure blues; the accent is a light from above",
     "HUD = a dive instrument; menu = a ship's manifest",
     "pal-deepwater", "ty-oswald", "slow buoyant drift; bubbles as the only flourish",
     "underwater blue as a filter, caustic light everywhere",
     "submarine, isolation, exploration"),
    ("art-signalflaw", "Signal Flaw",
     "broadcast coding; the accent only marks fault and focus",
     "HUD = a test card overlay; menu = a tuning card",
     "pal-signalflaw", "ty-pixel", "scanline jitter at low amplitude; cuts not fades",
     "CRT filter over a modern UI; glitch without meaning",
     "analog horror, found footage, transmissions"),
    ("art-verdant", "Verdant Decay",
     "green is alive and wrong at once; use it sparingly",
     "HUD = a field journal; menu = a greenhouse door",
     "pal-verdant", "ty-spectral", "growth (scale) on moments only",
     "every surface green, vines as filler ornament",
     "botanical horror, overgrowth, isolation"),
]


def art_rows():
    return [[a[0], a[1], a[2], a[3], a[4], a[5], a[6], a[7], a[8]] for a in ART]


# Derived plates the direction must compute for itself. A palette row's ratio
# applies to THAT ROW'S surface; a cork field derived from a palette needs its own
# pair measured, and inheriting the base ratio misattributes it (a real audit
# caught a direction claiming 11.86:1 where the actual pair on cork was 8.40:1).
DERIVED = [
    ("art-bureaucracy", "cork", "#3A2C1E", "board field", "card separation 1.38:1 -> brass hairline 5.62:1, never a fill difference",
     "#8C8272", "cork in High Contrast: lighter so the 1.38:1 separation becomes a real value difference"),
    ("art-bureaucracy", "card stock", "#171208", "clue cards", "ink #D8CBB0 = 11.62:1; metadata 6.08:1",
     "#FFFFFF", "a measured failure: the HC card plate is white, so a card-bound stroke of #FFFFFF on it is 1.00:1 and the focus ring vanishes in the mode built to protect it - set the HC boundary/focus token to >=3:1 on #FFFFFF"),
    ("art-cosmic", "platen", "#10101A", "observatory log page", "measure ink and accent against the derived plate, not the palette surface",
     "#FFFFFF", "measure the mode-2 pairs before naming them"),
    ("art-industrial", "locker steel", "#22201B", "menu door", "oxide accent reads lighter on steel than on soot",
     "#FFFFFF", "measure the mode-2 pairs before naming them"),
    ("art-neonnoir", "case file", "#111621", "terminal case file", "the two accents must be measured on the file plate separately",
     "#FFFFFF", "measure the mode-2 pairs before naming them"),
]


def derived_rows():
    return [[d[0], d[1], d[2], d[5], d[3], d[4], d[6]] for d in DERIVED]


# ------------------------------------------------------------ type pairings
TYPES = [
    ("ty-cinzel-elite", "Cinzel", "Special Elite", "IBM Plex Mono", "bureaucratic horror",
     "carved Roman institution + typewriter archivist + data voice"),
    ("ty-spacefraun", "Space Grotesk", "Fraunces", "JetBrains Mono", "literary sci-fi",
     "geometric sans display + warm serif body; one display family only"),
    ("ty-bebas", "Bebas Neue", "Source Sans 3", "Chivo Mono", "sports/arcade",
     "condensed caps display; body must be a plain readable sans"),
    ("ty-pixel", "Press Start 2P", "VT323", "IBM Plex Mono", "retro/pixel",
     "display only at 12-16px; never body copy at long measure"),
    ("ty-anton", "Anton", "Inter", "JetBrains Mono", "loud editorial",
     "single ultra-condensed display; body stays neutral"),
    ("ty-spectral", "Spectral", "Spectral", "IBM Plex Mono", "narrative UI",
     "one family, two roles; weight and tracking do the separation"),
    ("ty-oswald", "Oswald", "Nunito Sans", "Roboto Mono", "console HUD",
     "narrow caps for HUD labels; rounded sans for readability"),
    ("ty-martian", "Martian Mono", "Martian Mono", "Martian Mono", "technical horror",
     "monolinear; differentiate by size and case, never by another family"),
    ("ty-garamondish", "EB Garamond", "Lato", "IBM Plex Mono", "period piece",
     "old-style serif display; modern sans body for screen legibility"),
    ("ty-unica", "Unica One", "Karla", "Space Mono", "arcade cabinet",
     "display caps for scores/labels; compact sans for everything else"),
]

# -------------------------------------------------------------- HUD patterns
PATTERNS = [
    ("hud-clue-tray", "Clue tray", "HUD", "bottom center, 3 slots, hug width",
     "slot height 4.5% of screen height", "dashed stamp outline = empty; pin + glyph = filled",
     "fill answers in <=100ms", "slot state never hue alone: fill + glyph + count"),
    ("hud-focus-mode", "Focus mode (hold)", "HUD", "fullscreen overlay",
     "chrome to 8% opacity hold on Shift/LT", "release restores; no easing on the fade",
     "instant crossfade <=80ms under reduced motion", "must not trap the cursor or the pad"),
    ("hud-doc-margin", "Document in margins", "Narrative",
     "document 62% of width, HUD in margins", "text column <=66ch",
     "HUD never overlaps the text block at any scale step",
     "page turn <=200ms", "text column grows with UI scale; HUD recedes, never covers"),
    ("hud-room-chip", "Room / case chip", "HUD", "top left, icon + label",
     "label 1.6% of screen height", "click = case board shortcut",
     "hover/press feedback <=100ms", "label is text, not icon-only"),
    ("hud-lamp", "Cursor lamp", "World", "radial light 140px at 100%",
     "radius scales with UI scale", "L toggles; lamp-off is a first-class mode",
     "no flicker above 3Hz", "the flat-lit mode is the accessibility default option"),
    ("hud-subtitle", "Subtitle / VO captions", "Narrative", "bottom, max 2 lines",
     "2.5-3% of screen height; speaker name on its own line",
     "background plate 70-85% surface, never bare on footage",
     "no per-word animation", "scales with UI; speaker + colour both carry identity"),
    ("hud-quickwheel", "Radial quick wheel", "Menu", "8 sectors, deadzone center",
     "outer radius 22% of the smaller screen dimension", "right stick or WASD select",
     "sector highlight <=80ms", "locks to 1/8 snap; reduced motion = no rotation"),
    ("hud-health", "Heart / integrity pips", "HUD", "top right, segmented",
     "pip 2% of screen height, gap 0.5%", "loss animates the pip, not the bar",
     "<=120ms pop, no shake", "pips plus a numeric readout; never pips alone"),
    ("hud-quest", "Objective pin", "HUD", "world anchor + off-screen arrow",
     "edge marker 3% of screen height", "tap to clear / hold to detail",
     "arrow fade <=100ms", "direction also readable as text when off-screen"),
    ("menu-row", "Catalogue menu row", "Menu", "number / label / caption / hint + hairline",
     "row 7-9% of screen height, focus band + 3px accent bar",
     "up/down or stick; confirm on A/Enter", "row shift 120ms ease-out, no spring",
     "every row shows PC key and pad button together"),
    ("board-clue-card", "Case board clue card", "Menu", "photo-cornered card on linen",
     "card hug; board fits 90% safe box", "Y select, A connect, B cancel",
     "correct link snaps taut with sound; wrong sags", "string colour never the only link cue"),
    ("board-link", "Board link (string)", "Menu", "bezier between anchors",
     "stroke 2px at 1080p reference", "drag optional; keyboard path is primary",
     "snap <=120ms", "link list is browsable as text for screen readers"),
    ("doc-redaction", "Redaction bar", "Narrative", "solid #1A140D bar, never removable",
     "bar height = text line height", "hover reveals DIPENSAHKAN stamp",
     "reveal <=120ms", "reveal never gates a required clue; text alternative exists"),
    ("doc-selection", "Document selection", "Narrative", "drag = pale brass highlight",
     "highlight 25% accent over paper", "double-click selects sentence",
     "highlight instant", "magnification optional; keyboard selection equivalent"),
]

# ------------------------------------------------------------------- rules
RULES = [
    ("r01", 1, "Player legibility", "Readable text is a measured floor, not a mood",
     "measure contrast at the reading surface: primary >=4.5:1, metadata >=4.5:1, large >=3:1",
     "dim text on dark plates because the art note says low light", "contrast ledger in the design doc"),
    ("r02", 1, "Player legibility", "The type floor is a fraction of screen height",
     "express the floor as % of screen height at the reference resolution (body >=1.9% of 1080p height)",
     "state '12px' with no reference unit; a reviewer will read it against you",
     "reference resolution + px + % written in the publisher spec"),
    ("r03", 1, "Input parity", "Every action is reachable by mouse+keyboard and pad",
     "show both schemes on every affordance; no pad-only or PC-only shortcut for a required action",
     "design the menu for the mouse and bolt pad support on later",
     "input matrix in the conformance register"),
    ("r04", 1, "Input parity", "Controller focus is a first-class object",
     "a focus ring, a focus band, a dwell time, and a scroll-into-view rule",
     "rely on hover; assume the pad follows the same cursor",
     "focus spec with ring size as % of screen height"),
    ("r05", 2, "Feedback timing", "Every action answers in three channels within 100ms",
     "visual + audio + optional haptic, all inside 100ms of the input",
     "one channel only, or a 300ms confirm on a repeated action",
     "timing table; measure, do not estimate"),
    ("r06", 2, "Feedback timing", "One authored moment beats scattered effects",
     "pick the moment that sells the world and give it real timing",
     "an identical entrance on every screen", "the authored moment named in the doc"),
    ("r07", 2, "Motion safety", "Flashing is a locked spec, not a note",
     "blackouts ramp >=400ms, alternation <=3Hz, no full-screen alternation, toggle default off",
     "a jump-scare sting with no flash budget", "frame-diff gate in CI"),
    ("r08", 2, "Motion safety", "Reduced motion is a profile, not a switch",
     "crossfade <=80ms or instant; no drift, no shake, no breathing idle",
     "shorten durations and keep the movement", "reduced-motion column in the motion table"),
    ("r09", 3, "Conformance", "The accessibility plan is a deliverable with owners",
     "register: requirement, standard and scope, applies?, how satisfied, evidence, owner, status",
     "a paragraph promising accessibility", "register rows, none blank"),
    ("r10", 3, "Conformance", "Never cite a guideline ID you did not verify this session",
     "name the standard and its scope, verify the ID against the live document, record what you verified",
     "quote XAG goal numbers from memory", "verified-ID line per citation"),
    ("r11", 3, "Conformance", "A spatial puzzle needs a non-visual path",
     "design the linear/browsable alternative as a component with a spec",
     "flag it PARTIAL with an owner and move on", "alternative component spec, not a note"),
    ("r12", 4, "10-foot sizing", "Size against the viewing distance, not the cursor",
     "interactive targets >=3% of screen height; text >=1.9% body",
     "44px touch gospel on a 3-metre screen", "sizing table as % of screen height"),
    ("r13", 4, "10-foot sizing", "Safe area is geometry with numbers",
     "action-safe 93%, production boundary 90%, overscan 5% until the platform inset API is confirmed",
     "assume 1600x900 and let the edges fall off", "safe-area box on the mock frame"),
    ("r14", 4, "10-foot sizing", "Fixed elements must fit at every scale step",
     "100/125/150/200% steps; fixed chrome fits the 90% box or converts (rail->drawer, dock->sheet)",
     "fixed HUD that clips at 200%", "scale-step mock frames at 100 and 200"),
    ("r15", 5, "Diegetic fit", "The interface belongs to the world, not to the OS",
     "menus are objects in the fiction: a dossier cover, a desk kit, a case board",
     "a web-form skin over a horror game", "the world object named per surface"),
    ("r16", 5, "Diegetic fit", "Two materials never share a surface",
     "HUD is desk, document is paper, world is void; each keeps its own plate and hairlines",
     "glass panels floating over paper", "material column in the palette table"),
    ("r17", 6, "Art coherence", "One hue rule the palette obeys",
     "danger appears only for danger; the accent appears only for focus and reward",
     "the accent colour used decoratively", "colour roles table"),
    ("r18", 6, "Typography", "Three families, three jobs, no more",
     "display, body, data; the audit will count them", "a fourth family for one label",
     "type pairing row + the count"),
    ("r19", 6, "Typography", "Letter-spacing that carries meaning is a number",
     "2-20px on caps only, named per role (classified label +20, stamp +8)",
     "uniform tracking everywhere as texture", "tracking column in the type scale"),
    ("r20", 6, "Typography", "All-caps is a stamp, not a default",
     "caps for classification labels, menu labels, and kickers only",
     "caps for body copy or long captions", "case column in the type scale"),
    ("r21", 7, "Audio parity", "Every audio cue has a visual twin",
     "clue tone also breathes; door cue also shakes the frame; captions for VO documents",
     "an audio-only alarm", "audio/visual matrix"),
    ("r22", 7, "Audio parity", "Horror tolerance is an accessibility axis",
     "flashes, sound stings, redaction reveals, and camera moves each toggleable, default safe",
     "one master 'horror intensity' slider with no defaults stated",
     "tolerance register with defaults"),
    ("r23", 8, "Locale readiness", "Text that carries meaning is never baked into an image",
     "dynamic text for every readable string; only illegible decoration may be baked",
     "a typeset title card", "baked-text register"),
    ("r24", 8, "Locale readiness", "Expansion budget before the copy exists",
     "+40% line growth for the longest string; measure the mock at the expanded length",
     "design at English length and hope", "expanded-length mock frame"),
    ("r25", 9, "Tolerance", "No timed-only puzzle",
     "every timed sequence has an untimed path or a generous hold-to-confirm",
     "a reaction gate with no alternative", "timing gates listed with alternatives"),
    ("r26", 10, "Progress honesty", "A disabled menu row is a claim about the save model",
     "if LANJUTKAN is disabled, state the save model it depends on",
     "a disabled row as a mood", "save model line in the decision log"),
    ("r27", 11, "Colour safety", "Information is never carried by hue alone",
     "number + icon + label everywhere state is shown",
     "a green/red pair on a colourblind palette", "state matrix"),
    ("r28", 12, "Performance", "The reading surface stays flat at the type floor",
     "grain, vignette and blur are disabled on the reading layer at small sizes",
     "texture under 12px metadata", "texture exclusions list"),
    ("r29", 1, "Conformance", "A second mode is measured in that mode, not inherited",
     "compute every derived plate for both modes; a boundary or focus token that clears on Night and not on High Contrast is a defect",
     "a white HC plate with a white boundary stroke = 1.00:1: the focus ring vanishes in the mode built to protect it (measured in a real audit)",
     "mode-2 column in derived-plates.csv + the computed pair"),
]

# ------------------------------------------------------------- conformance
CONFORMANCE = [
    ("cf-01", "Contrast of live text", "WCAG 2.2 1.4.3 / EN 301 549 (scope: applies to game UI text)",
     "yes", "measured ledger at each reading surface", "ledger rows: primary/metadata/large",
     "design lead", "design-level done; runtime verification pending"),
    ("cf-02", "Non-text contrast of focus and boundaries", "WCAG 2.2 1.4.11 / platform guidance",
     "yes", "focus ring and accent bars >=3:1 against their plate", "ring spec + measured pair",
     "design lead", "done"),
    ("cf-03", "Colour alone never carries state", "WCAG 2.2 1.4.1", "yes",
     "state shown as number + icon + label", "state matrix", "UI lead", "done"),
    ("cf-04", "Text scale 200% without loss", "WCAG 2.2 1.4.4 / platform UI scale feature",
     "yes", "scale steps 100/125/150/200; fixed chrome fits the 90% box or converts",
     "mock frames at 100 and 200", "UI lead", "done at design level"),
    ("cf-05", "Flash and photosensitivity", "platform accessibility guideline on flashing; verify ID live",
     "yes", "blackout >=400ms ramp, <=3Hz alternation, no full-screen alternation, toggle default off",
     "frame-diff gate in CI", "tech art", "OPEN - top rejection risk"),
    ("cf-06", "Reduced motion profile", "WCAG 2.2 2.3.3 ('Animation from Interactions') / platform reduced-motion setting",
     "yes", "crossfade <=80ms or instant; no drift/shake/breathing", "motion table column", "design lead", "done"),
    ("cf-07", "Subtitles and captions", "platform accessibility guideline on subtitles; verify ID live",
     "yes", "size as % of screen height, speaker line, background plate 70-85%", "subtitle spec",
     "UI lead", "done at design level"),
    ("cf-08", "Screen reader support", "platform accessibility guideline on screen reader; verify ID live",
     "yes", "menu, HUD state and board links exposed; string board browsable as text",
     "component spec for the link browser", "UI lead", "PARTIAL - component not designed"),
    ("cf-09", "Full keyboard / single-button path", "platform accessibility guideline on input; verify ID live",
     "yes", "every action reachable by keyboard, pad and mouse with parity; hold-to-confirm 700ms on destructive",
     "input matrix", "UI lead", "done"),
    ("cf-10", "Input remapping", "platform accessibility guideline on remapping; verify ID live",
     "yes", "full remap including hold-to-confirm and dwell", "remap spec", "design lead", "done"),
    ("cf-11", "Difficulty and tolerance settings", "platform accessibility guideline on difficulty; verify ID live",
     "yes", "flashes / stings / redaction reveals / camera moves each toggleable with safe defaults",
     "tolerance register", "design lead", "done at design level"),
    ("cf-12", "No timed-only puzzle", "platform accessibility guideline on time limits; verify ID live",
     "yes", "every timed sequence has an untimed path", "timing-gate list", "systems design", "done"),
    ("cf-13", "Safe area and overscan", "platform certification geometry (verify the inset API per target)",
     "pending platform", "93/90/5 geometry plus runtime inset reading", "safe-area box on the mock",
     "tech art", "OPEN - resolves when the console target is fixed"),
    ("cf-14", "Reference resolution and unit", "publisher spec (internal)", "yes",
     "1920x1080 reference; the px and % floors written into the spec", "publisher spec line",
     "producer", "OPEN - assumption, must be confirmed"),
    ("cf-15", "Locale and expansion", "publisher spec (internal)", "pending locale",
     "locale-ready text paths, +40% expansion, pseudolocale gate", "expanded mock frame", "producer",
     "PARTIAL - locale list assumed"),
    ("cf-16", "Legal scope determination (EAA)", "European Accessibility Act; Annex I scope for game software",
     "pending counsel", "scope belongs to publisher counsel; the register records the question, not the answer",
     "counsel note", "producer", "OPEN - not a design decision"),
    ("bm-17", "Console minimum body text height", "Xbox Accessibility Guidelines 101 (verified live, docs.xbox.com v3.2)",
     "yes", "readable strings >=26px at 1920x1080 = 2.41% of screen height; 52px at 200% = 4.81%",
     "bounds read of the mock at both scale steps", "UI lead", "design-level done"),
    ("bm-18", "Sans-serif alternative for stylised fonts", "Xbox Accessibility Guidelines 101 (verified live)",
     "yes", "the type pairing ships an identity default plus a Legibility text pack swapping body text to a plain sans",
     "legibility pack spec + licensing check", "UI lead", "OPEN - pack not built"),
    ("bm-19", "High-contrast mode", "Xbox Accessibility Guidelines 102 (verified live)",
     "yes", "a second mode with non-text boundaries and text >=7:1; on a dark-first title it is the named second mode",
     "audit in the second mode; the base mode cannot surface 1:1-on-white pairs", "design lead", "done at design level"),
    ("bm-20", "Flash, red flash and spatial-pattern thresholds", "Xbox Accessibility Guidelines 118 (verified live)",
     "yes", "flash area <20% of screen; flash = 10% luminance change with the darker value below 0.8; red flash R/(R+G+B)>=0.8 and (R-G-B)*320>20; spatial-pattern contrast difference >10%",
     "frame-diff gate in CI", "tech art", "OPEN - no evidence, top rejection risk"),
    ("bm-21", "Focus is always visible and redundant", "Xbox Accessibility Guidelines 113 (verified live)",
     "yes", "focus has a persistent ring AND a non-colour indicator (band, label, or position); it survives scrolling",
     "focus spec with ring size as % of screen height", "UI lead", "done"),
    ("bm-22", "Console text-to-speech", "PlayStation Accessibility feature set / XAG 106 (IDs unverified for PS - verify per target)",
     "pending platform", "screen-reader support for menu, HUD state and board links",
     "component spec for the link browser", "UI lead", "PARTIAL - component not designed"),
    ("bm-23", "Tracking floor for text blocks", "Xbox Accessibility Guidelines 101 (verified live)",
     "yes", "letter spacing >=0.12x font size for blocks of three lines or more; per-role tracking applies to 1-2 line labels only",
     "tracking column in the type scale with the line count it applies to", "design lead", "done"),
    ("bm-24", "Reading-surface plate separation", "WCAG 2.2 1.4.11 (non-text contrast) applied to plate separation",
     "yes", "a card on a cork field needs a >=3:1 boundary (measured 1.38:1 separation -> brass hairline 5.62:1), not a fill difference",
     "computed plate pair in the palette derivation", "art lead", "done at design level"),
    ("bm-25", "Feedback acknowledge vs authored reveal", "internal design rule (the two timings cannot be one)",
     "yes", "the acknowledge lands in three channels within 100ms; an authored reveal (a 400ms wipe) is a separate moment with its own timing",
     "timing table with an acknowledge row and a reveal row", "design lead", "done"),
]

# ------------------------------------------------------------ engine laws
ENGINE = [
    ("el-01", "figcraft", "instance.setProperties",
     "sets variant AND text properties in one call; variant properties switch variants",
     "put every component property change here; never node.set text on an instance"),
    ("el-02", "figcraft", "edit.duplicate",
     "a main component's copy is an instance, but duplicating a VARIANT layer makes a new variant that loses its property bindings",
     "duplicate the set (or instance.create) and set properties; never copy variant layers"),
    ("el-03", "figcraft", "design.audit {scope:'page'}",
     "editing a master on _components makes that page current, so page scope grades the masters and misses the screen",
     "always pass ids:[screenFrame]"),
    ("el-04", "figcraft", "node.get / get_node",
     "the command takes {id, fields?, outline?} - no ids, no depth; the tool adds depth/maxBytes/offset",
     "subtree reads use the tool, with a 3-5 field list"),
    ("el-05", "figcraft", "design.assert",
     "fails by throwing; the message carries the score and the count",
     "catch it; a throw is the gate, not a broken tool"),
    ("el-06", "figcraft", "design.fix",
     "can lower a stroke's paint opacity to ~8%; re-binding the token does not clear the override",
     "stroke:'none' then variable.bind, then read the paint back"),
    ("el-07", "figcraft", "node.set {strokes}",
     "an array of colour strings only - paint objects and $var inside the array are rejected",
     "use stroke (singular) for a $var; there is no key that writes a paint opacity"),
    ("el-08", "figcraft", "object.resizeToFit",
     "can override sizingH and shrink the root width",
     "re-measure after it and restore the brief's width"),
    ("el-09", "figcraft", "component.createSet",
     "one call makes layers into a set with Property 1=<layer name>, and leaves name Component 1, a #9747FF stroke and radius 5",
     "name variant frames by value; clean all three artifacts in the same batch"),
    ("el-10", "figcraft", "component.editProperty",
     "renames a variant property and the variants follow",
     "rename Property 1 to the real property name in the same batch"),
    ("el-11", "figcraft", "variable.create / variable.update",
     "create has no codeSyntax; update has no value",
     "create with values{Light,Dark} then update codeSyntax, batched"),
    ("el-12", "figcraft", "document pinning",
     "an unpinned call acts on the front tab, which flips when another file comes forward",
     "pass document:<id> on every call; save early"),
]


FLOORS = [("contrast_primary", "primary text", 4.5),
          ("contrast_metadata", "metadata", 4.5),
          ("contrast_accent", "accent/focus", 3.0),
          ("contrast_danger", "danger", 3.0)]


def validate():
    """Every contrast floor in the data must hold. A violation is a defect in the
    dataset, so the build fails instead of shipping an unusable palette."""
    bad = []
    for row in palette_rows():
        for i, (key, _label, floor) in enumerate(FLOORS):
            value = row[8 + i]
            try:
                v = float(value)
            except ValueError:
                continue
            if v < floor:
                bad.append(f"{row[0]} ({row[1]}): {key} {value}:1 < {floor}:1")
    for b in bad:
        print("FLOOR VIOLATION: " + b, file=sys.stderr)
    return bad


def main():
    n = {}
    problems = validate()
    n["derived-plates.csv"] = write("derived-plates.csv",
        ["art_ref", "name", "hex_night", "hex_highcontrast", "role", "note", "mode2_note"],
        derived_rows())
    n["art-directions.csv"] = write("art-directions.csv",
        ["id", "name", "world_rule", "surface_rule", "palette_ref", "type_ref",
         "motion_ref", "anti_pattern", "genre_fit"], art_rows())
    n["palettes.csv"] = write("palettes.csv",
        ["id", "name", "surface", "ink_primary", "ink_metadata", "accent", "danger", "muted",
         "contrast_primary", "contrast_metadata", "contrast_accent", "contrast_danger",
         "dark_first", "note"], palette_rows())
    n["type-pairings.csv"] = write("type-pairings.csv",
        ["id", "display", "body", "data", "use", "note"], TYPES)
    n["hud-patterns.csv"] = write("hud-patterns.csv",
        ["id", "name", "surface", "layout", "sizing", "interaction", "feedback", "accessibility"],
        PATTERNS)
    n["game-ux-rules.csv"] = write("game-ux-rules.csv",
        ["id", "priority", "category", "rule", "do", "dont", "evidence"], RULES)
    n["conformance.csv"] = write("conformance.csv",
        ["id", "requirement", "standard", "applies", "how", "evidence", "owner", "status"], CONFORMANCE)
    n["engine-laws.csv"] = write("engine-laws.csv",
        ["id", "surface", "call", "trap", "correct"], ENGINE)
    for k, v in n.items():
        print(f"{k}: {v} rows")
    print("contrast computed, not invented")
    if problems:
        print(f"{len(problems)} palette floor violation(s) - fix the hex before shipping", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()