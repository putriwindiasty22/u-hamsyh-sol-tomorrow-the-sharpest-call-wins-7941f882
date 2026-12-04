#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes a one-or-two-sentence Solana (SOL) price call for tomorrow
(5 December 2026) to /output/entry.txt.

The call is deterministic: its levels are hardcoded constants grounded in
SOL's real market on 4 December 2026 (trading near $67, after defending the
$62.35 low of 3 December and reclaiming $67 following a ~28% slide over the
prior month). No network access, no secrets, standard library only.
"""

import os
import sys

# Grounded market snapshot, 4 December 2026 (SOL/USD, spot):
#   price at build time: ~$67
#   3 December 2026: open $70.56, low $62.35 (rounded to $62 in the call),
#   close $68.76
#   2 December 2026 close: $70.55
#   30-day return: about -28%; 7-day return: about -6%
PRICE_NOW = 67
DEC3_LOW = 62
DEC3_CLOSE = 68.76
TARGET_LOW = 68
TARGET_HIGH = 70
INVALIDATION = 64

CALL = (
    f"SOL lands ${TARGET_LOW}-${TARGET_HIGH} on 5 December: buyers defended "
    f"the ${DEC3_LOW} low on 3 December and reclaimed ${PRICE_NOW} after a "
    f"28% monthly slide, so the bounce holds into tomorrow. "
    f"Wrong if SOL closes below ${INVALIDATION}."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    text = CALL

    # Self-check: valid UTF-8 text, 1-300 characters, not only whitespace.
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: call is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 300):
        print(f"error: call is {len(text)} characters, must be 1-300",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: call is only whitespace", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(encoded)
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
