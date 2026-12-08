#!/bin/bash
R=/c/Users/emin/esp32-from-zero; cd $R; PY=.venv/Scripts/python.exe
until grep -q "QUEUE3_DONE" uno/video/queue3_0812.log; do sleep 30; done
st() { echo "$(date +%H:%M) $*"; }
$PY tools/dub.py uno/video/ep02 tr --report > uno/video/ep02/build/dub_tr_report2.log 2>&1; st "ep02 dub2 tr $? $(grep -a 'need shortening' uno/video/ep02/build/dub_tr_report2.log)"
for l in tr hi pt es; do $PY tools/dub.py uno/video/ep03 $l --report > uno/video/ep03/build/dub_${l}_report2.log 2>&1; st "ep03 dub2 $l $? $(grep -a 'need shortening' uno/video/ep03/build/dub_${l}_report2.log)"; done
for ep in ep02 ep03; do for l in tr hi pt es; do
  rep=uno/video/$ep/build/dub_${l}_report2.log
  ids=$(grep -a "<-- shorten" $rep | cut -d: -f1 | paste -sd, -)
  [ -z "$ids" ] && continue
  PYTHONIOENCODING=utf-8 $PY tools/cbx_fixline.py uno/video/$ep $l $ids > uno/video/$ep/build/fixline_$l.log 2>&1; st "$ep fixline $l [$ids] $?"
  $PY tools/dub.py uno/video/$ep $l --report > uno/video/$ep/build/dub_${l}_report3.log 2>&1; st "$ep dub3 $l $? $(grep -a 'need shortening' uno/video/$ep/build/dub_${l}_report3.log)"
done; done
st QUEUE45_DONE
