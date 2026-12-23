import json
import sys
from yt_dlp import YoutubeDL
from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id):
    try:
        try:
            api = YouTubeTranscriptApi()
            data = api.fetch(video_id)
            return [{"start": s.start, "text": s.text} for s in data]
        except AttributeError:
            data = YouTubeTranscriptApi.get_transcript(video_id)
            return [{"start": s["start"], "text": s["text"]} for s in data]
    except Exception as e:
        return f"unavailable: {e}"

def collect(query, count=15):
    opts = {"quiet": True, "skip_download": True, "extract_flat": False}
    results = []
    with YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"ytsearch{count}:{query}", download=False)
        for v in info["entries"]:
            if not v:
                continue
            results.append({
                "title": v.get("title"),
                "channel": v.get("channel"),
                "views": v.get("view_count"),
                "likes": v.get("like_count"),
                "duration_sec": v.get("duration"),
                "upload_date": v.get("upload_date"),
                "subscribers": v.get("channel_follower_count"),
                "description": (v.get("description") or "")[:600],
                "url": v.get("webpage_url"),
                "transcript": get_transcript(v["id"]),
            })
    return results



def flatten(info):
    # Turns a video, playlist or channel result into a flat list of videos
    if info is None:
        return []
    if "entries" in info:
        out = []
        for e in info["entries"]:
            out.extend(flatten(e))
        return out
    return [info]

def collect_urls(urls, limit=15):
    opts = {"quiet": True, "skip_download": True, "playlistend": limit}
    results = []
    with YoutubeDL(opts) as ydl:
        for url in urls:
            try:
                info = ydl.extract_info(url, download=False)
            except Exception as e:
                print("Failed:", url, e)
                continue
            for v in flatten(info):
                results.append({
                    "title": v.get("title"),
                    "channel": v.get("channel"),
                    "views": v.get("view_count"),
                    "likes": v.get("like_count"),
                    "duration_sec": v.get("duration"),
                    "upload_date": v.get("upload_date"),
                    "subscribers": v.get("channel_follower_count"),
                    "description": (v.get("description") or "")[:600],
                    "url": v.get("webpage_url"),
                    "transcript": get_transcript(v["id"]),
                })
    return results

if __name__ == "__main__":
    args = sys.argv[1:] or ["animated documentary AI"]
    if args[0].startswith("http"):
        data = collect_urls(args)
        name = "videos.json"
    else:
        query = " ".join(args)
        data = collect(query)
        name = query.replace(" ", "_") + ".json"
    with open(name, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=True)
    print("Saved", len(data), "videos to", name)