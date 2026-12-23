"""One-command pipeline: narration files -> render all clips -> concatenate -> validate -> thumbnail.

    python main.py            # full build
    python main.py --preview  # fast 480p drafts only
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(*args):
    print(">>", " ".join(args), flush=True)
    return subprocess.call([sys.executable, *args], cwd=ROOT)


if __name__ == "__main__":
    run("scripts/build_narration.py")
    if "--preview" in sys.argv:
        sys.exit(run("scripts/render_all.py", "--preview"))
    if run("scripts/render_all.py") != 0:
        sys.exit("Rendering failed: see media/logs/")
    run("scripts/create_thumbnail.py")
    sys.exit(run("scripts/validate_render.py"))
