"""Christmas Day Bitcoin Call — a reasoned forecast, not a coin flip.

Written to /output/entry.txt. One text, 1-800 characters.

The call, made 7 Dec 2026 with BTC at ~$48k after a leverage
washout ($53.6k -> $42.9k, then +11% in a day on $498M of
liquidations, 60% of them shorts): BTC closes Christmas Day at
$51,500 — the 7-day midpoint, the level a basing market re-tests
first. The reasoning names the mechanism (squeeze fuel spent, panic
spent), the cap (a -46% YTD downtrend makes this a bounce inside a
bear market, not a reversal), the calendar effect (the thinnest
liquidity of the year), and an explicit invalidation level, so the
forecast can be graded on its logic, not just its number.
"""

import os

CALL = (
    "CALL: BTC closes Christmas Day (25 Dec, 00:00 UTC) at $51,500. "
    "Range $45,000-$58,000.\n"
    "Why: (1) The December slide ($53.6k to $42.9k) was leverage, not spot "
    "capitulation: $498M liquidated on 7 Dec, 60% of it shorts, and price "
    "snapped back +11% in a day. The squeeze fuel is spent, but so is the "
    "panic. (2) Mean reversion: $51.5k is the 7-day midpoint, the level a "
    "basing market re-tests first. (3) Christmas week is the thinnest "
    "liquidity of the year: moves exaggerate, but with no catalyst "
    "scheduled, exaggeration fades into the print. (4) The year's trend is "
    "down (-46% YTD), which caps the call: a bounce inside a bear market, "
    "not a reversal.\n"
    "Invalidation: a daily close below $42,900 before the 20th breaks the "
    "base, and the call with it."
)

assert 1 <= len(CALL) <= 800, len(CALL)
assert CALL.encode("utf-8"), "must be valid UTF-8"
assert CALL.strip(), "must not be only white space"

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
target = os.path.join(OUT, "entry.txt")
with open(target, "w", encoding="utf-8") as f:
    f.write(CALL)
os.chmod(target, 0o644)
print(f"wrote call ({len(CALL)} chars)")
