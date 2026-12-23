"""data.py - every number on the chalkboard, read from the real notebook results (nb.json)"""
import json, os, re
N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nb.json')))
PLAIN, FAIR, FINAL = N['cm_plain'], N['cm_fair'], N['cm_final']        # each = [quiet and right, false alarm, missed, caught]
ACC_LAZY = round(100 * (FINAL[0] + FINAL[1]) / sum(FINAL)); ACC_FINAL = round(100 * (FINAL[0] + FINAL[3]) / sum(FINAL))
STAY, LEFT = PLAIN[0] + PLAIN[1], PLAIN[2] + PLAIN[3]
RACE = {l.rsplit(' ', 1)[0]: float(l.rsplit(' ', 1)[1]) for l in N['race']['text']}
WHATIF = [float(l.split()[1]) for l in N['whatif']['text']]
TRAP = re.search(r'(\d+) of (\d+)', N['trap2']['text'][1]).groups()
