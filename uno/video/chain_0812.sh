#!/bin/bash
# 8 Dec: one heavy job at a time (the low-memory reaper killed the parallel run)
R=/c/Users/emin/esp32-from-zero; cd $R
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
PY=.venv/Scripts/python.exe
st() { echo "$(date +%H:%M) $*"; }
cd uno/video/ep02/b3d
for s in hc_burst cold_car; do "$B" -b -P ep02_3d.py -- --shots $s > build/rerender2_$s.log 2>&1; st "ep02 3D $s exit $?"; done
cd $R
for l in hi pt es tr; do $PY tools/dub.py uno/video/ep02 $l --report > uno/video/ep02/build/dub_${l}_report.log 2>&1; st "ep02 dub $l $? $(grep -a 'need shortening' uno/video/ep02/build/dub_${l}_report.log)"; done
for l in tr hi pt es; do $PY tools/dub.py uno/video/ep03 $l --report > uno/video/ep03/build/dub_${l}_report.log 2>&1; st "ep03 dub $l $? $(grep -a 'need shortening' uno/video/ep03/build/dub_${l}_report.log)"; done
cd uno/video/ep03/b3d
for s in cold_car cold_open cold_title servo_intro servo_door servo_pulse wire_servo wire_hc wire_leds step1_sweep test_approach test_open test_close next_teaser outro; do
  "$B" -b -P ep03_3d.py -- --shots $s > build/render_$s.log 2>&1; st "ep03 3D $s exit $? $(grep -c '^frame' build/render_$s.log) frames"
done
st CHAIN_DONE
