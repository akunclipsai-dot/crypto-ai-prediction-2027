"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, checkable prediction for crypto and AI in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line (163 characters, researched 8 Dec 2026):
  In 2027 Bitcoin activates post-quantum addresses after an AI lab publicly
  breaks a decade-old key, and Satoshi's untouched million coins get priced
  as a live risk.

Why this line (see research-crypto-ai.md for the full 13-point report):
  * Driver (verified fact): on 2 Dec 2026 the US government said AI
    companies made discoveries affecting "the security of some cryptography
    currently in use"; BTC fell 11-14% on 3 Dec and ~28% close-to-close
    1-5 Dec (from $59,621 to $43,018).
  * Mechanism (named, checkable): BIP-360, Bitcoin's first post-quantum
    address proposal, was merged in Feb 2026; activation in 2027 is a real
    milestone that either happens or not.
  * Consequence (named): ~2.3M BTC are irreducibly quantum-exposed
    (dormant/lost/Satoshi-era coins, arXiv 2606.14484) — Satoshi's untouched
    ~1M coins are the sharpest single instance.
  * Falsifier: no post-quantum activation in 2027, and no public AI-lab
    break demo, means this prediction is wrong. That is what makes it bold.

Python 3.13, standard library only, fully deterministic: the output is a
fixed string, no randomness, no network, no clock.
"""

import os

ENTRY = (
    "In 2027 Bitcoin activates post-quantum addresses after an AI lab "
    "publicly breaks a decade-old key, and Satoshi's untouched million "
    "coins get priced as a live risk."
)

GATE_MIN = 1
GATE_MAX = 200


def main() -> None:
    if not GATE_MIN <= len(ENTRY) <= GATE_MAX:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, outside the "
            f"{GATE_MIN}-{GATE_MAX} gate"
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be exactly one line")
    if "2027" not in ENTRY or "Bitcoin" not in ENTRY:
        raise SystemExit("entry must name the year and the subject")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
