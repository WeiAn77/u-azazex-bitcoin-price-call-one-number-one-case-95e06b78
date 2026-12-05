"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Writes a <=280-character Bitcoin forecast for 21:00 WIB (14:00 UTC)
on 5 December 2026 to /output/entry.txt (the program/v1 harness
contract): one definite number plus the reasoning behind it.

Anchored to live market data researched on 2026-12-05 ~07:25 WIB
(00:25 UTC): BTC had just broken below $50,000 for the first time
since 2024, trading near $45,400-$48,600 after a -14% day (Dec 4
close $52,190, intraday low $42,000), below the $52,900 realized
price, on an AI-stock selloff spreading into crypto. With the target
hour ~7 hours away and no bid visible above the breakdown, the base
case is continued drift lower, not a reclaim of $50,000.
"""

import os

# --- The forecast -------------------------------------------------------
# One number for 21:00 WIB, 5 Dec 2026, the case, and what voids it.
CALL = (
    "BTC $44,800 at 21:00 WIB: breaking $50,000 and the $52,900 "
    "realized price in its worst week since the FTX collapse unleashed "
    "forced selling, futures piling in as spot fell, sliding toward "
    "the $42,000 low. "
    "Wrong if BTC reclaims $50,000 - dip buyers stepped in."
)

MAX_CHARS = 280


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    assert "$44,800" in text and "21:00 WIB" in text, "entry must name the price and the target hour"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"[{len(text)} chars -> /output/entry.txt]")


if __name__ == "__main__":
    main()
