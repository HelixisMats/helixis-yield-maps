"""Update the example product prices in every map at once.

Usage:  python set_prices.py LC10=12500 LC20=22000 integration=40 fixed=0 example=false
Only the values you give are changed. `example=false` hides the
"Example prices – not a quote" badge once real list prices are entered.
"""
import re
import sys
from pathlib import Path

KEYS = {"LC10": "LC10", "LC20": "LC20", "integration": "integrationPct", "fixed": "fixedEUR", "example": "isExample"}

def main(args):
    new = {}
    for a in args:
        k, _, v = a.partition("=")
        if k not in KEYS or not v:
            sys.exit(f"Unknown or empty setting: {a}\n{__doc__}")
        new[KEYS[k]] = v.lower() if k == "example" else str(float(v)).rstrip("0").rstrip(".")
    if not new:
        sys.exit(__doc__)
    for f in sorted(Path(__file__).parent.glob("maps/*.html")):
        h = f.read_text(encoding="utf-8")
        m = re.search(r"const PRICING=\{([^}]*)\};", h)
        if not m:
            print("skipped (no PRICING):", f.name)
            continue
        body = m.group(1)
        for k, v in new.items():
            body = re.sub(rf"\b{k}:[^,}}]*", f"{k}:{v}", body)
        f.write_text(h[:m.start(1)] + body + h[m.end(1):], encoding="utf-8")
        print("updated", f.name, "->", body)

if __name__ == "__main__":
    main(sys.argv[1:])
