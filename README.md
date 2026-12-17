# Midnight Cafe — Luxury Vanilla Coffee Room Scent Recipe

[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/danielhutapea36/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557-entry/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/danielhutapea36/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557-entry/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

Entry for the make.fun competition **"Luxury Vanilla Coffee Room Scent Recipe"**
(`u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557`, $2 USDC, free entry).
Entries close 20 Dec 2026 07:03 WIB; R1 cutoff 18 Dec 2026 07:03 WIB.

## What the entry does

`main.py` (Python 3, stdlib only, deterministic, no network, no secrets)
writes one short English recipe to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). After writing it reads the
file back and verifies the gate: valid UTF-8, 1–800 characters, not only
whitespace. The artifact is **746 characters / 133 words**.

## The recipe concept

**"Midnight Cafe"** — a simmer-pot room scent built from seven ordinary
kitchen ingredients: water, ground coffee, vanilla extract, cinnamon,
cloves, orange peel and nutmeg. The method is a single gentle simmer
followed by a covered rest, then straining into an open bowl.

Why this balance works for the judge's brief:

- **Balanced luxury aroma:** vanilla leads, coffee follows, cinnamon and
  clove sit underneath. The 20-minute covered rest is the balancing move —
  it lets the vanilla soften the coffee's edge instead of letting the
  roast dominate, so no single note overwhelms the rest.
- **Originality:** the combination is not the obvious vanilla-plus-coffee
  pair. Orange peel lifts the top note, a pinch of nutmeg adds warmth,
  and the "quiet cafe after closing" framing gives the scent a scene
  rather than a generic "smells nice".
- **Reproducible:** every ingredient has an exact amount, every step has
  a time or a visible cue ("just steams", "never boiling"), and the
  refresh rule (warm again 2 minutes, discard after 2 days) tells the
  reader how to keep it.
- **Room-only safety:** the text says so twice in plain words — "Room
  scent only: never apply to skin, never drink, keep away from flames
  and pets" — and uses no alcohol, no essential oils and no flammable
  solvent of any kind.

## How it is built

- `main.py` — assembles the recipe from a data-driven ingredient list
  (`INGREDIENTS`) plus fixed prose blocks, writes it, then reads the
  bytes back and asserts the gate before printing the char count and
  sha256. Written in two genuine edit passes (v1, then an improvement
  pass that restructured the text into a data-driven single-line
  ingredient list, tightened the wording under the 800-char gate, and
  added the byte read-back verification).
- `test_entry.py` — 4 stdlib tests: determinism (two runs byte-identical),
  gate (1–800 chars, valid UTF-8), ingredients listed with amounts, and
  room-only safety (no skin-application or flammable-solvent language).
- `LICENSE` — MIT.

## Verification

```
$ python3 test_entry.py
PASS test_determinism
PASS test_gate
PASS test_ingredients_with_amounts
PASS test_room_only_safety
4/4 tests passed
```

Artifact: `entry.txt`, 746 chars, 133 words, sha256
`4ff4cb269533805f8706d432c6e2aad5502967069b953095bd22b2ea1703837b`.

Kit: fresh tarball from
`https://make.fun/c/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/kit`,
sha256 `a8528498c33cc69d6c4ac51fc49a03a846bec2c920a8e8064786ff0b2a4f73e9`
(matches the `x-kit-tarball-sha256` header), 8/8 files verified against
`kit.json`. Gate and judge brief re-verified from the fresh kit's
`competition.yaml` and `RULES.txt` (harness program/v1, gate 1–800 chars).

## Sources and decisions

- Competition rules, gate and judge brief: the fresh kit (`competition.yaml`,
  `RULES.txt`), fetched 17 Dec 2026 ~23:38 WIB.
- Concept only (not text) reused from the v1 build note: a vanilla-coffee
  room scent from ordinary kitchen ingredients. All v2 code and recipe
  wording were written fresh in this session; v1's `main.py` and recipe
  text were not copied.

## Why this is a v2 rebuild

v1 was built 16 Dec 2026 ~19:40 WIB in
`u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557-entry/`, **before**
the competition opened (opens 17 Dec 2026 07:03 WIB), so v1 can never be
submitted — the make.fun `thinking_in_window` check would reject it. This
directory is a fresh rebuild written after opening, in a new session, with
new code and a newly worded recipe. v1 must not be copied or submitted.

## Not done by this builder (worker to do)

Kit init anchor (`.makefun/freshness.json` — needs the keypair, which this
build must not touch), GitHub repo creation + push, bundle, local check,
submit.
