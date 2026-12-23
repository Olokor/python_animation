#!/usr/bin/env bash
# Render MindScope Episode 2 (silent, timed mode) at 30 fps:
#   main documentary 1920x1080, vertical short 1080x1920.
# usage: ./render_ep02.sh [main|short|all] [jobs]
set -euo pipefail
cd "$(dirname "$0")"
WHAT=${1:-all}; JOBS=${2:-2}
export PYTHONPATH=.
mkdir -p build/logs
if [[ "$WHAT" == main || "$WHAT" == all ]]; then
cat <<LIST | xargs -P "$JOBS" -L 1 bash -c '[[ -z "${FORCE:-}" && -f "media/videos/$0/1080p30/$1.mp4" ]] && { echo "skip $1 (already rendered)"; exit 0; }; manim --resolution 1920,1080 --frame_rate 30 --disable_caching --progress_bar none "scenes_ep02/$0.py" "$1" > "build/logs/$1.log" 2>&1 && echo "ok $1" || { echo "FAILED $1 (see build/logs/$1.log)"; exit 255; }'
e2s4_averages E2S4_Averages
e2s3_charts E2S3_Charts
e2s2_context E2S2_Context
e2s6_correlation E2S6_Correlation
e2s1_power_of_a_number E2S1_PowerOfANumber
e2s5_denominator E2S5_Denominator
e2s7_selective E2S7_Selective
e2s8_better_reader E2S8_BetterReader
e2s9_revelation E2S9_Revelation
LIST
python3 tools/assemble.py ep02
fi
if [[ "$WHAT" == short || "$WHAT" == all ]]; then
manim --resolution 1080,1920 --frame_rate 30 --disable_caching --progress_bar none scenes_ep02/e2_short.py E2Short_HowNumbersLie > build/logs/E2Short.log 2>&1 && echo "ok short"
python3 tools/assemble.py ep02_short
fi
