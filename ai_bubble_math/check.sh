#!/bin/bash
# Dev helper: one still per narration line (no video). ./check.sh long M02Scaling m2_a m2_b ...
export CA_NOCLEAR=1 CA_FORMAT=$1 CA_QUALITY=draft CA_CHANNEL=mindscope
file=scenes_$1.py; scene=$2; shift 2
for k in "$@"; do
  CA_STOPAT=$k python3 -m manim render -s -ql --media_dir stills/media $file $scene 2>&1 | grep -aE "Traceback|Error|line [0-9]+, in" | head -4
  mkdir -p stills/$scene; cp stills/media/images/scenes_*/${scene}_ManimCE_v0.22.1.png stills/$scene/$k.png
done
