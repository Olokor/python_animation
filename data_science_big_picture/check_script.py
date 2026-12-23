"""Static check (no rendering, no internet): counts narration words per scene and estimates
runtime. Run:  python check_script.py
The real duration is printed by build.py after rendering."""
import ast
from pathlib import Path

SRC = Path(__file__).with_name("data_science_big_picture.py")
WORDS_PER_SECOND = 2.7  # approx. for en-US-GuyNeural at +5%

tree = ast.parse(SRC.read_text(encoding="utf-8"))
consts = {}
total = 0
for cls in [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name.startswith("Scene")]:
    words = segs = 0
    texts = []
    for n in ast.walk(cls):
        if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
            for k in n.keywords:
                if k.arg == "text" and isinstance(k.value, ast.Constant):
                    texts.append(k.value.value)
        # narration kept in plain string lists (models, closing lines)
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.List) and \
                any(isinstance(t, ast.Name) and t.id in ("lines", "sentences", "voices") for t in n.targets):
            texts += [e.value for e in n.value.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
    words = sum(len(t.split()) for t in texts)
    print(f"{cls.name:20s} {len(texts):3d} segments {words:5d} words  ~{words / WORDS_PER_SECOND:5.0f} s")
    total += words
print(f"{'TOTAL':20s} {'':3s}          {total:5d} words  ~{total / WORDS_PER_SECOND / 60:4.1f} min of speech")
