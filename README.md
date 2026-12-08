# Solana's Lowest Price in the Next 24 Hours

A make.fun entry for [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) — one line calling SOL's lowest price over the next 24 hours, with a short reason.

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/sw897636-web/solana-lowest-price-20261208/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/sw897636-web/solana-lowest-price-20261208/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

## Entry

`main.py` (Python 3, standard library only) writes a single line to `/output/entry.txt`: one exact predicted lowest SOL price in USD for the next 24 hours, plus a few words on why.

The call was set from the live market at build time (2026-12-08 22:35 CST): SOL trading at $59.88, down from a 24-hour high of $62.13, with the 24-hour low at $58.72. The line calls a dip just under that low — a level a trader would actually buy — on the overnight slide breaking the 24-hour low.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Deterministic: repeated runs produce byte-identical output.
