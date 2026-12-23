"""pronounce.py - fixes for words the Edge TTS text normalizer reads badly. ASCII only.

Used by narrate.py. Respellings change ONLY the text sent to the voice; captions and
on-screen text keep the real spelling.

Why plain respellings: Edge TTS (the free service) ignores SSML <phoneme> tags, so the
only lever is to spell the word the way it should sound, using ordinary words.
Avoid hyphens inside a respelling (they can become pauses); use spaces or one word.

Two ways to change a word, no code needed:
  1. Edit pronounce_extra.json  ->  {"Anthropic": "An throp ik", "numpy": "numb pie"}
     (exact word match, case-sensitive, applied BEFORE the built-in rules)
  2. Run  python narrate.py --test  to hear 3-4 variants of each tricky word, then copy the
     variant that sounds right into pronounce_extra.json.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

# (regex, spoken form). Order matters: longer / more specific first.
RULES = [
    (r"\bNumPy\b", "Numb Pie"),
    (r"\bnumpy\b", "numb pie"),
    (r"\bSciPy\b", "Sigh Pie"),
    (r"\bscipy\b", "sigh pie"),
    (r"\bPyTorch\b", "Pie Torch"),
    (r"\bPySpark\b", "Pie Spark"),
    (r"\bPyPI\b", "Pie P I"),
    (r"\bpandas\b", "pandas"),
    (r"\bmatplotlib\b", "mat plot lib"),
    (r"\bscikit-learn\b", "sigh kit learn"),
    (r"\bManim\b", "Man im"),
    (r"\bGPUs\b", "G P Us"),
    (r"\bGPU\b", "G P U"),
    (r"\bCPUs\b", "C P Us"),
    (r"\bCPU\b", "C P U"),
    (r"\bAPI\b", "A P I"),
    (r"\bSQL\b", "sequel"),
    (r"\bAnthropic\b", "An throp ik"),
    (r"\bAmodei\b", "Ah moe day"),
    (r"\bDario\b", "Dah ree oh"),
    (r"\bDaniela\b", "Dah nyeh lah"),
    (r"\bCherny\b", "Cher nee"),
    (r"\bRLHF\b", "R L H F"),
    (r"\bGPT-3\b", "G P T three"),
    (r"\bGPT-2\b", "G P T two"),
    (r"\bFTX\b", "F T X"),
    (r"\bIPO\b", "I P O"),
    (r"\bNasdaq\b", "Naz dack"),
    (r"\bNvidia\b", "En vid ee uh"),
    (r"\bCoreWeave\b", "Core Weave"),
    (r"\bERCOT\b", "Er cot"),
    (r"\bMindScope\b", "Mind Scope"),
]

# Variants to listen to with:  python narrate.py --test
TEST_WORDS = {
    "Anthropic": ["Anthropic", "Anthropik", "An throp ik", "Ann throp ick"],
    "numpy": ["numpy", "numb pie", "num pie", "num py"],
    "Nvidia": ["Nvidia", "En vid ee uh", "En vidia"],
    "CoreWeave": ["CoreWeave", "Core Weave"],
    "ERCOT": ["ERCOT", "Er cot", "Ur cot"],
}


def _extra():
    p = HERE / "pronounce_extra.json"
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise SystemExit("pronounce_extra.json is not valid JSON: %s" % exc)
    return {str(k): str(v) for k, v in data.items()}


def spoken(text):
    """The text the voice actually reads."""
    out = text
    for word, rep in _extra().items():
        out = re.sub(r"\b%s\b" % re.escape(word), rep, out)
    for pat, rep in RULES:
        out = re.sub(pat, rep, out)
    return re.sub(r"\s+", " ", out).strip()
