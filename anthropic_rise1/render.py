"""render.py - render the scenes one by one and join them.

    python render.py long                 final quality, 1920x1080, 30 fps
    python render.py short                final quality, 1080x1920, 30 fps
    python render.py long --draft         fast preview (half size, 15 fps)
    python render.py long --scene G05Machine   re-render one scene, then re-join
    python render.py both
    python render.py long --no-sound     skip the background-sound step

Output: out/<name>.mp4. Every scene is its own file, so fixing one scene never
means re-rendering the rest.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = "anthropic"
LONG_SCENES = ["A01Open", "A02Compass", "A03Learning", "A04Walkout", "A05Constitution",
               "A06Money", "A07Opening", "A08Code", "A09Lines", "A10Numbers",
               "A11Listing", "A12Close"]
SHORT_SCENES = ["AShort"]


def run(cmd, env):
    print(" ".join(cmd))
    subprocess.run(cmd, check=True, env=env, cwd=str(ROOT))


def render_scene(file, scene, fmt, quality, media):
    env = dict(os.environ, CA_FORMAT=fmt, CA_QUALITY=quality)
    env.pop("CA_NOCLEAR", None)
    flag = "-ql" if quality == "draft" else "-qh"
    run([sys.executable, "-m", "manim", "render", flag, "--disable_caching",
         "--media_dir", str(media), file, scene], env)
    folder = {("long", "draft"): "540p15", ("long", "final"): "1080p30",
              ("short", "draft"): "960p15", ("short", "final"): "1920p30"}[(fmt, quality)]
    p = media / "videos" / Path(file).stem / folder / (scene + ".mp4")
    if not p.exists():
        raise SystemExit("expected output not found: %s" % p)
    return p


def join(parts, target):
    target.parent.mkdir(exist_ok=True)
    lst = target.with_suffix(".txt")
    lst.write_text("".join("file '%s'\n" % p.as_posix() for p in parts), encoding="ascii")
    tmp = target.with_name(target.stem + "_tmp.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c", "copy", str(tmp)], os.environ)
    tmp.replace(target)      # only a finished file gets the real name
    lst.unlink()
    print("wrote", target)


def do(kind, quality, only):
    file = "scenes_long.py" if kind == "long" else "scenes_short.py"
    scenes = LONG_SCENES if kind == "long" else SHORT_SCENES
    media = ROOT / "media" / (kind + "_" + quality)
    parts = []
    for s in scenes:
        cached = media / "videos" / Path(file).stem
        if only and s != only:
            found = list(cached.rglob(s + ".mp4"))
            if not found:
                raise SystemExit("%s was never rendered; run without --scene first" % s)
            parts.append(found[0])
        else:
            parts.append(render_scene(file, s, kind, quality, media))
    suffix = "_draft" if quality == "draft" else ""
    join([p.resolve() for p in parts], ROOT / "out" / ((NAME + "_" + kind) + suffix + ".mp4"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["long", "short", "both"])
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--scene", default=None)
    ap.add_argument("--no-sound", action="store_true", help="skip the background sound mix")
    a = ap.parse_args()
    q = "draft" if a.draft else "final"
    for kind in (["long", "short"] if a.what == "both" else [a.what]):
        do(kind, q, a.scene)
        if not a.no_sound:
            if not (ROOT / "audio" / "sfx").exists():
                run([sys.executable, "sfx.py"], os.environ)
            run([sys.executable, "mix.py", kind] + (["--draft"] if a.draft else []), os.environ)


if __name__ == "__main__":
    main()
