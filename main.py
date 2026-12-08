#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Entry for the make.fun bounty
https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703

Writes the formula (1-280 chars) to /output/entry.txt.
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00,'My AI farmed while I slept.' "
    "Loop: how much? "
    "CAPTIONS: word-by-word, Inter bold white, yellow $/times, lower-third. "
    "BEATS: 02:00,03:30,05:00 1 line each; 15s failure; "
    "24s balance; 28s Q tomorrow. "
    "TOOLS: CapCut 48pt; ElevenLabs voice. "
    "SERIES: same alarm."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
