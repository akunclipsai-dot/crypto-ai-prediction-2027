# One Bold Line: Crypto and AI Predictions for 2027

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/akunclipsai-dot/crypto-ai-prediction-2027/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/akunclipsai-dot/crypto-ai-prediction-2027/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

One bold, checkable prediction for crypto and AI in 2027, built for the
[make.fun bounty](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e).

## The entry

`main.py` (Python 3.13, standard library only) writes one line to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`):

> In 2027 Bitcoin activates post-quantum addresses after an AI lab publicly breaks a decade-old key, and Satoshi's untouched million coins get priced as a live risk.

**163 characters** — inside the 1–200 gate. One sharp statement, no list,
no caveat, no hedge.

## Why this line

Researched 8 December 2026 (full 13-point report: `research-crypto-ai.md`
in the workspace, not shipped in the repo):

- **Driver (verified):** on 2 December 2026 the US government said AI
  companies had made discoveries affecting "the security of some
  cryptography currently in use". BTC fell 11–14% on 3 December and ~28%
  close-to-close from 1 to 5 December ($59,621 → $43,018).
- **Mechanism (named, checkable):** BIP-360, Bitcoin's first post-quantum
  address proposal, was merged in February 2026. Activation in 2027 is a
  real milestone that either happens or not.
- **Consequence (named):** about 2.3M BTC are irreducibly quantum-exposed
  (dormant, lost, or Satoshi-era coins — arXiv 2606.14484). Satoshi's
  untouched ~1M coins are the sharpest single instance.
- **Falsifier:** if Bitcoin activates no post-quantum address type in 2027
  and no AI lab publicly demonstrates a break of an old key, this
  prediction is wrong. That is what makes it bold.

## Run it

```sh
python3 main.py                          # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Deterministic: fixed string, no randomness, no network, no clock.
