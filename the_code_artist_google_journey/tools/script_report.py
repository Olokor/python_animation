"""Word count and runtime estimate for the narration, chapter by chapter.

    python tools/script_report.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import narration as N  # noqa: E402

WPS = 2.75          # en-US-GuyNeural at +5% speaks roughly 165 words a minute
PAUSE_PER_BLOCK = 0.9  # average animation overhang and breathing room per voiceover block

total_words = total_secs = 0.0
print(f"{'Chapter':<16}{'Blocks':>7}{'Words':>8}{'Est. time':>11}")
for name, blocks in N.CHAPTERS.items():
    words = sum(len(re.sub(r"<bookmark[^>]*/>", "", b).split()) for b in blocks)
    secs = words / WPS + PAUSE_PER_BLOCK * len(blocks)
    total_words += words
    total_secs += secs
    print(f"{name:<16}{len(blocks):>7}{words:>8}{int(secs // 60):>8}:{int(secs % 60):02d}")
print("-" * 42)
print(f"{'TOTAL':<16}{'':>7}{int(total_words):>8}{int(total_secs // 60):>8}:{int(total_secs % 60):02d}")
