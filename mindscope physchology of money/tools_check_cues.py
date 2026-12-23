"""Static check: every cue word used inside a `with self.say(id)` block exists in that segment's text."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from narration import SEGMENT_TEXT
from engine import word_time
bad = 0
for f in sorted(pathlib.Path(__file__).parent.glob("chapters/ch*.py")):
    cur = None
    for n, line in enumerate(f.read_text().splitlines(), 1):
        m = re.search(r'self\.say\("([^"]+)"\)', line)
        if m:
            cur = m.group(1)
            if cur not in SEGMENT_TEXT: print(f"{f.name}:{n} unknown segment {cur}"); bad += 1
        for m in re.finditer(r'(?:self\.cue|self\.play_to)\("([^"]+)"(.*)', line):
            word = m.group(1); rest = m.group(2)
            nth = int(re.search(r'nth=(\d+)', rest).group(1)) if 'nth=' in rest else 1
            try: word_time(cur, word, nth)
            except Exception as e: print(f"{f.name}:{n} {e}"); bad += 1
print("cue problems:", bad)
