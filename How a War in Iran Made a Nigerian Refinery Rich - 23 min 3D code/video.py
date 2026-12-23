"""
How a War in Iran Made a Nigerian Refinery Rich - MindScope (about 17 minutes, narrated by DEV_O)
    python video.py all        voices -> film -> subtitles -> thumbnail   (safe to stop and run again: finished parts are kept)
    python video.py preview    only the first 90 seconds                 (preview 60 120 = from 60 s to 120 s)
    python video.py voice | film | thumb | srt | still 75.5 | check | times
    options:  --workers 6   --offline (Kokoro voices through say.py instead of Edge TTS)
ASCII only. Needs ffmpeg on PATH and: pip install -r requirements.txt
"""
import sys, os, math, re, json, hashlib, pickle, subprocess, time, glob, shutil, asyncio
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
TITLE = 'How a War in Iran Made a Nigerian Refinery Rich' + (' - 3D test' if os.environ.get('PART') == 'test' else '')
SHORT_TITLE = 'Who Paid for Dangote Refinery War Profit'
OUT = 'output'; WORK = 'work'; MIN_LEN = 0

def load_fonts():
    """make the bundled fonts visible to cairo without installing them system-wide"""
    fonts = glob.glob(os.path.join(HERE, 'fonts', '*.ttf'))
    if os.name == 'nt':
        import ctypes
        for f in fonts: ctypes.windll.gdi32.AddFontResourceExW(f, 0x10, 0)
    else:
        d = os.path.expanduser('~/Library/Fonts' if sys.platform == 'darwin' else '~/.local/share/fonts'); os.makedirs(d, exist_ok=True); new = False
        for f in fonts:
            t = os.path.join(d, os.path.basename(f))
            if not os.path.exists(t): shutil.copy(f, t); new = True
        if new and shutil.which('fc-cache'): subprocess.run(['fc-cache', '-f', d])
load_fonts()
import scenes_u, scenes_d1, scenes_d2, scenes_d3, scenes_w
from kit import *
import script
_ow = Timeline.words
def _words(self, id, txt):
    """recorded lines use the real time of every word DEV_O said"""
    l = self.L[id]; rw = l.get('rw')
    if rw and len(rw) == len(txt.split()): return [(w, l['t0'] + t) for w, (_, t) in zip(txt.split(), rw)]
    return _ow(self, id, txt)
Timeline.words = _words

# ------------------------------------------------------------------------------------------------ voices
# N = DEV_O's own recordings in voice/ (one clip per line). The letters below are the AI skit voices.
VOICES = dict(A=('en-NG-AbeoNeural', '+0%', '+0Hz'), D=('en-NG-AbeoNeural', '-4%', '-8Hz'), G=('en-NG-AbeoNeural', '+0%', '+4Hz'), H=('en-KE-ChilembaNeural', '-6%', '-6Hz'),
              M=('en-NG-AbeoNeural', '+4%', '+0Hz'), F=('en-NG-EzinneNeural', '+0%', '+0Hz'), K=('en-GB-RyanNeural', '+0%', '+0Hz'), S=('en-GB-SoniaNeural', '+0%', '+0Hz'),
              P=('en-GB-LibbyNeural', '+0%', '+0Hz'), Q=('en-US-GuyNeural', '-4%', '-4Hz'), C=('en-NG-AbeoNeural', '+8%', '+6Hz'), R=('en-NG-EzinneNeural', '+4%', '+0Hz'),
              U=('en-NG-AbeoNeural', '-2%', '-4Hz'), V=('en-NG-EzinneNeural', '-2%', '+0Hz'),
              # the 3D version's cast: Tank, Lola, Emeka, Mama T, two workers, Sule the driver, the kid, a reporter
              T=('en-NG-AbeoNeural', '-10%', '-16Hz'), L=('en-NG-EzinneNeural', '+4%', '+2Hz'), E=('en-KE-ChilembaNeural', '+0%', '+0Hz'), B=('en-NG-EzinneNeural', '-6%', '-8Hz'),
              J=('en-KE-ChilembaNeural', '+6%', '+8Hz'), O=('en-ZA-LukeNeural', '-6%', '-6Hz'), W=('en-NG-AbeoNeural', '-4%', '-12Hz'), Y=('en-NG-EzinneNeural', '+10%', '+24Hz'),
              Z=('en-ZA-LeahNeural', '+0%', '+0Hz'))
OFFLINE = dict(A=('am_fenrir', 1.0, 1.0), D=('am_onyx', 1.0, .95), G=('am_michael', 1.0, 1.0), H=('bm_george', .95, .95), M=('am_puck', 1.05, 1.0), F=('af_bella', 1.0, 1.04),
               K=('bm_lewis', 1.0, 1.0), S=('bf_emma', 1.0, 1.0), P=('bf_isabella', 1.0, 1.04), Q=('am_eric', .96, .97), C=('am_puck', 1.1, 1.05), R=('af_sarah', 1.0, 1.0),
               U=('am_echo', 1.0, 1.0), V=('af_nicole', 1.0, 1.0),
               T=('am_onyx', .92, .85), L=('af_heart', 1.02, 1.0), E=('am_adam', 1.0, 1.0), B=('af_nova', .97, .95), J=('bm_daniel', 1.04, 1.04), O=('bm_fable', .96, .95),
               W=('am_liam', .97, .92), Y=('af_sky', 1.08, 1.15), Z=('bf_alice', 1.0, 1.0))
PRON = {'Oga': 'Oh-gah'}
VOICE_DIR = os.path.join(HERE, 'voice'); REC_WORDS = json.load(open(os.path.join(VOICE_DIR, 'words.json'))) if os.path.exists(os.path.join(VOICE_DIR, 'words.json')) else {}
SHOWN = {}
def opt(n): return n in sys.argv
def speak(t):
    for a, b in PRON.items(): t = t.replace(a, b)
    return t
def shown(t):
    for a, b in SHOWN.items(): t = t.replace(a, b)
    return t
def parse(shots, tag):
    """number every line, read the breath marks"""
    L = []
    for i, s in enumerate(shots):
        s['ids'] = []
        for j, l in enumerate(s['lines'] if s['lines'] != [''] else ['_ ']):
            who, txt = l[0], l[1:].strip(); g = 'line'; rid = None
            if txt.startswith('@'): rid, txt = txt[1:].split(' ', 1)
            if txt.endswith('~'): g = 'beat'; txt = txt[:-1]
            elif txt.endswith('^'): g = 1.7; txt = txt[:-1]
            s['ids'].append(f'{tag}{i}_{j}'); L.append(dict(id=f'{tag}{i}_{j}', who=who, txt=txt, gap=g, rid=rid))
    return L
def vkey(l, off): v = (OFFLINE if off else VOICES)[l['who']]; return hashlib.md5(repr((v, speak(l['txt']))).encode()).hexdigest()[:16]
def make_voices(L, off):
    d = os.path.join(WORK, 'voice'); os.makedirs(d, exist_ok=True); todo = [l for l in L if l['who'] != '_' and not l.get('rid') and not os.path.exists(f"{d}/{vkey(l, off)}.{'npy' if off else 'mp3'}")]
    if todo: print(f'voices: {len(todo)} lines to record', flush=True)
    if off:
        from say import say
        for n, l in enumerate(todo): np.save(f'{d}/{vkey(l, off)}.npy', say(speak(l['txt']), *OFFLINE[l['who']])); print(f'\r  {n + 1}/{len(todo)}', end='', flush=True)
    elif todo:
        try: import edge_tts
        except ImportError: sys.exit('Missing edge-tts. Run: pip install -r requirements.txt')
        async def one(l, sem, st):
            v, r, p = VOICES[l['who']]; f = f'{d}/{vkey(l, off)}.mp3'
            async with sem:
                for k in range(6):
                    try:
                        await edge_tts.Communicate(speak(l['txt']), v, rate=r, pitch=p).save(f + '.tmp')
                        if os.path.getsize(f + '.tmp') < 800: raise RuntimeError('empty audio')
                        os.replace(f + '.tmp', f); st[0] += 1; print(f"\r  {st[0]}/{len(todo)}", end='', flush=True); return
                    except Exception as e: err = e; await asyncio.sleep(2 + 3 * k)
                raise SystemExit(f"\nEdge TTS failed for: {l['txt'][:60]}\n{err}\nCheck the internet, run 'pip install -U edge-tts', then run the same command again. Finished lines are kept.")
        async def run(): sem = asyncio.Semaphore(5); st = [0]; await asyncio.gather(*[one(l, sem, st) for l in todo])
        asyncio.run(run())
    if todo: print()
    pk = os.path.join(WORK, 'voices.pkl'); C_ = pickle.load(open(pk, 'rb')) if os.path.exists(pk) else {}; ch = False
    for l in L:
        if l['who'] == '_': l['audio'] = np.zeros(int(1.75 * SR), np.float32); continue
        if l.get('rid'):
            p = os.path.join(VOICE_DIR, l['rid'] + '.flac')
            if not os.path.exists(p): sys.exit(f"missing recording {p}")
            l['audio'] = load_wav(p); l['rw'] = REC_WORDS.get(l['rid']); continue
        k = vkey(l, off)
        if k not in C_: C_[k] = np.load(f'{d}/{k}.npy') if off else trim(load_wav(f'{d}/{k}.mp3')); ch = True
        l['audio'] = C_[k]
    if ch: pickle.dump(C_, open(pk + '.tmp', 'wb')); os.replace(pk + '.tmp', pk)
def timeline(L, min_len=0):
    for a, b in zip(L, L[1:]):
        if a['gap'] == 'line' and a['who'] != b['who']: a['gap'] = .17
    tl = Timeline(L, lead=.35, tail=1.6)
    if tl.end < min_len:                                              # a faster voice? share the missing time out as longer breaths
        ex = (min_len - tl.end) / len(L)
        for l in L: g = l['gap']; l['gap'] = (Timeline.GAP[g] if isinstance(g, str) else g) + ex
        tl = Timeline(L, lead=.35, tail=1.6)
    return tl

# ------------------------------------------------------------------------------------------------ one shot = one Q
class Q:
    def __init__(s, shot, tl, n):
        s.kw = dict(shot['kw'], _w=shot['w'], n=n if shot['scene'] == 'chapter' else shot['kw'].get('n', 0)); s.tl = tl; s.lines = [tl.L[i] for i in shot['ids']]; s.ids = shot['ids']; s.st = {}; s.t = s.tg = 0; s.T = 1; s.prev = None; s.name = shot['scene']
        W_ = [w for i, l in zip(s.ids, s.lines) if l['txt'] for w in tl.words(i, l['txt'])]; s.W = W_; s.ev_t = []; p = 0; cl = lambda x: x.strip('.,?!:;').replace('-', '-')
        for w in shot['w']:
            hit = None
            for rng in (range(p, len(W_)), range(0, p)):
                for test in (lambda x: x == w, lambda x: x.lower() == w.lower(), lambda x: x.lower().startswith(w.lower())):
                    hit = next((k for k in rng if test(cl(W_[k][0]))), None)
                    if hit is not None: break
                if hit is not None: break
            if hit is None: raise SystemExit(f"script.py: word '{w}' is listed in w= but is not in the lines of scene '{shot['scene']}': {s.lines[0]['txt'][:50]}")
            s.ev_t.append(W_[hit][1]); p = hit + 1
    def e(s, i): return s.tg - s.ev_t[i] if i < len(s.ev_t) else -99
    def ts(s, i): return s.ev_t[i]
    def ev(s, w): return s.tg - s.ev_t[s.kw['_w'].index(w)]
    def li(s, i): return s.tg - s.lines[i]['t0'] if i < len(s.lines) else -99
    def L(s, i): return s.lines[i]['t0']
    def m(s, who): return s.tl.mouth(who, s.tg)
    def words(s, i): return [(shown(w), t) for w, t in s.tl.words(s.ids[i], shown(s.lines[i]['txt']))]

WIDE = (960, 540, 1.0)
def cameras(q, a, b, d, snapin):
    """closeup on whoever speaks in a skit; otherwise a wide frame that leans toward each event and never stops creeping"""
    if d['flat'] or q.name in ('card', 'chapter'): return [(a, b, WIDE, WIDE, smooth)]
    S_ = []; n = len(q.lines); i = 0
    while i < n:
        l = q.lines[i]; t0 = a if i == 0 else q.tl.cut(q.ids[i]); f = d['foc'].get(l['who'])
        if f: j = i + 1; t1 = b if j >= n else q.tl.cut(q.ids[j]); S_.append((t0, t1, f, (f[0], f[1] - 4, f[2] * 1.05), smooth)); i = j; continue
        j = i + 1
        while j < n and not d['foc'].get(q.lines[j]['who']): j += 1
        t1 = b if j >= n else q.tl.cut(q.ids[j]); cur = WIDE; t = t0
        if snapin and i == 0 and t1 - t0 > 1.2:
            p = d['pos'][0] if d['pos'] else (960, 540); S_.append((t0, t0 + .42, (lerp(960, p[0], .6), lerp(540, p[1], .6), 1.9), WIDE, snap)); t = t0 + .42
        ev = [(k, x, d['pos'][k]) for k, x in enumerate(q.ev_t) if k < len(d['pos']) and t + .5 < x < t1 - .5]
        for k_, x, p in ev:
            x0 = max(t + .02, x - .4); tgt = (p[0], p[1], d['z'] if k_ < len(d['pos']) - 1 else 1.45) if d['hard'] else (lerp(960, p[0], .16), lerp(540, p[1], .12), 1 + (d['z'] - 1) * .42); rest = (cur[0], cur[1], cur[2] * 1.015); S_.append((t, x0, cur, rest, smooth)); S_.append((x0, x0 + .75, rest, tgt, inout)); cur = tgt; t = x0 + .75
            if t >= t1 - .05: break
        if t < t1: S_.append((t, t1, cur, (cur[0], cur[1], cur[2] * (1.035 if t1 - t < 5 else 1.06)), smooth))
        i = j
    return S_
SNDS = dict(push='swoosh', whip='whip', flood='flood', portal='swoosh', iris='down', carry='swoosh', tear='tear', flip='whip', snap='swoosh')
class Film:
    def __init__(s, shots, tag, off, min_len=0):
        L = parse(shots, tag); make_voices(L, off); s.tl = timeline(L, min_len); s.END = s.tl.end; s.sc = []; s.tr = []; s.fx = []; s.qs = []; s.shots = shots; s.chap = []; n = 0; st = dict(plaster=0, crown=0); E.SHAKES[:] = []; sh = []
        for i, x in enumerate(shots):
            if x['scene'] == 'chapter': n += 1
            q = Q(x, s.tl, n); d = SC[x['scene']]; a = 0 if i == 0 else s.tl.cut(x['ids'][0]); b = s.END if i == len(shots) - 1 else s.tl.cut(shots[i + 1]['ids'][0]); q.T = b - a
            md = x['kw'].get('st') or x['kw'].get('mode')            # the story leaves marks on Tank: the loss plaster, then a crown
            if md == 'slap': st['plaster'] = 1
            if md == 'crown': st['crown'] = 1
            q.st = dict(st)
            if md == 'peel': st['plaster'] = 0
            if x['scene'] == 'chapter': s.chap.append((a, x['kw']['title']))
            def draw(c, t, tg, q=q, f=d['fn']): q.t, q.tg = t, tg; f(c, q)
            t_ = x['kw'].get('tr'); sc_ = Scene(f"{i}:{x['scene']}", a, b, draw, cameras(q, a, b, d, t_ == 'snap')); s.sc.append(sc_); s.qs.append(q)
            if i: q.prev = s.sc[i - 1]
            if i and t_ and t_ != 'snap':
                if t_ == 'portal' and x['scene'] != 'board': t_ = 'push'
                kw = dict(push=dict(dir=('up', 'left', 'down', 'right')[i % 4]), whip=dict(dir=('left', 'right')[i % 2]), flood=dict(sprite=lambda c: (c.scale(1.25, 1.25), mini('Y')(c)), size=120, dir='down'), portal=dict(rect=(230, 125, 380, 214)), iris=dict(at_xy=(960, 560)), carry=dict(sprite=lambda c: (c.translate(0, 250), c.scale(3.2, 3.2), i_truck(c)), width=420)).get(t_, {}); s.tr.append(Trans('portal_out' if t_ == 'portal' else t_, a, **kw))
            if i and t_: s.fx.append((a - (.42 if t_ == 'flood' else .08), SNDS[t_], .55))
            if x['scene'] == 'card':
                for w, t in q.words(0): s.fx += [(t + .035 * k, 'key', .9) for k in range(len(w))]
                s.fx.append((a + .02, 'thunk', .5))
            elif x['scene'] == 'chapter': s.fx += [(a + .05, 'boom', .55)] + [(a + .2 + .04 * k, 'key', .8) for k in range(len(x['kw']['title']))]
            else:
                snd = d['snd']; s.fx += [(t, snd if k % 2 == 0 or snd not in ('pop2', 'thunk') else {'pop2': 'thunk', 'thunk': 'pop2'}[snd], .42) for k, t in enumerate(q.ev_t)]
                if snd in ('thunk', 'boom') and not d['flat']: sh += [(t + .02, 9 if snd == 'thunk' else 14) for t in q.ev_t]
        s.sh = sh; E.SHAKES[:] = sh
        if tag == 'f': write_plan(s)
        s.chap_t = [0] + [a for a, _ in s.chap] + [s.END]

# ------------------------------------------------------------------------------------------------ the 3D worlds: plan for render3d.mjs, then make sure the frames exist
def write_plan(F):
    P = []
    for sc_, q, x in zip(F.sc, F.qs, F.shots):
        if not x['scene'].startswith('w_'): continue
        P.append(dict(a=round(sc_.start, 4), b=round(sc_.end, 4), world=x['scene'][2:], cam=x['kw'].get('cam') or x['kw'].get('mode'), kw={k: v for k, v in x['kw'].items() if isinstance(v, (int, float, str, list, dict))}, ev=[round(t - sc_.start, 4) for t in q.ev_t]))
    sh = [[round(a, 3), b] for a, b in F.sh]; os.makedirs('web', exist_ok=True); s_ = json.dumps(dict(shots=P, shakes=sh))
    old = open('web/plan.json').read() if os.path.exists('web/plan.json') else ''
    if s_ != old: open('web/plan.json', 'w').write(s_)
    F.has3d = bool(P)
def ensure_3d(F):
    if not getattr(F, 'has3d', False): return
    if not shutil.which('node'): sys.exit('This film has 3D worlds. Install Node.js (nodejs.org), then run: npm install')
    if not os.path.isdir('node_modules'): subprocess.run('npm install', shell=True, check=True)
    r = subprocess.run(['node', 'render3d.mjs'] + (['--soft'] if opt('--soft') else []))
    if r.returncode: sys.exit('the 3D render stopped; run the same command again to continue')

# ------------------------------------------------------------------------------------------------ sound: every chapter gets its own groove
MOODS = [('tense', 104), ('warm', 98), ('mystery', 92), ('tense', 112), ('epic', 104), ('sad', 90), ('warm', 100), ('epic', 96), ('mystery', 86)]
def mix(F, path, moods=MOODS, seed=41):
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); T = F.chap_t; LV = list(F.tl.L.values()); Rr = np.random.default_rng(seed); old = dict(pop=E.sfx_pop, ding=E.sfx_ding, thud=E.sfx_thud, tick=E.sfx_tick, whoosh=E.sfx_whoosh); cache = {}
    cards = [(q.lines[0]['t0'] - .1, q.lines[-1]['t1'] + .5) for q in F.qs if q.name in ('card', 'lightsout')]
    for i, (a, b) in enumerate(zip(T, T[1:])):
        i0, i1 = int(a * SR), int(b * SR); N = i1 - i0; v = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
        if N <= 0: continue
        for l in LV:
            p = int(l['t0'] * SR) - i0
            if l['who'] != '_' and 0 <= p < N: x = l['audio'][:N - p]; v[p:p + len(x)] += x / (np.sqrt((x ** 2).mean()) + 1e-6) * .125       # every voice at the same loudness
        for t, nm, g in F.fx:
            p = int(t * SR) - i0
            if 0 <= p < N:
                if nm not in cache: cache[nm] = (SFX.get(nm) or old[nm])().astype(np.float32)
                x = cache[nm]; r = Rr.uniform(.93, 1.07); x = np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x).astype(np.float32)[:N - p]; fx[p:p + len(x)] += g * x
        md, bpm = moods[i % len(moods)]; loop = groove(min(64 * 60 / bpm, b - a), md, bpm, seed + i * 7); m = np.resize(loop, N).astype(np.float32); m /= np.abs(m).max() + 1e-6
        k = SR // 50; e = (np.abs(v[:N // k * k]).reshape(-1, k).max(1) > .03).astype(np.float32); e = np.convolve(e, np.ones(14) / 14, 'same'); tt = a + np.arange(len(e)) / 50
        g = (1 - .58 * e); 
        for x, y in cards: g *= 1 - np.clip(np.minimum((tt - x) / .05, (y - tt) / .4), 0, 1) * .97
        g *= np.clip(np.minimum((tt - a) / .5, (b - tt) / 1.0), 0, 1); g = np.repeat(g.astype(np.float32), k); g = np.concatenate([g, np.full(N - len(g), g[-1] if len(g) else 0, np.float32)]); mu = m * g * .15
        o = np.tanh(np.stack([v + fx * .62 + mu, v + fx * .62 + np.roll(mu, 480)], 1) * 1.05); w.writeframes((np.clip(o, -1, 1) * 32000).astype(np.int16).tobytes())
    w.close()

# ------------------------------------------------------------------------------------------------ rendering in resumable parts
def srchash(extra=''):
    h = hashlib.md5(extra.encode())
    for f in ('engine.py', 'motion.py', 'kit.py', 'scenes_u.py', 'scenes_d1.py', 'scenes_d2.py', 'scenes_d3.py', 'scenes_w.py', 'script.py', 'video.py'): h.update(open(f, 'rb').read())
    return h.hexdigest()[:10]
_F = {}
def film(kind, off):
    if kind not in _F: _F[kind] = Film(script.SHOTS, 'f', off, MIN_LEN) if kind == 'film' else Film(script.SHOTS, 's', off)
    E.SHAKES[:] = _F[kind].sh; return _F[kind]
def job(a):
    kind, off, t0, t1, path = a; cv2.setNumThreads(1); F = film(kind, off); tmp = path[:-4] + f'.{os.getpid()}.part.mp4'; w, h = (W, H) if kind == 'film' else (1080, 1920)
    pic = lambda i: frame_fx(F.sc, i / FPS, F.END, F.tr) if kind == 'film' else short_frame(F, i / FPS)
    def frames():
        for i in range(t0, t1): s = pic(i); s.flush(); yield bytes(s.get_data())
    for k in range(3):                                                  # a part that fails is tried again by itself
        try: M.save_video(tmp, frames(), w, h, crf=19, extra=('-threads', '2')); break
        except RuntimeError as e:
            print(f'\n  {e}', flush=True)
            if k == 2: raise
    os.replace(tmp, path); return t1 - t0
def render_all(kind, off, out, t_from=0, t_to=None):
    from multiprocessing import get_context
    F = film(kind, off); t_to = F.END if t_to is None else min(F.END, t_to); n = int(sys.argv[sys.argv.index('--workers') + 1]) if opt('--workers') else max(1, min(6, (os.cpu_count() or 2) - 2) if (os.cpu_count() or 2) > 3 else (os.cpu_count() or 1))
    d = os.path.join(WORK, f'{kind}_{srchash(str(round(F.END, 3)) + str(off))}'); os.makedirs(d, exist_ok=True); st = 15 * FPS; f0, f1 = int(t_from * FPS), int(round(t_to * FPS)); J = []; P = []
    for a in range(f0 // st * st if t_from == 0 else f0, f1, st): b = min(f1, a + st); p = f'{d}/{a:06d}_{b:06d}.mp4'; P.append(p); J.append((kind, off, a, b, p)) if not os.path.exists(p) else None
    tot = sum(j[3] - j[2] for j in J); print(f'{kind}: {(f1 - f0) / FPS / 60:.1f} min, {len(P) - len(J)} of {len(P)} parts already done, {n} workers', flush=True); t = time.time(); done = 0
    if J:
        with get_context('spawn').Pool(n) as pool:
            for k in pool.imap_unordered(job, J): done += k; el = time.time() - t; print(f'\r  {100 * done / tot:5.1f}%   {el / 60:.1f} min gone, about {el / done * (tot - done) / 60:.0f} min left   ', end='', flush=True)
        print()
    wav = os.path.join(WORK, kind + '.wav'); print('mixing sound', flush=True); mix(F, wav) if kind == 'film' else mix(F, wav, [('tense', 112)], 77); lst = f'{d}/list_{f0}_{f1}.txt'; open(lst, 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in P)); os.makedirs(OUT, exist_ok=True)
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-ss', str(f0 / FPS), '-t', str((f1 - f0) / FPS), '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    if r.returncode: sys.exit('ffmpeg could not join the parts')
    print('DONE ->', out, flush=True)

# ------------------------------------------------------------------------------------------------ the 9:16 short: hook on top, picture in the middle, big captions below
VW = 1500
def short_frame(F, tg):
    tg = min(tg, F.END - .001); i = next((k for k, s in enumerate(F.sc) if s.start <= tg < s.end), len(F.sc) - 1); sc_, q = F.sc[i], F.qs[i]; E.TNOW = tg; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    vgrad(c, 0, 0, 1080, 1920, rgb('#1a1230'), rgb('#3a1f48')); glow(c, 540, 820, 900, rgb('#ff8a5a'), .18); y0, ph = 370, 778
    if q.name == 'vote':
        y0, ph = 350, 1010
        for k, (t_, col, y) in enumerate(((q.kw['a'], '#e0563a', 600), (q.kw['b'], '#3b82d8', 1130))):
            u = tg - q.ev_t[k] + .35
            if u > 0:
                with at(c, 540, y, max(.01, sp(u)), wobble(u, .05)): R(c, -470, -210, 940, 420, 40, col, 12); C(c, -340, 0, 92, '#fffdf4', 10); text(c, 'AB'[k], -340, 46, 140, INK); [text(c, l, 90, -20 + j * 120, 100 if j else 120, (1, 1, 1)) for j, l in enumerate(t_.split('|'))]
        text(c, 'VS', 540, 900, 120, rgb('#f4d35e'))
    else:
        k = 1080 / VW; keep = E.camera_at(sc_, tg); E.CAM[:] = [960 + (keep[0] - 960) * .5, keep[1], 1 + (keep[2] - 1) * .35, keep[3], keep[4]]; p = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, ph); p.set_device_scale(k, k); p.set_device_offset(-(960 - VW / 2) * k, -(540 * k - ph / 2)); pc = cairo.Context(p); sc_.draw(pc, tg - sc_.start, tg); p.set_device_scale(1, 1); p.set_device_offset(0, 0)
        u = tg - sc_.start; sl = 1080 * (1 - snap(u / .3)) if i and u < .3 else 0; c.new_path(); c.rectangle(0, y0, 1080, ph); c.save(); c.clip(); c.set_source_surface(p, sl * (1 if i % 2 else -1), y0); c.paint(); c.restore(); FB(c, 0, y0 - 8, 1080, 10, '#f4d35e'); FB(c, 0, y0 + ph - 2, 1080, 10, '#f4d35e')
    c.identity_matrix(); bigtext(c, 'A WAR MADE IT RICH.', 540, 150, 104, '#ffffff'); bigtext(c, 'WHO PAID?', 540, 280, 130, '#f4d35e')
    W_ = [(shown(w), t) for w, t in q.W]; n = max([k for k, (w, t) in enumerate(W_) if t <= tg + .02] or [0]); g0 = 0; G_ = []
    for k, (w, t) in enumerate(W_):
        if k - g0 >= 4 or (k > g0 and W_[k - 1][0][-1] in '.?!,'): G_.append((g0, k)); g0 = k
    G_.append((g0, len(W_))); a, b = next((g for g in G_ if g[0] <= n < g[1]), G_[-1]); ws = [w for w, _ in W_[a:b]]; sz = 118; tw = sum(text_width(c, w, sz) for w in ws) + 34 * (len(ws) - 1); two = tw > 1000; rows = [ws] if not two else [ws[:(len(ws) + 1) // 2], ws[(len(ws) + 1) // 2:]]; kk = a; base = 1340 if q.name != 'vote' else 1560
    for j, r in enumerate(rows):
        tw = sum(text_width(c, w, sz) for w in r) + 34 * (len(r) - 1); x = 540 - tw / 2
        for w in r: ww = text_width(c, w, sz); bigtext(c, w, x + ww / 2, base + j * 140 + (0 if two else 60), sz * (1.06 if kk == n else 1), '#f4d35e' if kk == n else '#ffffff', out=10); x += ww + 34; kk += 1
    return s

# ------------------------------------------------------------------------------------------------ thumbnails
def thumb():
    import scenes_u as U
    class D:
        tg = 1.0; lines = []; st = {}; kw = {}
        def m(s, w): return 0
    os.makedirs(OUT, exist_ok=True); q = D(); E.TNOW = .2; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); FB(c, 0, 0, W, H, '#1c6a3e')
    for i in range(0, 28, 2): t = i / 28 * TAU; c.new_path(); poly(c, [(960, 640), (960 + 3000 * math.cos(t), 640 + 3000 * math.sin(t)), (960 + 3000 * math.cos(t + .22), 640 + 3000 * math.sin(t + .22))]); fill(c, rgb('#2a8a52'), .6)
    glow(c, 960, 700, 900, rgb('#ffd27a'), .5)
    with at(c, 1450, 1060, 1.25): U.car(c, 0, 0, 1, '#2d2f36')
    with at(c, 1500, 560, 1.2, .12): R(c, -170, -120, 340, 240, 22, '#ffffff', 8); text(c, 'APP CLOSED', 0, 20, 64, rgb('#c8312c'))
    actor(c, 470, 1500, 2.6, LOOKS['kunle'], hands=HANDS['up'], brow=-1, smile=-.8, mouth=.95, gaze=(.6, -.2), sweat=1)
    bigtext(c, 'UBER LEFT?!', 960, 235, 230, '#ffd84d', out=20); s.flush()
    cv2.imwrite(f'{OUT}/{TITLE} - thumbnail.png', cv2.resize(np.array(M._arr(s))[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA)); print('thumbnail saved')

def srt(F, path):
    f = lambda t: f'{int(t // 3600):02d}:{int(t // 60) % 60:02d}:{int(t) % 60:02d},{int(t * 1000) % 1000:03d}'; o = []; n = 0
    for l in F.tl.L.values():
        if l['who'] == '_': continue
        W_ = [(shown(w), t) for w, t in F.tl.words(l['id'], l['txt'])]; grp = []; cur = []
        for w in W_:
            if cur and (sum(len(x[0]) + 1 for x in cur) + len(w[0]) > 74 or (cur[-1][0][-1] in '.?!' and sum(len(x[0]) + 1 for x in cur) > 38)): grp.append(cur); cur = []
            cur.append(w)
        grp.append(cur); st_ = [g[0][1] for g in grp] + [l['t1'] + .12]
        for k, g in enumerate(grp):
            s_ = ' '.join(x[0] for x in g)
            if len(s_) > 40: m_ = min((i for i, ch in enumerate(s_) if ch == ' '), key=lambda i: abs(i - len(s_) / 2)); s_ = s_[:m_] + '\n' + s_[m_ + 1:]
            n += 1; o.append(f'{n}\n{f(st_[k])} --> {f(st_[k + 1] - .02)}\n{s_}\n')
    os.makedirs(OUT, exist_ok=True); s_ = '\n'.join(o); open(path, 'w', encoding='ascii').write(s_)
def chapters(F):
    s = ['0:00 A gate that would not open'] + [f'{int(a // 60)}:{int(a % 60):02d} {t}' for a, t in F.chap]; os.makedirs(OUT, exist_ok=True); open(f'{OUT}/youtube chapters.txt', 'w').write('\n'.join(s) + '\n'); return s
def sheet(F, kind, t0, t1, n, path, cols=5, size=480):
    im = []
    for t in (np.linspace(t0, t1, n) if n else t0):
        s = frame_fx(F.sc, float(t), F.END, F.tr) if kind == 'film' else short_frame(F, float(t)); s.flush(); a = np.array(M._arr(s))[:, :, :3]; a = cv2.resize(a, (size, int(size * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA); cv2.putText(a, f'{t:.1f} ' + next((x.name for x in F.sc if x.start <= t < x.end), ''), (4, 16), 0, .5, (0, 0, 0), 4); cv2.putText(a, f'{t:.1f} ' + next((x.name for x in F.sc if x.start <= t < x.end), ''), (4, 16), 0, .5, (0, 255, 255), 1); im.append(a)
    while len(im) % cols: im.append(im[0] * 0)
    cv2.imwrite(path, np.vstack([np.hstack(im[i:i + cols]) for i in range(0, len(im), cols)]), [1, 84])

if __name__ == '__main__':
    A_ = [a for a in sys.argv[1:] if not a.startswith('--')]; cmd = A_[0] if A_ else 'all'; off = opt('--offline'); os.makedirs(WORK, exist_ok=True)
    if not shutil.which('ffmpeg'): sys.exit('ffmpeg was not found. Install it and make sure it is on PATH.')
    num = [float(a) for a in A_[1:] if re.fullmatch(r'[\d.]+', a)]
    if cmd == 'thumb': thumb()
    elif cmd in ('voice', 'times', 'srt'):
        F = film('film', off); print(f'film length {F.END / 60:.2f} min, {len(F.sc)} scenes'); print('\n'.join(chapters(F))); srt(F, f'{OUT}/{TITLE}.srt')
        if cmd == 'voice': print(f"short length {film('short', off).END:.1f} s")
    elif cmd == 'still': F = film('film', off); os.makedirs(OUT, exist_ok=True); frame_fx(F.sc, num[0], F.END, F.tr).write_to_png(f'{OUT}/still_{num[0]:.1f}.png'); print('saved')
    elif cmd == 'preview': a, b = num if len(num) == 2 else (0, num[0] if num else 90); ensure_3d(film('film', off)); render_all('film', off, f'{OUT}/preview.mp4', a, b)
    elif cmd == '3d': ensure_3d(film('film', off))
    elif cmd == 'check': F = film('film', off); qa_overlap(F.sc, F.END, [s.start + (s.end - s.start) * k for s in F.sc for k in (.3, .65, .97)], F.tr)
    elif cmd == 'short': F = film('short', off); render_all('short', off, f'{OUT}/{SHORT_TITLE}.mp4'); srt(F, f'{OUT}/{SHORT_TITLE}.srt')
    elif cmd in ('film', 'all'):
        F = film('film', off); print(f'film length {F.END / 60:.2f} min'); chapters(F); srt(F, f'{OUT}/{TITLE}.srt')
        if cmd == 'all': thumb()
        ensure_3d(F); render_all('film', off, f'{OUT}/{TITLE}.mp4')
        if cmd == 'all': S2 = film('short', off); render_all('short', off, f'{OUT}/{SHORT_TITLE}.mp4'); srt(S2, f'{OUT}/{SHORT_TITLE}.srt'); print('\nEverything is in the output folder.')
    else: print(__doc__)
