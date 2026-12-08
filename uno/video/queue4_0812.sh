#!/bin/bash
R=/c/Users/emin/esp32-from-zero; cd $R; PY=.venv/Scripts/python.exe
until grep -q "QUEUE3_DONE" uno/video/queue3_0812.log; do sleep 30; done
st() { echo "$(date +%H:%M) $*"; }
$PY tools/dub.py uno/video/ep02 tr --report > uno/video/ep02/build/dub_tr_report2.log 2>&1; st "ep02 dub2 tr $? $(grep -a 'need shortening' uno/video/ep02/build/dub_tr_report2.log)"
for l in tr hi pt es; do $PY tools/dub.py uno/video/ep03 $l --report > uno/video/ep03/build/dub_${l}_report2.log 2>&1; st "ep03 dub2 $l $? $(grep -a 'need shortening' uno/video/ep03/build/dub_${l}_report2.log)"; done
st QUEUE4_DONE
