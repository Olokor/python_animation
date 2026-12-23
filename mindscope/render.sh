#!/bin/bash
# Render scenes at 1080p30. Usage: ./render.sh s00_cold_open:ColdOpen s01_invent_money:L01InventMoney ...
cd "$(dirname "$0")"
mkdir -p logs
for spec in "$@"; do
  f=${spec%%:*}; s=${spec##*:}
  echo "[$(date +%H:%M:%S)] start $s" >> logs/render.log
  if manim -r 1920,1080 --fps 30 --disable_caching "scenes/$f.py" "$s" > "logs/$s.log" 2>&1; then
    echo "[$(date +%H:%M:%S)] done  $s" >> logs/render.log
  else
    echo "[$(date +%H:%M:%S)] FAIL  $s" >> logs/render.log
  fi
done
