"""Set title/description/tags/schedule/thumbnail of an Uno promo Short uploaded in Studio (from video/shorts/<ep>/youtube.md).
Usage: python tools/uno_short_meta.py video/shorts/uno02 tr VIDEO_ID 2026-12-16T14:00:00Z   (or "none": stays private, unscheduled)
Related video is set in Studio (no API field)."""
import sys, re
from pathlib import Path
from googleapiclient.http import MediaFileUpload
sys.path.insert(0, str(Path(__file__).parent))
import publish

ROOT = Path(__file__).resolve().parent.parent
CHANNEL = "UCOGFzocCfvfYWiA5-MfHHwQ"

def parse(md, lang):
    part = md.split("## English" if lang == "en" else "## Turkish")[1].split("\n## ")[0]
    title = re.search(r"Title: (.+)", part).group(1).strip()
    tagline = "Tags:" if lang == "en" else "Etiketler:"
    body, tags = part.split(tagline)
    desc = body.split("\n", 2)[2].strip()  # drop the Title line
    paras = [p.replace("\n", " ") if not re.search(r"https?://|^#", p, re.M) else p for p in desc.split("\n\n")]
    return title, "\n\n".join(paras), [t.strip() for t in " ".join(tags.split()).split(",") if t.strip()]

def main(sdir, lang, vid, when):
    sdir = (ROOT / sdir).resolve()
    title, desc, tags = parse((sdir / "youtube.md").read_text(encoding="utf-8"), lang)
    assert len(title) <= 100 and len(desc) <= 5000 and len(", ".join(tags)) <= 500
    yt = publish.youtube()
    v = yt.videos().list(part="snippet,status", id=vid).execute()["items"][0]
    assert v["snippet"]["channelId"] == CHANNEL
    code = "en-US" if lang == "en" else "tr"
    sn = {"title": title, "description": desc, "tags": tags, "categoryId": "27", "defaultLanguage": lang, "defaultAudioLanguage": code}
    st = {"privacyStatus": "private", "publishAt": None if when == "none" else when,  # "none" = metadata only, no schedule yet "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False,
          "embeddable": True, "publicStatsViewable": True, "license": "youtube"}
    yt.videos().update(part="snippet,status", body={"id": vid, "snippet": sn, "status": st}).execute()
    thumb = ROOT / "YAYIN" / sdir.name / "shorts" / f"thumb_{lang}.jpg"
    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
    v = yt.videos().list(part="snippet,status", id=vid).execute()["items"][0]
    print("OK", vid, v["snippet"]["title"], v["status"]["privacyStatus"], v["status"].get("publishAt"))

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # emoji titles crash the cp1254 console
    main(*sys.argv[1:5])
