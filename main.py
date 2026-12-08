"""BTC Tomorrow call writer.

Derives tomorrow's BTC close target arithmetically from the Dec 5-7 bounce
leg and writes the one-call entry text to entry.txt in the output dir.
Deterministic: fixed inputs, no clock, no network.
"""

import os
from pathlib import Path

# Kraken XBT/USD daily anchors (recorded 2026-12-08T00:29:36Z).
CRASH_HIGH = 59557   # Dec 3 high
BOUNCE_LOW = 40703   # Dec 5 low
BOUNCE_HIGH = 48737  # Dec 7 high (rejected probe)


GIVE_BACK = 0.5  # share of the bounce leg the fade returns


def build_call() -> str:
    bounce_leg = BOUNCE_HIGH - BOUNCE_LOW                 # 8034
    target = round(BOUNCE_HIGH - GIVE_BACK * bounce_leg)  # 44720
    return (
        f"BTC closes 9 Dec at ${target:,} (00:00 UTC 10 Dec): "
        "CME prices only ~3% on the 50bp hike Waller called "
        "'probably necessary,' so a hawkish 25bp-plus-dots print at "
        "19:00 UTC forces unhedged de-risking that returns half "
        f"the ${bounce_leg:,} bounce off ${BOUNCE_LOW:,} "
        f"({BOUNCE_HIGH:,} - 0.5x{bounce_leg:,}). "
        f"Wrong on an hourly close above ${BOUNCE_HIGH:,}."
    )


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_call()
    assert 1 <= len(text) <= 400, len(text)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
