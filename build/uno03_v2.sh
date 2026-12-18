#!/usr/bin/env bash
# Uno Ep3 visual re-edit v2 (18 Dec 2026, STUDIO.md rules, shots by Astra): green mat, result-first opening, LEDs in
# frame during the tests, locked wiring cameras + top-down "every connection" view. Audio = current narration.
# Resumable: frames on disk are skipped. Old v1 frames are moved to b3d/build/shots_v1 before the first run.
set -uo pipefail
cd /c/Users/emin/esp32-from-zero
E=uno/video/ep03
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
S=$E/b3d/build
[ -d $S/shots_v1 ] || { mkdir -p $S/shots_v1 && mv $S/shots/* $S/shots_v1/ && cp $S/shots.json $S/shots_v1/; }
export EP3_V2=1 UNO_LED_GLOW=bright PBL_SAMPLES=16
for shot in cold_car cold_open cold_title servo_intro servo_door servo_pulse wire_servo wire_hc wire_leds step1_sweep \
            test_approach test_open test_close next_teaser outro; do
  "$B" -b -P $E/b3d/ep03_3d.py -- --shots $shot > $E/build/v2_render_$shot.log 2>&1
  grep -q Traceback $E/build/v2_render_$shot.log && { echo "RENDER FAILED $shot"; exit 1; }
  echo "rendered $shot $(date +%T)"
done
.venv/Scripts/python.exe video/b3d/assemble.py $E || exit 1
.venv/Scripts/python.exe tools/build.py $E audio || exit 1
.venv/Scripts/python.exe tools/build.py $E compose || exit 1
mkdir -p $E/build/TASLAK
cp $E/build/ep03_final.mp4 $E/build/TASLAK/uno03_v2_taslak.mp4
ffmpeg -v error -y -i $E/build/TASLAK/uno03_v2_taslak.mp4 -vf scale=1280:-2 -c:v libx264 -crf 26 -c:a aac -b:a 128k $E/build/TASLAK/uno03_v2_720p.mp4
UK_SAMPLES=128 "$B" -b -P $E/b3d/thumb.py > $E/build/v2_thumb.log 2>&1 && node $E/make_thumbs.mjs >> $E/build/v2_thumb.log 2>&1 \
  || echo "THUMBS FAILED (see $E/build/v2_thumb.log)"
echo "ALL DONE $(date +%T)"
