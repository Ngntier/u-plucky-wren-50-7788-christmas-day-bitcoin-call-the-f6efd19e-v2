"""Christmas Day Bitcoin Call — entry writer.

Writes a short, reasoned BTC forecast for Christmas Day 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the entry text is fixed
data, so every run produces byte-identical output.
"""

import os

# Entry researched 7 Dec 2026: BTC ~$47,700, rebounding ~17% from the
# $40,800 low of 5 Dec (weakest since Jan 2024) after a quantum-encryption
# scare; US spot ETFs -$1.4bn in December after a record -$6.2bn November.
# Entry is 792 chars, inside the 1-800 limit; the call is $52,000 with a
# $44,000-$58,000 range at 50% confidence, invalidated below $40,000.
ENTRY = (
    "Bitcoin trades near $47,700 on 7 Dec, up 17% from Saturday's $40,800 "
    "low, weakest since Jan 2024, after a quantum-encryption scare "
    "triggered the sharpest selloff since FTX. BTC is down ~37% in 30 "
    "days; US spot ETFs lost $1.4bn in December after a record $6.2bn "
    "November outflow, IBIT alone down $1.1bn. Two forces decide "
    "Christmas. First, the Fed's 9 Dec decision: a dovish cut reprices "
    "risk and can flip ETF flows positive, the fastest fuel for a relief "
    "rally. Second, the quantum story: AI firms have played down the "
    "threat, and a credible post-quantum plan would strip the fear "
    "premium. The bounce is capped under $48,700. Call: $52,000 on "
    "Christmas Day, range $44,000-$58,000, confidence 50%. Invalidation: "
    "a daily close below $40,000, breaking the December low and "
    "confirming a bear leg."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
