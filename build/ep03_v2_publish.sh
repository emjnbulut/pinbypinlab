#!/usr/bin/env bash
# Uno Ep3 v2 publish (18 Dec): bash build/ep03_v2_publish.sh <NEW_ID> <publishAt UTC, e.g. 2026-12-18T14:00:00Z>
set -euo pipefail
cd /c/Users/emin/esp32-from-zero
NEW="$1"; WHEN="$2"; OLD=a0rDGjQTWZo
PY=.venv/Scripts/python.exe
export PYTHONIOENCODING=utf-8
# 1) episode: EN title/desc/tags/schedule, thumbnail C (green), playlist, 12 subs + 12 titles
THUMB=C $PY tools/uno_schedule.py uno/video/ep03 "$NEW" "$WHEN"
# 2) old Ep3 out of the course playlist (it stays private, not deleted)
$PY - "$OLD" <<'PYEOF'
import sys; sys.path.insert(0, "tools"); import publish
yt = publish.youtube(); old = sys.argv[1]
items = yt.playlistItems().list(part="snippet", playlistId="PLMbQZyGaNr3M", maxResults=50).execute()["items"]
for it in items:
    if it["snippet"]["resourceId"]["videoId"] == old:
        yt.playlistItems().delete(id=it["id"]).execute(); print("removed old Ep3 from playlist")
PYEOF
# 3) Shorts: new Ep3 link, metadata + schedule (TR 19 Dec 17:00, EN 20 Dec 22:00)
sed -i "s/$OLD/$NEW/g" video/shorts/uno03/youtube.md
$PY tools/uno_short_meta.py video/shorts/uno03 tr CO3Gk2ceQxI 2026-12-19T14:00:00Z
$PY tools/uno_short_meta.py video/shorts/uno03 en QtsK6SH46oY 2026-12-20T19:00:00Z
echo PUBLISH_STEPS_DONE
