#!/usr/bin/env bash
# Uno Ep2 visual re-edit v2 (16 Dec 2026): green mat, result-first opening, brighter LEDs, LEDs visible in tests,
# buzzer visible. Audio = the current narration (placeholder until Emin's new voice). Resumable: frames on disk are skipped.
set -uo pipefail
cd /c/Users/emin/esp32-from-zero
E=uno/video/ep02
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
export EP2_V2=1 UNO_LED_GLOW=bright PBL_SAMPLES=16
"$B" -b -P $E/b3d/ep02_3d.py > $E/build/v2_render.log 2>&1
grep -q Traceback $E/build/v2_render.log && { echo "RENDER FAILED"; exit 1; }
echo "render done $(date +%T)"
.venv/Scripts/python.exe video/b3d/assemble.py $E || exit 1
.venv/Scripts/python.exe tools/build.py $E audio || exit 1
.venv/Scripts/python.exe tools/build.py $E compose || exit 1
cp $E/build/ep02_final.mp4 $E/build/TASLAK/ep02_v2_taslak.mp4
ffmpeg -v error -y -i $E/build/TASLAK/ep02_v2_taslak.mp4 -t 55 -c copy $E/build/TASLAK/ep02_v2_ilk55sn.mp4
ffmpeg -v error -y -i $E/build/TASLAK/ep02_v1_live.mp4 -t 55 -c copy $E/build/TASLAK/ep02_v1_ilk55sn.mp4
echo "ALL DONE $(date +%T)"
