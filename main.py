#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one exact SOL/USD price call for tomorrow, plus the single
catalyst behind it, to /output/entry.txt.

The call is fixed and deterministic: SOL closes tomorrow at $63.30,
sweeping the $63.20 short-liquidation cluster after the Solana
post-quantum working group announcement. No network access, no
external input, no hedging.
"""

import os

CALL = (
    "SOL closes tomorrow at $63.30 as the Solana post-quantum working "
    "group announcement triggers a short squeeze through the $63.20 "
    "liquidation cluster."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


HEDGING_WORDS = ("maybe", "could", "might", "possibly", "perhaps", "likely")


def validate(text: str) -> None:
    """Gate the call before it is written: 1-160 chars, one day,
    one target price, no hedging."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"call must be 1-160 chars, got {len(text)}")
    if "tomorrow" not in text:
        raise ValueError("call must name the day (tomorrow)")
    if "$63.30" not in text:
        raise ValueError("call must name the exact target price")
    lowered = text.lower()
    for word in HEDGING_WORDS:
        if word in lowered:
            raise ValueError(f"call hedges with {word!r}")


def main() -> None:
    validate(CALL)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the folder itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
