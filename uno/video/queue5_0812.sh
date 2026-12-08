#!/bin/bash
# after the second report pass: re-narrate every line that still overflows with other seeds (cbx_fixline keeps the
# take that fits its slot, has no long pause and the best Whisper match), then report again
R=/c/Users/emin/esp32-from-zero; cd $R; PY=.venv/Scripts/python.exe
until grep -q "QUEUE4_DONE" uno/video/queue4_0812.log; do sleep 30; done
st() { echo "$(date +%H:%M) $*"; }
for ep in ep02 ep03; do for l in tr hi pt es; do
  rep=uno/video/$ep/build/dub_${l}_report2.log
  ids=$(grep -a "<-- shorten" $rep | cut -d: -f1 | paste -sd, -)
  [ -z "$ids" ] && continue
  PYTHONIOENCODING=utf-8 $PY tools/cbx_fixline.py uno/video/$ep $l $ids > uno/video/$ep/build/fixline_$l.log 2>&1; st "$ep fixline $l [$ids] $?"
  $PY tools/dub.py uno/video/$ep $l --report > uno/video/$ep/build/dub_${l}_report3.log 2>&1; st "$ep dub3 $l $? $(grep -a 'need shortening' uno/video/$ep/build/dub_${l}_report3.log)"
done; done
st QUEUE5_DONE
