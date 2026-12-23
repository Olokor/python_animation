"""check_originality.py - how much of our narration overlaps a source transcript?

    python check_originality.py path/to/videos.json

Reports every run of N or more consecutive words shared with the transcript
(default N = 5). Names, numbers and technical terms may legitimately repeat,
so read the hits; anything that is plain prose should be rewritten.
"""
import json
import re
import sys

from narration import NARRATION

N = 5


def words(t):
    return re.findall(r"[a-z0-9']+", t.lower())


def main():
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    src = []
    for v in data:
        src += words(" ".join(x["text"] for x in v["transcript"]))
    grams = {}
    for i in range(len(src) - N + 1):
        grams.setdefault(tuple(src[i:i + N]), i)
    hits = 0
    total = 0
    for s, lines in NARRATION.items():
        for k, text in lines.items():
            w = words(text)
            total += len(w)
            for i in range(len(w) - N + 1):
                if tuple(w[i:i + N]) in grams:
                    hits += 1
                    print("%s/%s: %s" % (s, k, " ".join(w[i:i + N])))
    print("%d shared runs of %d+ words across %d narration words" % (hits, N, total))


if __name__ == "__main__":
    main()
