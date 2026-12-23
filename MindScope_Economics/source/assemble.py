"""Concatenate the 1080p30 scene renders into one silent master and write the global cue sheet."""
import json, os, subprocess
from narration import SCENE_ORDER

root = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(root, "deliver")
os.makedirs(out_dir, exist_ok=True)
FPS = 30

lst, cues, offset_frames = [], [], 0
scenes = []
for k in SCENE_ORDER:
    vid = os.path.join(root, "media", "videos", k, "1080p30", f"{k.upper()}.mp4")
    jp = os.path.join(root, "hq", f"{k}.json")
    meta = json.load(open(jp if os.path.exists(jp) else os.path.join(root, "cues", f"{k}.json")))
    n = int(subprocess.check_output(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                                     "stream=nb_read_packets", "-of", "csv=p=0", vid]).strip())
    assert abs(n - round(meta["duration"] * FPS)) <= 1, (k, n, meta["duration"])
    off = offset_frames / FPS
    for c in meta["cues"]:
        cues.append({"id": c["id"], "scene": k, "text": c["text"], "pause": c["pause"],
                     "start": round(off + c["start"], 4), "anim_end": round(off + c["anim_end"], 4), "end": round(off + c["end"], 4)})
    scenes.append({"scene": k, "start": round(off, 4), "duration": round(n / FPS, 4)})
    offset_frames += n
    lst.append(f"file '{vid}'")

open(os.path.join(root, "concat.txt"), "w").write("\n".join(lst) + "\n")
master = os.path.join(out_dir, "MindScope_Economics_silent_1080p30.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(root, "concat.txt"),
                "-c", "copy", "-movflags", "+faststart", master], check=True)
json.dump({"title": "Economics: The Hidden Rules That Control Your World", "fps": FPS, "voice": "en-US-GuyNeural", "rate": "+5%",
           "volume": "+0%", "duration": round(offset_frames / FPS, 4), "scenes": scenes, "cues": cues},
          open(os.path.join(out_dir, "cues.json"), "w"), indent=1)
print(master, f"{offset_frames / FPS / 60:.2f} min", len(cues), "cues")
