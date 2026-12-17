"""Tests for the Midnight Cafe room-scent entry (main.py).

Run: python3 test_entry.py
All tests are stdlib-only and run main.py in a temp output dir.
"""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")

BANNED = ("alcohol", "ethanol", "vodka", "rubbing", "flammable",
          "massage", "moisturiser", "moisturizer", "perfume oil")


def run_main(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    result = subprocess.run([sys.executable, MAIN], env=env,
                            capture_output=True, text=True)
    assert result.returncode == 0, "main.py failed: %s" % result.stderr
    return open(os.path.join(out_dir, "entry.txt"), "rb").read()


def test_determinism():
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        assert run_main(d1) == run_main(d2), "two runs differ"


def test_gate():
    with tempfile.TemporaryDirectory() as d:
        raw = run_main(d)
        text = raw.decode("utf-8")  # raises if not valid UTF-8
        assert 1 <= len(text) <= 800, "gate: %d chars" % len(text)
        assert text.strip(), "gate: text is only whitespace"


def test_ingredients_with_amounts():
    with tempfile.TemporaryDirectory() as d:
        text = run_main(d).decode("utf-8").lower()
        for ingredient in ("water", "coffee", "vanilla", "cinnamon",
                           "cloves", "orange peel", "nutmeg"):
            assert ingredient in text, "missing ingredient: %s" % ingredient
        for amount in ("250 ml", "2 tbsp", "1 tsp", "3 whole cloves"):
            assert amount in text, "missing amount: %s" % amount
        assert "warm" in text and "simmer" in text and "strain" in text


def test_room_only_safety():
    with tempfile.TemporaryDirectory() as d:
        text = run_main(d).decode("utf-8")
        low = text.lower()
        assert "room scent only" in low, "missing room-only statement"
        assert "never apply to skin" in low, "missing no-skin warning"
        for word in BANNED:
            assert word not in low, "banned word present: %s" % word


if __name__ == "__main__":
    tests = [test_determinism, test_gate,
             test_ingredients_with_amounts, test_room_only_safety]
    passed = 0
    for test in tests:
        test()
        passed += 1
        print("PASS %s" % test.__name__)
    print("%d/%d tests passed" % (passed, len(tests)))
