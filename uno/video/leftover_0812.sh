#!/bin/bash
R=/c/Users/emin/esp32-from-zero; cd $R; PY=.venv/Scripts/python.exe
st() { echo "$(date +%H:%M) $*"; }
for pair in ep02:pt ep02:es ep03:tr ep03:es; do ep=${pair%:*}; l=${pair#*:}
  $PY tools/dub.py uno/video/$ep $l --report > uno/video/$ep/build/dub_${l}_report4.log 2>&1; st "$ep dub4 $l $? $(grep -a 'need shortening' uno/video/$ep/build/dub_${l}_report4.log) $(grep -a '<-- shorten' uno/video/$ep/build/dub_${l}_report4.log | cut -c1-30 | paste -sd' ' -)"
done
st LEFTOVER_DONE
