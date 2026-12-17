"""Midnight Cafe - Vanilla Coffee Room Scent Recipe.

Deterministic, stdlib-only entry program for the make.fun competition
"Luxury Vanilla Coffee Room Scent Recipe". It writes one short English
recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The recipe uses only ordinary kitchen ingredients and stays a room
scent: no skin application, no flammable solvents. After writing, the
program reads the file back and verifies it is valid UTF-8 within the
1-800 character gate before reporting its length and sha256.
"""

import hashlib
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

TITLE = "Midnight Cafe - Vanilla Coffee Room Scent"

INGREDIENTS = [
    ("250 ml", "water"),
    ("2 tbsp", "ground coffee"),
    ("1 tsp", "vanilla extract"),
    ("1", "cinnamon stick, snapped in half"),
    ("3", "whole cloves"),
    ("1 strip", "orange peel"),
    ("a pinch of", "ground nutmeg"),
]

METHOD = (
    "Warm the water until it just steams. Stir in the coffee, vanilla, "
    "cinnamon and cloves, then the peel and nutmeg. Simmer gently for "
    "5 minutes, never boiling. Cover and rest 20 minutes so the vanilla "
    "softens the coffee's edge. Strain into a small open bowl and set "
    "it on a side table."
)

SCENT = (
    "First sweet vanilla, then dark roasted coffee, with cinnamon "
    "warmth underneath - a quiet cafe after closing."
)

CARE = (
    "Warm again for 2 minutes to refresh; discard after 2 days. "
    "Room scent only: never apply to skin, never drink, keep away "
    "from flames and pets."
)


def build_recipe():
    """Assemble the recipe text from the ingredient data and prose."""
    need = "; ".join("%s %s" % (amount, item) for amount, item in INGREDIENTS)
    parts = [TITLE, "", "You need: %s." % need, "", METHOD, "", SCENT, CARE]
    return "\n".join(parts) + "\n"


def main():
    text = build_recipe()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back the bytes and verify the gate before reporting.
    raw = open(OUTPUT_PATH, "rb").read()
    decoded = raw.decode("utf-8")
    assert decoded == text, "read-back differs from written text"
    assert 1 <= len(decoded) <= 800, "gate: %d chars" % len(decoded)
    assert decoded.strip(), "gate: text is only whitespace"
    print(
        "entry.txt: %d chars, sha256 %s"
        % (len(decoded), hashlib.sha256(raw).hexdigest())
    )


if __name__ == "__main__":
    main()
