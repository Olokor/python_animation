"""Pre-flight check: run this BEFORE the long render.

    python check_env.py

Verifies Manim, manim-voiceover, edge-tts, ffmpeg, LaTeX, the metric math, and
that Edge TTS can actually synthesize with the required voice (needs internet).
"""
import asyncio
import shutil
import sys
import tempfile
from pathlib import Path

ok = True


def report(name, passed, detail=""):
    global ok
    ok = ok and passed
    print(("[ OK ] " if passed else "[FAIL] ") + name + (" - " + detail if detail else ""))


def main():
    report("python >= 3.9", sys.version_info >= (3, 9), sys.version.split()[0])
    for mod in ("manim", "manim_voiceover", "edge_tts", "numpy"):
        try:
            m = __import__(mod)
            report("import " + mod, True, getattr(m, "__version__", ""))
        except Exception as exc:  # noqa: BLE001
            report("import " + mod, False, str(exc))
    for exe in ("ffmpeg", "latex"):
        report(exe + " on PATH", shutil.which(exe) is not None)

    try:
        import metrics
        report("metric self-check", metrics.self_check())
        import snippets
        ns = {}
        for chunk in (snippets.CHUNK_BASIC, snippets.CHUNK_HUBER_LOGCOSH,
                      snippets.CHUNK_QUANTILE_EPS, snippets.CHUNK_MAPE_MSLE):
            snippets.run_snippet(chunk, ns)
        report("on-screen code snippets execute", True)
    except Exception as exc:  # noqa: BLE001
        report("metrics / snippets", False, str(exc))

    try:
        import edge_tts
        from voice_service import VOICE

        out = Path(tempfile.mkdtemp()) / "t.mp3"
        asyncio.run(edge_tts.Communicate("Voice check.", VOICE).save(str(out)))
        report("Edge TTS voice " + VOICE, out.exists() and out.stat().st_size > 0)
    except Exception as exc:  # noqa: BLE001
        report("Edge TTS voice (needs internet)", False, str(exc))

    print("\nAll checks passed - safe to render." if ok else "\nFix the FAIL items above first.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
