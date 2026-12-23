"""render.py - render the scenes one by one (9:16) and join them.

    python render.py --draft              fast preview (540x960, 15 fps)
    python render.py                      final 1080x1920, 30 fps
    python render.py --scene OV3PythonMethod    redo one scene, then re-join

Output: out/operator_overloading_short.mp4 (or _draft). Run narrate.py first.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCENES = ["OP1Hook", "OP2Builtin", "OP3PyAdd", "OP4PyEq",
          "OP5JavaNo", "OP6JavaWorkaround", "OP7Recap"]


def run(cmd, env):
    print(" ".join(cmd))
    subprocess.run(cmd, check=True, env=env, cwd=str(ROOT))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--scene", default=None)
    a = ap.parse_args()
    q = "draft" if a.draft else "final"
    media = ROOT / "media" / q
    folder = "960p15" if a.draft else "1920p30"
    env = dict(os.environ, CA_FORMAT="short", CA_QUALITY=q)
    env.pop("CA_NOCLEAR", None)
    parts = []
    for s in SCENES:
        p = media / "videos" / "scenes" / folder / (s + ".mp4")
        if a.scene is None or a.scene == s:
            run([sys.executable, "-m", "manim", "render", "-ql" if a.draft else "-qh",
                 "--disable_caching", "--media_dir", str(media), "scenes.py", s], env)
        if not p.exists():
            raise SystemExit("%s was never rendered; run without --scene first" % s)
        parts.append(p.resolve())
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    target = out / ("operator_overloading_short" + ("_draft" if a.draft else "") + ".mp4")
    lst = out / "list.txt"
    lst.write_text("".join("file '%s'\n" % p.as_posix() for p in parts), encoding="ascii")
    tmp = target.with_name(target.stem + "_tmp.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c", "copy", str(tmp)], os.environ)
    tmp.replace(target)
    lst.unlink()
    print("wrote", target)


if __name__ == "__main__":
    main()
