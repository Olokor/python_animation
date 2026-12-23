#!/usr/bin/env bash
# Render every scene at 1920x1080 / 30 fps (silent, timed mode) in parallel.
# usage: ./render_all.sh [jobs]
set -euo pipefail
cd "$(dirname "$0")"
JOBS=${1:-2}
export PYTHONPATH=.
mkdir -p build/logs
cat <<LIST | xargs -P "$JOBS" -L 1 bash -c 'manim --resolution 1920,1080 --frame_rate 30 --disable_caching --progress_bar none "scenes/$0.py" "$1" > "build/logs/$1.log" 2>&1 && echo "ok $1" || { echo "FAILED $1"; exit 255; }'
scene03_weaponized_lies Scene03_WeaponizedLies
scene05_misinformation_network Scene05_MisinformationNetwork
scene08_critical_thinking Scene08_CriticalThinking
scene06_human_psychology Scene06_HumanPsychology
scene02_post_truth Scene02_PostTruth
scene04_internet_credibility Scene04_InternetCredibility
scene07_facts_opinions Scene07_FactsAndOpinions
scene09_conclusion Scene09_Conclusion
scene01_information_world Scene01_InformationWorld
LIST
python3 tools/assemble.py
