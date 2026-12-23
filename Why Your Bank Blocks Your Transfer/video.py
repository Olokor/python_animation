"""
WHY YOUR BANK BLOCKS YOUR TRANSFER - The Code Artist. 16:9, about 17 minutes, teacher = DEV_O's own voice.
    python video.py all       voices -> render (keeps finished parts) -> sound -> mp4 + srt + chapters + thumbnail
    python video.py stills | thumb | voice | render | mix | chapters
Voices: voice/T03-05.flac = your recording of line T03-05 (cut from your takes). Robot lines (R...) are made by Edge TTS.
voice/words.json = when you said each word, so the board writes things at the moment you say them.
script.py = the words (as you said them)   pages.py = the chalkboard   story.py = the apartment and bank-computer scenes   data.py = all numbers
"""
from kit import *
import story
TITLE = 'Why Your Bank Blocks Your Transfer'
OUT = os.path.join(HERE, 'out', 'lesson'); os.makedirs(OUT, exist_ok=True)
L = script.lines(); SH = Show(OUT, L, VOICES, TITLE + '.mp4', part_label='MACHINE LEARNING FROM ZERO'); at, T = SH.at, SH.T; LS = Lesson(SH); PG.bind(SH); story.bind(SH); sfx = SH.sfx
order = [l[0] for l in L]; BK = PG.Book([i for i in order if SH.SPK[i] != 'CARD']); wire(SH, LS, BK)
WIDE = 'T06-04 T06-05 T06-06 R06-FIT T06-07 R00-01 R02-03 R02-04 R03-04 R03-05 R03-06 R04-02 R04-03 R04-04 R04-05 R04-06 R05-01 R06-03 R06-04 R06-05 R06-07 R07-01 R07-02'.split()   # robot lines where the board must stay in the picture
_cam = LS.camera
LS.camera = lambda a, b, extra=None: [((k[0], 900, 480, .98) if any(abs(k[0] - T[i][0] + .08) < .01 for i in WIDE) else k) for k in _cam(a, b, extra)]
def lesson(c, t, tg): classroom2(c, tg, BK.draw, LS.people(tg, mood(T, tg), {}), theme='day'); SH.fin(c, tg, .4)
PLAN = []
def add(i, fn, name, amb='room', keys=None): PLAN.append((i, fn, name, amb, keys or LS.camera))
STORY = {'T01-01': (story.flat, 'R01-01'), 'T01-04': (story.bankpc, 'T01-05')}      # full-screen story scenes: (draw, line where the classroom comes back)
slow = lambda a, b: [(a, 960, 540, 1.0), (b, 960, 540, 1.07)]
add('R00-01', lesson, 'cold')
for k, i in enumerate(order):
    if SH.SPK[i] == 'CARD': PLAN.append((i, SH.card(i), 'card', None, None)); add(order[k + 1], lesson, 'L' + order[k + 1]) if order[k + 1] not in STORY else None
    if i in STORY:
        fn, back = STORY[i]; add(i, fn, 'story' + i, 'room', slow); add(back, lesson, 'L' + back)
SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(at('T01-02', 'declined'), 10), (at('R04-04', 'blocked'), 8), (at('R06-06', 'terrible'), 8)]
for k in range(3): sfx(T['T06-04'][0] + .2 + k * .6, 'typing', .7)
sfx(T['T06-07'][0] + .1, 'ding', .6); sfx(at('T00-03', 'useless'), 'pop2', .7); sfx(at('T05-07', 'false alarm'), 'bell', .4)
def stills_times(): return [T[i][1] - .05 if sp != 'CARD' else T[i][0] + 1.2 for i, sp, *_ in L]
def thumb(path, version='A'):
    """thumbnail A: a declined phone and a shocked robot"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; vgrad(c, 0, 0, W, H, rgb('#c8312c'), rgb('#ff8a3c'))
    for i in range(22): a = i / 22 * 2 * math.pi; poly(c, [(1350, 560), (1350 + math.cos(a) * 2400, 560 + math.sin(a) * 2400), (1350 + math.cos(a + .14) * 2400, 560 + math.sin(a + .14) * 2400)]); fill(c, (1, 1, 1), .14)
    x, y = 560, 600; PR.R(c, x - 230, y - 420, 460, 840, 60, '#1d2029', 14); PR.R(c, x - 195, y - 350, 390, 690, 22, '#eef4ff', 6)
    text(c, 'N350,000', x, y - 180, 84, (.1, .45, .25), bold=True); PR.R(c, x - 175, y - 90, 350, 150, 18, '#d9473a', 6); text(c, 'DECLINED', x, y + 10, 70, (1, 1, 1), bold=True)
    robot(c, 1420, 1260, 2.3, mood='shocked', armL=2.5, armR=2.5); PR.bigtext(c, 'BLOCKED?!', 1350, 220, 200, '#fff275', 1, 18)
    s.write_to_png(path + '.tmp.png'); from PIL import Image; Image.open(path + '.tmp.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(path); os.remove(path + '.tmp.png'); print('thumbnail:', path)
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('thumb', 'all', 'render'): thumb(os.path.join(OUT, TITLE + ' - thumbnail.png'))
    if cmd != 'thumb': sys.argv = [sys.argv[0], cmd] + sys.argv[2:]; SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=311, bpm=88))
