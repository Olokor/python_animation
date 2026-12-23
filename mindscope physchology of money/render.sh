#!/usr/bin/env bash
# Usage: ./render.sh ch01 [quality]   quality: l (preview 480p15) | h (1080p30, default)
set -euo pipefail
cd "$(dirname "$0")"
ch="$1"; q="${2:-h}"
cls="Ch${ch#ch}"
if [ "$q" = "l" ]; then flags="-ql"; else flags="-qh --fps 30"; fi
manim $flags --disable_caching -o "$ch" "chapters/$ch.py" "$cls"
