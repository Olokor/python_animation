"""Count narration words per scene and estimate runtime (no rendering needed).

Usage: python narration_stats.py
Estimate uses ~165 words per minute for en-US-GuyNeural at +5% rate, plus a
rough allowance for animation-only pauses. Always confirm with render_all.py,
which prints the true clip durations.
"""
import ast
from pathlib import Path

WPM = 165.0
src = Path(__file__).with_name("factory_method_video.py").read_text()
tree = ast.parse(src)

total = 0
for cls in [n for n in tree.body if isinstance(n, ast.ClassDef)]:
    words = 0
    for node in ast.walk(cls):
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "voiceover":
            for kw in node.keywords:
                if kw.arg == "text" and isinstance(kw.value, ast.Constant):
                    words += len(kw.value.value.split())
    if words:
        total += words
        print("%-26s %4d words  ~%4.0f s" % (cls.name, words, words / WPM * 60))
print("-" * 46)
print("%-26s %4d words  ~%4.1f min" % ("TOTAL", total, total / WPM))
