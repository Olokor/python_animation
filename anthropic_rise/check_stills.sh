#!/bin/bash
# Dev helper: render one still per narration line of a scene (no video) into stills/<Scene>/.
#   ./check_stills.sh long A03Learning c3_a c3_b c3_c
export CA_NOCLEAR=1 CA_FORMAT=$1 CA_QUALITY=draft
file=scenes_$1.py; scene=$2; shift 2
for k in "$@"; do
  CA_STOPAT=$k python3 -m manim render -s -ql --media_dir stills/media $file $scene 2>&1 | grep -aE "Traceback|Error|line [0-9]+, in" | head -3
  mkdir -p stills/$scene; cp stills/media/images/scenes_*/${scene}_ManimCE_v0.22.1.png stills/$scene/$k.png
done
