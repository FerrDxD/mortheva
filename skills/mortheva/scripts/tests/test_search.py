#!/usr/bin/env python3
"""Mortheva self-tests. Run: python scripts/tests/test_search.py

These test the contract, not the prose: a 0-result must never be dressed as
data, every palette must clear its contrast floor, and the search modes must
return the rows their query names. If these fail, the skill is lying.
"""
import csv
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEARCH = os.path.join(ROOT, "scripts", "search.py")
BUILD = os.path.join(ROOT, "scripts", "build_data.py")
FAILS = []


def run(args):
    p = subprocess.run([sys.executable, SEARCH] + args, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + ((" -- " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def main():
    # build data first; a floor violation must fail the build
    b = subprocess.run([sys.executable, BUILD], capture_output=True, text=True)
    check("build_data passes contrast floors", b.returncode == 0,
          (b.stderr or "").strip().splitlines()[-1] if b.returncode else "")

    rc, out, err = run(["horror archive documents dread", "--design-system", "-p", "T"])
    check("design-system returns an art direction", "ART DIRECTION" in out and "PALETTE" in out)
    check("design-system prints computed contrast", ":1" in out and "WARNING" not in out,
          "a floor warning in the default palette means the data is broken")
    check("design-system lists typed fonts", "display" in out and "data" in out)

    rc, out, err = run(["clue tray board", "--domain", "hud"])
    check("hud domain returns the clue-tray row", "Clue tray" in out)
    check("no fabricated rows", "of 14 rows match" in out, out.splitlines()[0] if out else "")

    rc, out, err = run(["quantum toaster", "--domain", "rule"])
    check("0-result is honest (exit != 0, no rows)", rc != 0 and "0 results" in err and "hud" not in out)
    check("0-result offers the retry contract", "Retry once narrower" in err)

    rc, out, err = run(["--design-system"])
    check("missing query is refused", rc != 0)

    rc, out, err = run(["cyberpunk neon city", "--domain", "palette"])
    check("palette domain returns a row with an id", rc == 0 and "id:" in out)

    breaches = []
    with open(os.path.join(ROOT, "data", "palettes.csv"), encoding="utf-8") as f:
        for row in list(csv.DictReader(f)):
            if (float(row["contrast_primary"]) < 4.5 or float(row["contrast_metadata"]) < 4.5
                    or float(row["contrast_accent"]) < 3.0 or float(row["contrast_danger"]) < 3.0):
                breaches.append(row["id"])
    check("every palette row clears its contrast floor", not breaches, ",".join(breaches))

    conformance = open(os.path.join(ROOT, "data", "conformance.csv"), encoding="utf-8").read().splitlines()
    header = conformance[0].split(",")
    check("conformance register has an owner and a status column",
          "owner" in header and "status" in header)
    check("no conformance row is missing an owner",
          all(len(r.split(",")) > 6 and r.split(",")[6].strip() for r in conformance[1:]))

    print()
    print(f"{'ALL PASS' if not FAILS else str(len(FAILS)) + ' FAILING'}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())