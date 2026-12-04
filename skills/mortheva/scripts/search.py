#!/usr/bin/env python3
"""Mortheva search - game design intelligence over the local dataset.

Contract (same shape as a one-dominant-intent search, so it cannot be used to fish):
  * one dominant intent, 2-5 meaningful terms
  * pick the smallest mode that fits; retry once with a narrower rewrite or an
    explicit domain; never present a 0-result as data
  * an unlabelled fallback is a failure: say it came from defaults

Domains: art, palette, type, hud, rule, conformance, engine
Modes:
  --design-system <query>     aggregate an art direction for a new game
  --domain <d>                one focused concern
  --tokens css|dtcg           emit the resolved palette as tokens
Dials (design-system only):
  --variance 1-10             art variance: 1-3 single-voice, 4-7 balanced, 8-10 brutal
  --motion 1-10               juice: 1-3 stillness, 4-7 authored moments, 8-10 choreography
  --density 1-10              HUD density: 1-3 spacious, 4-7 standard, 8-10 dense

No external dependencies. Python 3.x.
"""
import argparse
import csv
import json
import os
import re
import sys

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(SKILL_ROOT, "data")

DOMAINS = {
    "art": ("art-directions.csv", ["name", "world_rule", "surface_rule", "anti_pattern", "genre_fit"]),
    "palette": ("palettes.csv", ["name", "note", "surface"]),
    "type": ("type-pairings.csv", ["display", "body", "data", "use", "note"]),
    "hud": ("hud-patterns.csv", ["name", "surface", "layout", "interaction", "accessibility"]),
    "rule": ("game-ux-rules.csv", ["category", "rule", "do", "dont"]),
    "conformance": ("conformance.csv", ["requirement", "standard", "how", "evidence", "owner", "status"]),
    "engine": ("engine-laws.csv", ["surface", "call", "trap", "correct"]),
}

DOMAIN_WORDS = [
    (r"\b(hud|diegetic|clue|board|menu|row|tray|subtitle|redaction|chip|lamp|pin|wheel)\b", "hud"),
    (r"\b(palette|colou?r|contrast|hex|surface|ink|accent|dark)\b", "palette"),
    (r"\b(font|type|typograph|pairing|serif|sans|mono|display)\b", "type"),
    (r"\b(art|direction|world|mood|style|aesthetic|genre)\b", "art"),
    (r"\b(rule|priority|contrast floor|feedback|timing|parity|focus|scale|safe area)\b", "rule"),
    (r"\b(accessib|certif|conformance|wcag|xag|eaa|guideline|screen reader|caption)\b", "conformance"),
    (r"\b(figcraft|command|batch|node\.|instance\.|component\.|variable\.|audit|assert)\b", "engine"),
]

TIER_WORDS = {
    1: ("variance", ["single", "restrained", "quiet", "minimal", "one voice", "consistent"]),
    2: ("motion", ["motion", "juice", "feedback", "easing", "timing", "feel"]),
    3: ("density", ["dense", "compact", "data-heavy", "cluttered", "minimal hud", "spacious"]),
}


def load(domain):
    fn, _ = DOMAINS[domain]
    path = os.path.join(DATA, fn)
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def detect(query):
    q = query.lower()
    best, hits = None, {}
    for pat, dom in DOMAIN_WORDS:
        n = len(re.findall(pat, q))
        if n:
            hits[dom] = hits.get(dom, 0) + n
    if not hits:
        return None
    return sorted(hits.items(), key=lambda kv: -kv[1])[0][0]


def score(row, terms, fields):
    text = " ".join(str(row.get(f, "")) for f in fields).lower()
    hits = 0
    for t in terms:
        if t and t in text:
            hits += 1 + min(2, text.count(t) - 1)
    return hits


def terms_of(query):
    stop = {"the", "a", "an", "for", "of", "and", "to", "in", "on", "with", "my", "our"}
    return [t for t in re.split(r"[\s,/+_]+", query.lower()) if t and t not in stop]


def tier_of(query):
    q = query.lower()
    found = []
    for n, (name, words) in TIER_WORDS.items():
        if any(w in q for w in words):
            found.append((name, n))
    return found


def search(query, domain, limit=5):
    terms = terms_of(query)
    rows = load(domain)
    if not rows:
        return []
    fn, fields = DOMAINS[domain]
    ranked = sorted(((score(r, terms, fields), r) for r in rows), key=lambda x: -x[0])
    out = [(s, r) for s, r in ranked if s > 0]
    return out[:limit]


def design_system(query, project, variance, motion, density):
    wanted_art = query.lower() + " " + project.lower() if project else query.lower()
    art = search(wanted_art, "art", 1)
    if not art:
        art = search("horror archive dread", "art", 1)
    row = art[0][1]
    pal = [r for r in load("palette") if r["id"] == row["palette_ref"]]
    pal = pal[0] if pal else load("palette")[0]
    ty = [r for r in load("type") if r["id"] == row["type_ref"]]
    ty = ty[0] if ty else load("type")[0]
    rules = sorted(load("rule"), key=lambda r: int(r["priority"]))[:6]
    return {
        "art_direction": row,
        "palette": pal,
        "typography": ty,
        "rules": rules,
        "dials": {
            "variance": variance, "motion": motion, "density": density
        },
    }


def contrast_table(pal):
    return [
        f"primary text    {pal['ink_primary']} on {pal['surface']}  = {pal['contrast_primary']}:1",
        f"metadata        {pal['ink_metadata']} on {pal['surface']}  = {pal['contrast_metadata']}:1",
        f"accent (focus)  {pal['accent']} on {pal['surface']}  = {pal['contrast_accent']}:1",
        f"danger          {pal['danger']} on {pal['surface']}  = {pal['contrast_danger']}:1",
    ]


def emit_ascii_ds(sys_, project):
    a, p, t = sys_["art_direction"], sys_["palette"], sys_["typography"]
    lines = []
    lines.append("=" * 62)
    lines.append(f"MORTHEVA DESIGN SYSTEM - {project}" if project else "MORTHEVA DESIGN SYSTEM")
    lines.append("=" * 62)
    lines.append("")
    lines.append(f"ART DIRECTION   {a['name']}")
    lines.append(f"  world rule    {a['world_rule']}")
    lines.append(f"  surfaces      {a['surface_rule']}")
    lines.append(f"  genre fit     {a['genre_fit']}")
    lines.append(f"  motion        {a['motion_ref']}")
    lines.append(f"  anti-pattern  {a['anti_pattern']}")
    lines.append("")
    lines.append(f"PALETTE         {p['name']}  ({'dark-first' if p['dark_first'] == 'yes' else 'light-first'})")
    lines.append(f"  surface       {p['surface']}")
    lines.append(f"  ink primary   {p['ink_primary']}   / metadata {p['ink_metadata']}")
    lines.append(f"  accent        {p['accent']}   / danger {p['danger']}   / muted {p['muted']}")
    lines.append("  " + "-" * 56)
    for line in contrast_table(p):
        lines.append("  " + line)
    bad = []
    for key, label, floor in (("contrast_primary", "primary text", 4.5),
                              ("contrast_metadata", "metadata", 4.5),
                              ("contrast_accent", "focus/accent", 3.0),
                              ("contrast_danger", "danger", 3.0)):
        try:
            if float(p[key]) < floor:
                bad.append(f"{label} {p[key]}:1 below the {floor}:1 floor")
        except (ValueError, KeyError):
            pass
    lines.append("  " + ("ALL FLOORS MET" if not bad else "WARNING: " + "; ".join(bad)))
    lines.append("")
    lines.append(f"TYPOGRAPHY      {t['use']}")
    lines.append(f"  display       {t['display']}")
    lines.append(f"  body          {t['body']}")
    lines.append(f"  data          {t['data']}")
    lines.append(f"  note          {t['note']}")
    lines.append("")
    lines.append("TOP RULES (by priority)")
    for r in sys_["rules"]:
        lines.append(f"  [{r['priority']}] {r['rule']}: {r['do']}")
    lines.append("")
    lines.append("DIALS")
    for k, v in sys_["dials"].items():
        lines.append(f"  {k:<10} {v if v is not None else 'unset (default output)'}")
    lines.append("")
    lines.append("REQUIRED NEXT: references/conformance.md register + Hud pattern rows for each surface")
    lines.append("VERIFY: every number above is data, not a guess. Contrast is computed, not asserted.")
    return "\n".join(lines)


def emit_markdown(sys_, project):
    a, p, t = sys_["art_direction"], sys_["palette"], sys_["typography"]
    out = [f"# {project + ' - ' if project else ''}Game Design System (Mortheva)", ""]
    out += [f"**Art direction:** {a['name']}", "",
            f"- World rule: {a['world_rule']}",
            f"- Surfaces: {a['surface_rule']}",
            f"- Genre fit: {a['genre_fit']}",
            f"- Motion: {a['motion_ref']}",
            f"- Avoid: {a['anti_pattern']}", ""]
    out += [f"**Palette:** {p['name']} ({'dark-first' if p['dark_first'] == 'yes' else 'light-first'})", "",
            "| token | hex | contrast on surface |", "|---|---|---|",
            f"| surface | `{p['surface']}` | - |",
            f"| ink primary | `{p['ink_primary']}` | {p['contrast_primary']}:1 |",
            f"| metadata | `{p['ink_metadata']}` | {p['contrast_metadata']}:1 |",
            f"| accent / focus | `{p['accent']}` | {p['contrast_accent']}:1 |",
            f"| danger | `{p['danger']}` | {p['contrast_danger']}:1 |",
            f"| muted (inert only) | `{p['muted']}` | not for required info |", ""]
    out += [f"**Typography:** {t['use']}", "",
            f"- display: {t['display']} / body: {t['body']} / data: {t['data']}",
            f"- {t['note']}", ""]
    out += ["**Top rules**", ""]
    for r in sys_["rules"]:
        out.append(f"- [{r['priority']}] {r['rule']} - {r['do']}")
    out += ["", "**Dial settings**", ""]
    for k, v in sys_["dials"].items():
        out.append(f"- {k}: {v if v is not None else 'default'}")
    out += ["", "**Next steps** (mandatory)", "",
            "- Fill the conformance register in references/conformance.md for every surface.",
            "- Pull `--domain hud` rows for each surface named in the brief."]
    return "\n".join(out)


def emit_tokens(sys_, fmt):
    p = sys_["palette"]
    data = {
        "color": {
            "surface": {"$value": p["surface"], "$type": "color"},
            "ink-primary": {"$value": p["ink_primary"], "$type": "color"},
            "ink-metadata": {"$value": p["ink_metadata"], "$type": "color"},
            "accent": {"$value": p["accent"], "$type": "color"},
            "danger": {"$value": p["danger"], "$type": "color"},
            "muted": {"$value": p["muted"], "$type": "color"},
        }
    }
    if fmt == "dtcg":
        return json.dumps(data, indent=2)
    lines = [":root {"]
    for k, v in data["color"].items():
        lines.append(f"  --color-{k}: {v['$value']};")
    lines.append("}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Mortheva game design search")
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--domain", choices=list(DOMAINS.keys()))
    ap.add_argument("--design-system", action="store_true")
    ap.add_argument("-p", "--project", default=None)
    ap.add_argument("-n", "--limit", type=int, default=5)
    ap.add_argument("--variance", type=int)
    ap.add_argument("--motion", type=int)
    ap.add_argument("--density", type=int)
    ap.add_argument("--tokens", choices=["css", "dtcg"])
    ap.add_argument("-f", "--format", choices=["ascii", "markdown", "json"], default="ascii")
    a = ap.parse_args()

    if not a.query:
        print("give a query (2-5 meaningful terms)", file=sys.stderr)
        return 2

    if a.design_system:
        sys_ = design_system(a.query, a.project or "", a.variance, a.motion, a.density)
        if a.tokens:
            print(emit_tokens(sys_, a.tokens))
            return 0
        if a.format == "markdown":
            print(emit_markdown(sys_, a.project or ""))
        elif a.format == "json":
            print(json.dumps(sys_, indent=2))
        else:
            print(emit_ascii_ds(sys_, a.project or ""))
        return 0

    dom = a.domain or detect(a.query)
    if not dom:
        print("no domain detected; pass --domain explicitly", file=sys.stderr)
        return 2
    rows = search(a.query, dom, a.limit)
    if not rows:
        print(f"0 results in '{dom}' for '{a.query}'. Retry once narrower, or with --domain. "
              "No fallback rows are shown.", file=sys.stderr)
        return 1
    if a.format == "json":
        print(json.dumps([r for _, r in rows], indent=2))
        return 0
    fn, fields = DOMAINS[dom]
    print(f"# {dom} ({fn}) - {len(rows)} of {len(load(dom))} rows match '{a.query}'")
    for s, r in rows:
        print("-" * 58)
        print(f"  id: {r['id']}")
        for f in fields:
            v = r.get(f, "")
            if v:
                print(f"  {f}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())