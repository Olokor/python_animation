"""Export the complete narration script and estimate the video length.

    python export_script.py            # writes narration_script.txt

The estimate uses ~2.9 spoken words/second (Edge TTS Guy at +5% rate) plus a
small allowance for scene transitions. The real duration is only known after
rendering, because it follows the generated audio.
"""
import ast
from pathlib import Path

FILES = ["scenes_a.py", "scenes_b.py", "scenes_c.py"]
WORDS_PER_SECOND = 2.9


def collect(path):
    tree = ast.parse(Path(path).read_text())
    out = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == "say" and node.args
                and isinstance(node.args[0], ast.Constant)
                and isinstance(node.args[0].value, str)):
            out.append((node.lineno, node.args[0].value))
    return sorted(out)


def main():
    lines, words = [], 0
    for f in FILES:
        lines.append("=" * 70)
        lines.append(f)
        lines.append("=" * 70)
        for _, text in collect(f):
            lines.append(text)
            lines.append("")
            words += len(text.split())
    seconds = words / WORDS_PER_SECOND
    summary = "Narration: %d words -> about %.1f minutes of speech (estimate)." % (words, seconds / 60)
    lines.append(summary)
    Path("narration_script.txt").write_text("\n".join(lines) + "\n")
    print(summary)


if __name__ == "__main__":
    main()
