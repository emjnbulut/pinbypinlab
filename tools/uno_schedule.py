"""Set metadata/schedule/thumbnail/playlist for an Uno episode uploaded in Studio, then 12 subs + titles via publish.py.
Usage: python tools/uno_schedule.py uno/video/ep02 VIDEO_ID 2026-12-15T14:00:00Z
"""
import os, sys, json, re
from pathlib import Path
from googleapiclient.http import MediaFileUpload
sys.path.insert(0, str(Path(__file__).parent))
import publish

ROOT = Path(__file__).resolve().parent.parent
PLAYLIST = "PLMbQZyGaNr3M"
CHANNEL = "UCOGFzocCfvfYWiA5-MfHHwQ"

def main(epdir, vid, when):
    ep = (ROOT / epdir).resolve()
    yt = publish.youtube()
    md = (ep / "youtube.md").read_text(encoding="utf-8")
    tags = [t.strip() for t in re.search(r"## Tags\s+(.+)", md).group(1).split(",")]
    assert len(", ".join(tags)) <= 500, "tags too long"
    loc = json.loads((ep / "localize.json").read_text(encoding="utf-8"))
    assert "EP2_URL" not in json.dumps(loc)
    v = yt.videos().list(part="snippet,status", id=vid).execute()["items"][0]
    assert v["snippet"]["channelId"] == CHANNEL
    sn = {"title": loc["en"]["title"], "description": loc["en"]["description"], "tags": tags, "categoryId": "27",
          "defaultLanguage": "en", "defaultAudioLanguage": "en-US"}
    st = {"privacyStatus": "private", "publishAt": when, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False,
          "embeddable": True, "publicStatsViewable": True, "license": "youtube"}
    yt.videos().update(part="snippet,status", body={"id": vid, "snippet": sn, "status": st}).execute()
    print("snippet+status ok", when)
    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(ep / "build" / "thumbs" / f"thumb_{os.environ.get('THUMB', 'A')}.jpg"), mimetype="image/jpeg")).execute()
    print("thumbnail", os.environ.get("THUMB", "A"), "ok")
    have = [i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=PLAYLIST, maxResults=50).execute()["items"]]
    if vid not in have:
        yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": PLAYLIST, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
    print("playlist ok")
    publish.captions(yt, ep, vid, False)
    publish.localize(yt, ep, vid, False)
    v = yt.videos().list(part="snippet,status,localizations", id=vid).execute()["items"][0]
    print("CHECK", v["snippet"]["title"], v["status"].get("privacyStatus"), v["status"].get("publishAt"), "langs", len(v.get("localizations", {})),
          "caps", len(yt.captions().list(part="snippet", videoId=vid).execute()["items"]))

if __name__ == "__main__":
    main(*sys.argv[1:4])
