#!/bin/bash
# strictly one heavy process at a time (Blender + Chatterbox together got reaped twice)
R=/c/Users/emin/esp32-from-zero; cd $R; PY=.venv/Scripts/python.exe
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
st() { echo "$(date +%H:%M) $*"; }
for l in hi pt es; do $PY tools/dub.py uno/video/ep03 $l --report > uno/video/ep03/build/dub_${l}_report2.log 2>&1; st "ep03 dub2 $l $? $(grep -a 'need shortening' uno/video/ep03/build/dub_${l}_report2.log)"; done
for ep in ep02 ep03; do for l in tr hi pt es; do
  rep=uno/video/$ep/build/dub_${l}_report2.log
  [ -f $rep ] || continue
  ids=$(grep -a "<-- shorten" $rep | cut -d: -f1 | paste -sd, -)
  [ -z "$ids" ] && continue
  PYTHONIOENCODING=utf-8 $PY tools/cbx_fixline.py uno/video/$ep $l $ids > uno/video/$ep/build/fixline_$l.log 2>&1; st "$ep fixline $l [$ids] $?"
  $PY tools/dub.py uno/video/$ep $l --report > uno/video/$ep/build/dub_${l}_report3.log 2>&1; st "$ep dub3 $l $? $(grep -a 'need shortening' uno/video/$ep/build/dub_${l}_report3.log)"
done; done
st DUBS_DONE
cd uno/video/ep03/b3d
for s in servo_intro servo_door servo_pulse wire_servo wire_hc wire_leds step1_sweep test_approach test_open test_close next_teaser outro; do
  "$B" -b -P ep03_3d.py -- --shots $s > build/render_$s.log 2>&1; st "ep03 3D $s exit $? $(grep -c '^frame' build/render_$s.log) frames"
done
st SEQ_DONE
