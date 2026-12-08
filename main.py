#!/usr/bin/env python3
"""Entry for make.fun: Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt (gate: 1-180 UTF-8 chars).
Market read at build time (2026-12-08 ~14:08 UTC, Finnhub/Binance
SOL/USDT via public search): SOL ~$59.81, day low $58.68, prior day
high $62.97, down roughly 17% over 7 days. The call commits to one
exact low, $56.37, on the view that $60 has flipped to resistance
and a weak bounce off $58.68 invites a stop sweep into the mid-$56s.
Deterministic, stdlib only, no network.
"""
import os

ENTRY = (
    "SOL prints $56.37 in the next 24 hours: $62.97 rejection, "
    "$60 lost, weak $58.68 bounce \u2014 stops below that low "
    "cascade to the mid-$56 bid."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry length {len(text)} outside the 1-180 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
