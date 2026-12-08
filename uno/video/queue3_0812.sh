#!/bin/bash
# Ep2 HI/PT/ES second fit pass: narrate after the chain's TTS part is over (only one TTS model on the GPU at a time)
R=/c/Users/emin/esp32-from-zero; cd $R; PY=.venv/Scripts/python.exe
until grep -q "ep03 dub es" uno/video/chain_0812.log; do sleep 30; done
st() { echo "$(date +%H:%M) $*"; }
for l in hi pt es; do $PY tools/dub.py uno/video/ep02 $l --report > uno/video/ep02/build/dub_${l}_report2.log 2>&1; st "ep02 dub2 $l $? $(grep -a 'need shortening' uno/video/ep02/build/dub_${l}_report2.log)"; done
st QUEUE3_DONE
