#!/usr/bin/env bash
# Render all chapters at 1080p30 (2 in parallel). Usage: ./render_all.sh [jobs]
set -euo pipefail
cd "$(dirname "$0")"
jobs="${1:-2}"
mkdir -p logs
printf "%s\n" ch06 ch08 ch04 ch05 ch03 ch02 ch07 ch01 ch09 ch10 | \
  xargs -P "$jobs" -I{} sh -c './render.sh {} h > logs/{}.log 2>&1 && echo "done {}" || { echo "FAILED {} (see logs/{}.log)"; exit 255; }'
python3 sync_voiceover.py assemble
