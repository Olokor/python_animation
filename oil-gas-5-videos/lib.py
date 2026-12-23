"""
lib.py - shared pipeline for the LinkedIn oil and gas cartoon news videos (9:16, 1080x1920).

Each episode file defines a list of beats (one spoken sentence = one beat = one scene)
and calls lib.main(EP). Commands (run from this folder):

    python ep01_dangote.py tts      # make / refresh voice files only (needs internet for Edge TTS)
    python ep01_dangote.py stills   # one PNG per beat + contact sheets in out/<ep>/stills
    python ep01_dangote.py qa       # overlap checker (text / tags / faces / captions)
    python ep01_dangote.py thumb    # cover image
    python ep01_dangote.py render   # video only, parallel segments
    python ep01_dangote.py all      # tts + audio mix + render + mux + thumb  -> out/<ep>/<ep>.mp4

Layout rules (LinkedIn vertical):
    Everything important stays inside the centre 4:5 area (y 285..1635) so it survives a feed crop.
    Stage (pictures)   y 300..1300
    Captions           y 1340..1540 (burned in - most LinkedIn viewers watch muted)
"""
import os, sys, math, hashlib, subprocess, wave, asyncio, shutil, glob
from pathlib import Path
import numpy as np
import cairo
import engine as E
from engine import (W, H, FPS, INK, clamp, ease, ease_in, smooth, back, lerp, rgb, rr, fs, fill,
                    line, poly, glow, vgrad, text, text_width, star, vignette, talking, blinking,
                    person, animal, calendar, wall_clock, coin, dust, steam, rain, snow, fire,
                    flicker, city_windows, GRAIN)
import motion as M                      # transitions, 3D sets, acting, weight, extra sounds (shared by the three video skills)

ACTED = [False]                         # EP.acted = True -> every person() gets elbows, eyebrows and weight
def person(c, x, y, s=1.0, **kw):
    """engine person(), or the acted version when the episode sets EP.acted = True (same arguments)"""
    (M.acted if ACTED[0] else E.person)(c, x, y, s, **kw)

ROOT = Path(__file__).resolve().parent
STAGE_TOP, STAGE_BOT = 300, 1300
CAP_TOP, CAP_BOT = 1340, 1540
YEL = rgb('#f4d35e')
WHITE = (1, 1, 1)
CAP_FONT = 'Patrick Hand'

# =====================================================================================
#  Beats
# =====================================================================================
class B:
    """
    One spoken sentence.
    spk   : narrator or a character key from EP.voices ('N' = narrator)
    cap   : on-screen caption (digits)            say : what the voice reads (numbers as words)
    scene : function f(c, k, tg, b)  k = 0..1 progress through this beat
    kw    : dict of extra parameters for the scene
    fx    : [(frac, 'pop'|'thud'|'ding'|'tick'|'whoosh'|'cash'|'gong'|'rimshot'|'swish'|'buzz', gain)]
    shake : (frac, px)
    cam   : ((cx,cy,z0),(cx,cy,z1)) slow push; default gentle centre push
    focus : (cx,cy) where the second, closer framing goes on long lines
    card  : True for black typed cards (no burned caption, ticks while typing)
    tr    : transition INTO this beat: push whip flip flood portal_in portal_out match carry tear iris (see motion.Trans)
    trk   : dict of options for it, e.g. tr='push', trk=dict(dir='up')  or  tr='portal_in', trk=dict(rect=(x, y, w, h))
            rect / a / b / at_xy are screen pixels: L.scr(x, y) converts stage coordinates
    """
    def __init__(self, spk, cap, scene, say=None, kw=None, fx=(), shake=None, cam=None,
                 focus=None, card=False, hold=None, tr=None, trk=None):
        self.spk, self.cap, self.scene = spk, cap, scene
        self.say = say if say is not None else cap
        self.kw = kw or {}
        self.fx, self.shake, self.cam, self.focus, self.card = list(fx), shake, cam, focus, card
        self.hold = hold
        self.start = self.end = self.vend = 0.0
        self.wav = None
        self.tr, self.trk, self.trans, self._env = tr, dict(trk or {}), None, None

    @property
    def dur(self): return self.end - self.start

    def talk(self, tg, who):
        """mouth openness for character `who` - only while this beat's line is spoken by them"""
        if self.spk != who: return 0.0
        if self.wav is None: return talking(tg, (self.start, self.vend))        # no voice yet: a plain wave
        if self._env is None: self._env = envelope(self.wav)
        i = int((tg - self.start) * 50)                                          # real voice: the mouth follows the loudness
        return float(self._env[i]) if 0 <= i < len(self._env) and tg <= self.vend else 0.0

    def at(self, frac):
        """time when `frac` of the line has been spoken: for moves that must land on a word"""
        return lerp(self.start, self.vend, frac)


class Episode:
    def __init__(self, name, title, beats, voices, rate='+6%', mood='warm', seed=1, bpm=84,
                 thumb=None, end_pad=1.2):
        self.name, self.title, self.beats, self.voices = name, title, beats, voices
        self.rate, self.mood, self.seed, self.bpm, self.thumb = rate, mood, seed, bpm, thumb
        self.end_pad = end_pad
        self.out = ROOT / 'out' / name
        self.adir = ROOT / 'audio' / name
        self.END = 0.0

# =====================================================================================
#  Voice (Edge TTS) and timing
# =====================================================================================
_TTS_WARNED = [False]
TTS_ERRORS = []
CAPTIONS = [True]          # turned off with --no-captions

def _wav_len(p):
    with wave.open(str(p), 'rb') as w: return w.getnframes() / w.getframerate()

def envelope(wav):
    """voice file -> mouth openness 0..1, 50 values a second"""
    with wave.open(str(wav), 'rb') as w:
        a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)); n = w.getframerate() // 50
    if len(a) < n: return np.zeros(1)
    e = a[:len(a) // n * n].reshape(-1, n).mean(1); e = np.convolve(e, np.ones(3) / 3, 'same')
    return np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1) ** .7

def synth(ep, text_, voice, rate, allow_net=True):
    """returns path to a 44.1 kHz mono wav (cached by text+voice+rate), or None if unavailable"""
    ep.adir.mkdir(parents=True, exist_ok=True)
    key = hashlib.md5(f'{voice}|{rate}|{text_}'.encode()).hexdigest()[:12]
    wav = ep.adir / f'{key}.wav'
    if wav.exists(): return wav
    if not allow_net: return None
    mp3 = ep.adir / f'{key}.mp3'
    last = None
    for attempt in range(3):
        try:
            import edge_tts
            async def go():
                await edge_tts.Communicate(text_, voice, rate=rate).save(str(mp3))
            asyncio.run(go())
            if not mp3.exists() or mp3.stat().st_size < 1000:
                raise RuntimeError('Edge TTS returned an empty file')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(mp3), '-ac', '1', '-ar', '44100',
                            str(wav)], check=True)
            mp3.unlink(missing_ok=True)
            return wav
        except Exception as ex:
            last = ex
    TTS_ERRORS.append(f'{voice}: {type(last).__name__}: {last}')
    if not _TTS_WARNED[0]:
        print(f'[tts] Edge TTS failed: {type(last).__name__}: {last}')
        _TTS_WARNED[0] = True
    return None

def estimate(text_): return max(1.3, len(text_.split()) / 2.75 + 0.25)

def build_timeline(ep, allow_net=True):
    t = 0.0
    for n_, b in enumerate(ep.beats):
        voice = ep.voices['N' if b.spk == 'N' else b.spk]
        rate = ep.rate if b.spk == 'N' else '+0%'
        b.wav = synth(ep, b.say, voice, rate, allow_net) if b.say else None
        vd = _wav_len(b.wav) if b.wav else (estimate(b.say) if b.say else 0.0)
        gap = 0.30 if b.card else (0.10 if b.spk == 'N' else 0.18)
        if n_ + 1 < len(ep.beats) and ep.beats[n_ + 1].tr: gap = max(gap, 0.32)      # room for the move between two lines
        if b.hold: gap = b.hold
        b.start, b.vend = t, t + vd
        b.end = t + vd + gap
        t = b.end
    ep.END = t + ep.end_pad
    ep.beats[-1].end = ep.END                    # last beat holds to the end
    for n_, b in enumerate(ep.beats):
        kw = dict(b.trk); b.trans = M.Trans(b.tr, b.start, kw.pop('dur', None), **kw) if b.tr and n_ else None
    return ep.END

# =====================================================================================
#  Overlap QA recorder
# =====================================================================================
REC = None          # list while QA is sampling, else None

def reg(c, x, y, w, h, kind):
    if REC is None: return
    pts = [c.user_to_device(px, py) for px, py in ((x, y), (x + w, y), (x, y + h), (x + w, y + h))]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    REC.append((kind, min(xs), min(ys), max(xs), max(ys)))

# =====================================================================================
#  Shared drawing helpers (vertical)
# =====================================================================================
def T(c, s, x, y, size, col=INK, align='c', font='Caveat', a=1.0, kind='text', outline=None):
    """text that registers for overlap QA. outline=(colour, width) for a stroke behind."""
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    e = c.text_extents(s)
    x0 = x - e.x_advance / 2 if align == 'c' else (x - e.x_advance if align == 'r' else x)
    if outline:
        c.move_to(x0, y); c.text_path(s)
        c.set_source_rgba(*outline[0], a); c.set_line_width(outline[1]); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke()
    c.move_to(x0, y); c.set_source_rgba(*col, a); c.show_text(s)
    if kind: reg(c, x0, y - size * 0.72, e.x_advance, size * 0.9, kind)
    return e.x_advance

def tag(c, x, y, label, k, rot=-0.08, col='#f4d35e', size=78, w=170):
    if k <= 0.02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    tw = max(w, text_width(c, label, size) + 70)
    rr(c, -tw / 2, -50, tw, 100, 16); fs(c, rgb(col), 6)
    c.arc(-tw / 2 + 24, -27, 8, 0, 2 * math.pi); fs(c, WHITE, 4)
    text(c, label, 8, 24, size, INK)
    reg(c, -tw / 2, -50, tw, 100, 'tag')
    c.restore()

def stamp(c, x, y, label, k, rot=-0.18, col='#d62f2f', size=120, backing=True):
    """slam-in stamp with white backing so it reads on any wall. k = (tg - t_hit)/0.25"""
    if k <= 0: return
    sc = 1 + 1.6 * (1 - ease(k)); a = min(1, k * 3)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    tw = text_width(c, label, size) + 100
    if backing:
        rr(c, -tw / 2, -78, tw, 156, 18); c.set_source_rgba(1, 0.98, 0.94, 0.92 * a); c.fill()
    rr(c, -tw / 2, -78, tw, 156, 18); c.set_source_rgba(*rgb(col), a); c.set_line_width(12); c.stroke()
    text(c, label, 0, 42, size, rgb(col), a=a)
    reg(c, -tw / 2, -78, tw, 156, 'stamp')
    c.restore()

def P(c, x, y, s=1.0, **kw):
    """person() that registers its face for QA"""
    person(c, x, y, s, **kw)
    flip = kw.get('flip', False)
    reg(c, x - 78 * s, y - 348 * s, 156 * s, 156 * s, 'face')

def face_box(c, x, y, r):
    """register any drawn face (a talking barrel, a flame) so QA keeps tags and captions off it"""
    reg(c, x - r, y - r, 2 * r, 2 * r, 'face')

def plate(c, x, y, w, h, kind='tag'):
    """register a motion.py prop (swing_tag, odometer, pin_note) for QA. x, y = its centre"""
    reg(c, x - w / 2, y - h / 2, w, h, kind)

def scr(x, y, shot=(540, 960, 1.0), d=1.0):
    """stage coordinates -> screen pixels for a camera (cx, cy, zoom); use it for transition rects"""
    return M.to_screen(x, y, shot, d)

def top_label(c, s, a=1.0):
    """place / date label - top of the safe area (bottom is LinkedIn's UI)"""
    if a <= 0: return
    c.save(); c.identity_matrix()
    c.select_font_face('Caveat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(48)
    w = c.text_extents(s).x_advance + 60
    rr(c, 50, 318, w, 72, 10); c.set_source_rgba(0.06, 0.06, 0.08, 0.82 * a); c.fill()
    c.rectangle(50, 318, 10, 72); c.set_source_rgba(*YEL, a); c.fill()
    T(c, s, 80, 368, 48, WHITE, align='l', a=a, kind='label')
    c.restore()

def lab_alpha(k, dur, inn=0.12, hold=2.4):
    t = k * dur
    return ease(t / 0.4) * (1 - smooth((t - hold) / 0.4))

def sky(c, top='#ffb36b', bot='#ff7a59', d=0.6):
    E.cam(c, d); vgrad(c, -600, -600, W + 1200, H + 1200, rgb(top), rgb(bot))

def sun(c, x, y, r=150, col='#ffe08a'):
    glow(c, x, y, r * 3, rgb(col), 0.45); c.arc(x, y, r, 0, 2 * math.pi); fill(c, rgb(col))

def ground(c, y, col='#3c3a4a', d=1.0):
    E.cam(c, d); c.rectangle(-600, y, W + 1200, H + 800); fill(c, rgb(col))

def skyline(c, base, seed=3, col='#2d2a46', win=True, h0=180, h1=520):
    r_ = np.random.default_rng(seed); x = -500
    while x < W + 500:
        w = int(r_.integers(70, 160)); h = int(r_.integers(h0, h1))
        c.rectangle(x, base - h, w, h); fill(c, rgb(col))
        if win: city_windows(c, x, base - h, w, h, seed=int(x), a=0.55)
        x += w + int(r_.integers(4, 26))

def water(c, y, tg, col='#2f6f9f', col2='#24577d'):
    c.rectangle(-600, y, W + 1200, H + 800); fill(c, rgb(col))
    for k in range(10):
        yy = y + 30 + k * 60; ph = tg * (0.6 + k * 0.05)
        for j in range(-2, 12):
            xx = j * 140 + (ph * 60 + k * 37) % 140
            line(c, xx, yy, xx + 50, yy, 4, rgb(col2), 0.7)

def refinery(c, x, base, s=1.0, tg=0.0, glowon=True, extra=0.0, label=None):
    """generic refinery: distillation columns, tanks, flare stack. extra=0..1 builds a twin plant."""
    c.save(); c.translate(x, base); c.scale(s, s)
    if glowon: glow(c, 0, -300, 520, rgb('#ffcf87'), 0.25)
    # tanks
    for tx, tw_ in ((-330, 150), (-170, 120), (250, 160)):
        rr(c, tx - tw_ / 2, -120, tw_, 120, 10); fs(c, rgb('#d9dde3'), 5)
        c.save(); c.translate(tx, -120); c.scale(1, 0.25); c.arc(0, 0, tw_ / 2, math.pi, 2 * math.pi); c.restore()
        fs(c, rgb('#eef1f4'), 4)
        line(c, tx - tw_ / 2 + 10, -60, tx + tw_ / 2 - 10, -60, 3, rgb('#9aa3ad'))
    # columns
    for cx_, hh, ww in ((-40, 470, 56), (40, 400, 48), (115, 330, 42)):
        rr(c, cx_ - ww / 2, -hh, ww, hh, ww / 2); fs(c, rgb('#c9ced6'), 5)
        for q in range(3): line(c, cx_ - ww / 2, -hh + 80 + q * 90, cx_ + ww / 2, -hh + 80 + q * 90, 4)
        glow(c, cx_ + ww / 2 - 6, -hh + 30, 30, rgb('#ff5a3c'), 0.6 * (0.6 + 0.4 * math.sin(tg * 3 + cx_)))
        c.arc(cx_ + ww / 2 - 6, -hh + 30, 6, 0, 2 * math.pi); fill(c, rgb('#ff5a3c'))
    # pipes
    line(c, -330, -60, 115, -60, 10); line(c, -330, -60, 115, -60, 5, rgb('#8b95a1'))
    # flare
    line(c, 380, 0, 380, -560, 14); line(c, 380, 0, 380, -560, 7, rgb('#b7bdc5'))
    fire(c, tg, 380, -560, 0.45)
    if extra > 0:                                 # expansion: twin columns rise
        for cx_, hh, ww in ((-560, 470, 56), (-480, 400, 48)):
            h_ = hh * ease(extra)
            rr(c, cx_ - ww / 2, -h_, ww, h_, ww / 2); fs(c, rgb('#e6c86e'), 5)
    if label: T(c, label, 0, 70, 64, WHITE, outline=(INK, 8))
    c.restore()

def phone(c, x, y, s=1.0, lines_=(), lit=1.0, buzz=0.0, tg=0.0):
    c.save(); c.translate(x + math.sin(tg * 60) * 6 * buzz, y); c.scale(s, s)
    rr(c, -110, -200, 220, 400, 30); fs(c, rgb('#1c1f26'), 6)
    rr(c, -92, -170, 184, 330, 14); fill(c, rgb('#2c3e5c') if lit > 0 else rgb('#11141a'))
    if lit > 0:
        glow(c, 0, 0, 220, rgb('#9cc7ff'), 0.25 * lit)
        rr(c, -80, -130, 160, 120, 14); fill(c, WHITE, lit)
        for i, s_ in enumerate(lines_):
            text(c, s_, -68, -92 + i * 38, 34, INK, align='l', a=lit)
    c.restore()

def flipboard(c, x, y, s, label, col='#1d2230', digit='#f4d35e', w=None):
    """airport-style number board. returns its width"""
    c.save(); c.translate(x, y)
    size = 120
    tw = w or (text_width(c, s, size) + 90)
    rr(c, -tw / 2, -100, tw, 200, 18); fs(c, rgb(col), 7)
    line(c, -tw / 2 + 10, 0, tw / 2 - 10, 0, 3, (0, 0, 0), 0.6)
    text(c, s, 0, 45, size, rgb(digit))
    if label: T(c, label, 0, -125, 52, WHITE, outline=(INK, 8))
    reg(c, -tw / 2, -100, tw, 200, 'tag')
    c.restore()

def arrow(c, x0, y0, x1, y1, col='#3fb950', lw=18):
    line(c, x0, y0, x1, y1, lw + 10); line(c, x0, y0, x1, y1, lw, rgb(col))
    a = math.atan2(y1 - y0, x1 - x0); L = 60
    poly(c, [(x1 + math.cos(a) * 20, y1 + math.sin(a) * 20),
             (x1 - math.cos(a - 0.6) * L, y1 - math.sin(a - 0.6) * L),
             (x1 - math.cos(a + 0.6) * L, y1 - math.sin(a + 0.6) * L)]); fs(c, rgb(col), 6)

def office_bg(c, wall='#cfe0d8', floor='#8a6a4a', win=True, tg=0.0, seed=1):
    E.cam(c, 0.7)
    c.rectangle(-600, -600, W + 1200, H + 1200); fill(c, rgb(wall))
    if win:
        rr(c, 120, 380, 360, 420, 10); fs(c, rgb('#9fd0f0'), 7)
        c.save(); rr(c, 120, 380, 360, 420, 10); c.clip()
        skyline(c, 800, seed=seed, col='#7da7c9', win=False, h0=100, h1=330); c.restore()
        line(c, 300, 380, 300, 800, 6); line(c, 120, 590, 480, 590, 6)
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 1400); fill(c, rgb(floor))
    line(c, -600, 1180, W + 600, 1180, 6)

def plant(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for a in (-0.6, -0.2, 0.2, 0.6):
        c.save(); c.rotate(a); c.save(); c.translate(0, -90); c.scale(0.35, 1); c.arc(0, 0, 70, 0, 2 * math.pi)
        c.restore(); fs(c, rgb('#5fa35a'), 4); c.restore()
    rr(c, -45, -20, 90, 80, 10); fs(c, rgb('#c46a3c'), 5)
    c.restore()

def pie(c, x, y, r, parts, k=1.0, start=-math.pi / 2):
    """parts = [(fraction, colour, label, label_r)]"""
    a = start
    for frac, col, lab, lr in parts:
        a2 = a + 2 * math.pi * frac * k
        c.move_to(x, y); c.arc(x, y, r, a, a2); c.close_path(); fs(c, rgb(col), 6)
        if lab and k > 0.95:
            m = (a + a2) / 2
            T(c, lab, x + math.cos(m) * r * lr, y + math.sin(m) * r * lr + 20, 58, WHITE, outline=(INK, 8))
        a = a2

def crate(c, x, y, w=120, h=90, label='', col='#c98f4e'):
    rr(c, x - w / 2, y - h, w, h, 6); fs(c, rgb(col), 5)
    line(c, x - w / 2, y - h, x + w / 2, y, 4, INK, 0.5)
    if label: text(c, label, x, y - h / 2 + 14, 40, INK)

def cash(c, x, y, w=150, h=70, col='#7bc47f'):
    rr(c, x - w / 2, y - h / 2, w, h, 8); fs(c, rgb(col), 5)
    c.arc(x, y, h * 0.3, 0, 2 * math.pi); c.set_source_rgba(*INK, 0.6); c.set_line_width(3); c.stroke()

def board(c, x, y, w, h, col='#24433a'):
    rr(c, x - w / 2, y - h / 2, w, h, 14); fs(c, rgb('#8a5a2b'), 6)
    rr(c, x - w / 2 + 18, y - h / 2 + 18, w - 36, h - 36, 8); fill(c, rgb(col))

# ------------------------------------------------------------------ cards
def card_scene(c, k, tg, b):
    """black typed card. kw: lines=[(text, colour)] typed across the voice span"""
    c.identity_matrix(); c.set_source_rgb(0, 0, 0); c.paint()
    lines_ = b.kw['lines']
    span = max(0.3, b.vend - b.start)
    n = len(lines_)
    total = sum(len(s) for s, *_ in lines_)
    t_ = tg - b.start; acc = 0
    y0 = 960 - (n - 1) * 80
    for i, row in enumerate(lines_):
        s, col = row[0], (row[1] if len(row) > 1 else WHITE)
        size = row[2] if len(row) > 2 else 100
        t0 = span * acc / total * 0.85; t1 = span * (acc + len(s)) / total * 0.85; acc += len(s)
        if t_ < t0: continue
        nchar = int(len(s) * clamp((t_ - t0) / max(0.01, t1 - t0)) + 0.999)
        full = text_width(c, s, size)
        T(c, s[:nchar], W / 2 - full / 2, y0 + i * 160, size, col, align='l', kind='card')

def comment_war_scene(c, k, tg, b):
    """two- or three-option debate card. kw: q=[question lines], opts=[(letter, text, colour)]"""
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1b1030'), rgb('#0d0a18'))
    glow(c, 540, 700, 700, rgb('#ff4d6d'), 0.18)
    kk = back((tg - b.start) / 0.45)
    if kk > 0:
        c.save(); c.translate(540, 450); c.scale(kk, kk)
        rr(c, -330, -60, 660, 120, 20); fs(c, rgb('#ff4d6d'), 6)
        text(c, 'COMMENT WAR', 0, 30, 96, WHITE)
        reg(c, -330, -60, 660, 120, 'tag'); c.restore()
    for i, s in enumerate(b.kw['q']):
        T(c, s, 540, 640 + i * 90, 78, WHITE)
    opts = b.kw['opts']
    for i, (letter, s, col) in enumerate(opts):
        kk = back((tg - b.start - 0.5 - i * 0.35) / 0.4)
        if kk <= 0.02: continue
        y = 880 + i * 150 + (0 if len(opts) == 3 else 40)
        c.save(); c.translate(540, y); c.scale(kk, kk)
        rr(c, -440, -55, 880, 110, 22); fs(c, rgb(col), 6)
        c.arc(-370, 0, 40, 0, 2 * math.pi); fs(c, WHITE, 5)
        text(c, letter, -370, 22, 64, INK)
        text(c, s, -310, 24, 64, INK, align='l')
        reg(c, -440, -55, 880, 110, 'tag'); c.restore()

def end_card_scene(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#10202c'), rgb('#070d12'))
    glow(c, 540, 900, 600, rgb('#f4d35e'), 0.15)
    for i, row in enumerate(b.kw['lines']):
        s, col, size = row
        kk = ease((tg - b.start - i * 0.35) / 0.5)
        T(c, s, 540, 760 + i * 130, size, col, a=kk)
    src = b.kw.get('src', '')
    size = 40
    while size > 24 and text_width(c, src, size) > 980: size -= 2
    T(c, src, 540, 1250, size, (0.7, 0.75, 0.8), a=ease((tg - b.start - 0.8) / 0.5))

# =====================================================================================
#  Captions (burned in)
# =====================================================================================
def _wrap(c, words, size, maxw):
    c.select_font_face(CAP_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    lines_, cur = [], ''
    for w_ in words:
        t_ = (cur + ' ' + w_).strip()
        if c.text_extents(t_).x_advance <= maxw or not cur: cur = t_
        else: lines_.append(cur); cur = w_
    if cur: lines_.append(cur)
    return lines_

def caption_chunks(c, s, size=66, maxw=930, maxlines=2):
    words = s.split(); chunks = []; cur = []
    for w_ in words:
        if len(_wrap(c, cur + [w_], size, maxw)) > maxlines:
            chunks.append(cur); cur = [w_]
        else: cur.append(w_)
    if cur: chunks.append(cur)
    return [' '.join(ch) for ch in chunks]

def draw_caption(c, b, tg):
    if not CAPTIONS[0]: return
    if b.card or not b.cap or tg > b.vend + 0.08: return
    c.identity_matrix()
    chunks = caption_chunks(c, b.cap)
    span = max(0.2, b.vend - b.start)
    total = sum(len(s) for s in chunks)
    acc, cur = 0, chunks[-1]
    for s in chunks:
        if tg - b.start < span * (acc + len(s)) / total: cur = s; break
        acc += len(s)
    size = 66
    lines_ = _wrap(c, cur.split(), size, 930)
    col = WHITE if b.spk == 'N' else YEL
    hgt = len(lines_) * 80 + 40
    y0 = CAP_TOP + (CAP_BOT - CAP_TOP - hgt) / 2
    maxw = max(text_width(c, s, size, CAP_FONT) for s in lines_)
    rr(c, 540 - maxw / 2 - 34, y0, maxw + 68, hgt, 24); c.set_source_rgba(0, 0, 0, 0.58); c.fill()
    reg(c, 540 - maxw / 2 - 34, y0, maxw + 68, hgt, 'caption')
    for i, s in enumerate(lines_):
        T(c, s, 540, y0 + 82 + i * 80, size, col, font=CAP_FONT, outline=(INK, 9), kind=None)

# =====================================================================================
#  Frame
# =====================================================================================
class _BeatScene:
    """one beat dressed as a scene, so motion.py can move it, zoom into it or tear it"""
    def __init__(self, ep, b):
        self.ep, self.b, self.start, self.end, self.draw = ep, b, b.start - getattr(ep, 'lead', 0.0), b.end + 2.0, self._draw
    def cam_at(self, tg): return camera(self.ep, self.b, min(tg, self.b.end))
    def _draw(self, c, t, tg):
        b = self.b; E.cam(c, 1.0); b.scene(c, clamp((tg - b.start) / max(0.01, b.dur)), tg, b); c.identity_matrix()
        if not b.card:
            vignette(c, getattr(self.ep, 'vig', 0.42)); s = c.get_target(); s.flush()
            if getattr(self.ep, 'post', None):
                sx, _ = s.get_device_scale(); ox, oy = s.get_device_offset(); s.set_device_scale(1, 1); s.set_device_offset(0, 0)
                self.ep.post(s); s.set_device_scale(sx, sx); s.set_device_offset(ox, oy)

def moving(ep, tg):
    """(transition, beat before, beat after) while a transition is running, else None"""
    for a, b in zip(ep.beats, ep.beats[1:]):
        if b.trans and b.trans.t0 <= tg < b.trans.t1: return b.trans, a, b
    return None

def beat_at(ep, tg):
    for b in ep.beats:
        if b.start <= tg < b.end: return b
    return ep.beats[-1]

def camera(ep, b, tg):
    k = clamp((tg - b.start) / max(0.01, b.dur))
    p0, p1 = b.cam or ((540, 960, 1.0), (540, 960, 1.05))
    long_ = (b.vend - b.start) > 5.2 and not b.card
    if long_ and k > 0.5:                         # second, closer framing halfway through long lines
        fx, fy = b.focus or (p1[0], 900)
        kk = (k - 0.5) / 0.5
        p0, p1 = (fx, fy, p1[2] + 0.10), (fx, fy, p1[2] + 0.14)
        k = kk
    elif long_:
        k = k / 0.5
    kk = smooth(k)
    cx, cy, z = (lerp(p0[i], p1[i], kk) for i in range(3))
    sx = sy = 0.0
    for b2 in ep.beats:
        if b2.shake:
            t0 = b2.start + b2.shake[0] * (b2.vend - b2.start)
            if 0 <= tg - t0 < 0.6:
                d = math.exp(-(tg - t0) / 0.14); amp = b2.shake[1]
                sx += amp * d * math.sin((tg - t0) * 75); sy += amp * d * math.cos((tg - t0) * 61)
    return [cx, cy, z, sx, sy]

def frame(ep, tg, fx=True):
    """fx=False draws the plain beat with no transition (used by QA)"""
    ACTED[0] = getattr(ep, 'acted', False)
    b = beat_at(ep, tg + (getattr(ep, 'lead', 0.0) if fx else 0.0))      # EP.lead = 0.08: the cut lands in the breath, just before the line
    mv = moving(ep, tg) if fx else None
    E.TNOW = tg
    if mv:
        img = np.ascontiguousarray(M._compose(mv[0], _BeatScene(ep, mv[1]), _BeatScene(ep, mv[2]), tg))
        surf = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        return _finish(ep, b, surf, c, tg)
    E.CAM[:] = camera(ep, b, tg)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0, 0, 0); c.paint()
    k = clamp((tg - b.start) / max(0.01, b.dur))
    E.cam(c, 1.0)
    b.scene(c, k, tg, b)
    c.identity_matrix()
    if not b.card: vignette(c, getattr(ep, 'vig', 0.42))
    if getattr(ep, 'post', None) and not b.card:
        surf.flush(); ep.post(surf); c = cairo.Context(surf)
    return _finish(ep, b, surf, c, tg)

def _finish(ep, b, surf, c, tg):
    """captions, closing fade and grain: always on top, never moved by a transition"""
    if tg >= b.start: draw_caption(c, b, tg)
    if tg > ep.END - 0.5: c.set_source_rgba(0, 0, 0, clamp((tg - (ep.END - 0.5)) / 0.5)); c.paint()
    c.set_operator(cairo.OPERATOR_OVERLAY); c.set_source_surface(GRAIN, 0, 0); c.paint_with_alpha(0.05)
    c.set_operator(cairo.OPERATOR_OVER); surf.flush()
    return surf

# =====================================================================================
#  Sound
# =====================================================================================
SR = E.SR
def sfx_cash():
    n = int(0.5 * SR); x = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2400 * x) + np.sin(2 * np.pi * 3100 * x)) * E._env(n, 0.002, 0.12) * 0.12
def sfx_gong():
    n = int(2.2 * SR); x = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * x) * a for f, a in ((110, 1), (176, .6), (263, .4), (397, .25)))
    return s * E._env(n, 0.004, 0.7) * 0.25
def sfx_rimshot():
    a = E.sfx_tick() * 3; b = E.sfx_thud() * 0.5; n = int(0.5 * SR); out = np.zeros(n)
    out[:len(b)] += b[:n]; i = int(0.09 * SR); out[i:i + len(a)] += a
    x = np.arange(n - int(0.2 * SR)) / SR
    out[int(0.2 * SR):] += np.random.default_rng(5).normal(0, 1, len(x)) * np.exp(-x / 0.18) * 0.12
    return out
def sfx_swish(): return E.sfx_whoosh()[::2] * 0.8
def sfx_buzz():
    n = int(0.6 * SR); x = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * 160 * x)) * (np.sin(2 * np.pi * 8 * x) > 0) * E._env(n, 0.002, 0.4) * 0.06

SFX = {'pop': E.sfx_pop, 'ding': E.sfx_ding, 'thud': E.sfx_thud, 'tick': E.sfx_tick, 'whoosh': E.sfx_whoosh,
       'cash': sfx_cash, 'gong': sfx_gong, 'rimshot': sfx_rimshot, 'swish': sfx_swish, 'buzz': sfx_buzz}
for _n, _f in M.SFX.items(): SFX.setdefault(_n, _f)      # + swoosh whip thunk boom paper tear key ratchet bell register pop2 riser down flood boing

def _write(path, sig, peak=0.92):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(sig, -1, 1) * 32767 * peak).astype(np.int16).tobytes())

def mix_audio(ep, path):
    """writes the final mix to `path`, plus stems next to it: <ep>_voice.wav and <ep>_music_sfx.wav"""
    N = int((ep.END + 0.5) * SR); voice = np.zeros(N); fx = np.zeros(N)
    def add(buf, sig, t, g=1.0):
        i = int(t * SR); n = min(len(sig), N - i)
        if n > 0 and i >= 0: buf[i:i + n] += g * sig[:n]
    for b in ep.beats:
        if b.wav:
            with wave.open(str(b.wav), 'rb') as w:
                sig = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            add(voice, sig, b.start)
        for frac, kind, g in b.fx:
            add(fx, SFX[kind](), b.start + frac * max(0.2, b.vend - b.start), g)
        if b.trans: add(fx, SFX[M.TR_SOUND[b.tr]](), b.trans.t0, 0.8)   # the sound of the move
        else: add(fx, SFX['whoosh']() * 0.25, b.start, 1.0)         # soft swish on every cut
        if b.card:
            add(fx, SFX['thud'](), b.start, 0.8)
            span = max(0.3, b.vend - b.start) * 0.85
            for q in np.arange(0, span, 0.07): add(fx, SFX['tick'](), b.start + q, 0.7)
    bed = E.music_bed(N / SR, mood=ep.mood, seed=ep.seed, bpm=ep.bpm)[:N]
    bed = bed / max(1e-9, np.abs(bed).max())
    vpk = max(1e-9, np.abs(voice).max())
    vo = voice / vpk * 0.9
    m_ = SR // 50; e_ = (np.abs(vo[:N // m_ * m_]).reshape(-1, m_).max(1) > .04).astype(float)      # music steps back under the voice
    e_ = np.repeat(np.convolve(e_, np.ones(14) / 14, 'same'), m_); e_ = np.concatenate([e_, np.full(N - len(e_), e_[-1])])
    gain = 1.35 - getattr(ep, 'duck', 0.55) * e_
    for b in ep.beats:                                              # and drops out completely for the black card
        if b.card: q_ = np.arange(N) / SR; gain *= 1 - np.clip(np.minimum((q_ - b.start + .05) / .05, (b.end - q_) / .3), 0, 1)
    bed = bed * gain
    back_ = fx * 0.9 + bed * 0.16
    mix = np.tanh((vo + back_) * 1.1) / np.tanh(1.1)
    _write(path, mix)
    nm = safe_name(ep.title)
    _write(ep.out / f'{nm} - voice.wav', vo)
    _write(ep.out / f'{nm} - music and sfx.wav', np.tanh(back_ * 1.1) / np.tanh(1.1))
    return vpk

def _ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s_, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s_:02d},{ms:03d}'

def write_srt(ep, path):
    """subtitle file for platforms that take uploaded captions (YouTube, Facebook, LinkedIn)"""
    out, n = [], 1
    for b in ep.beats:
        if not b.cap: continue
        out.append(f'{n}\n{_ts(b.start)} --> {_ts(max(b.vend, b.start + 0.8))}\n{b.cap}\n'); n += 1
    Path(path).write_text('\n'.join(out), encoding='utf-8')

# =====================================================================================
#  Render (parallel segments as separate processes - works on Windows too)
# =====================================================================================
def render_range(ep, t0, t1, out_path):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                          '-crf', '19', '-pix_fmt', 'yuv420p', str(out_path)], stdin=subprocess.PIPE)
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    for i in range(f0, f1):
        p.stdin.write(bytes(frame(ep, i / FPS).get_data()))
        if (i - f0) % 150 == 0: print(f'  [{ep.name}] frame {i}/{f1}', flush=True)
    p.stdin.close(); p.wait()

def render_parallel(ep, script):
    """15-second parts, a few at a time. Parts that are finished are kept, so after a crash, a flat battery or Ctrl+C
    the same command continues where it stopped. Editing any .py file or voice line starts the parts again."""
    ep.out.mkdir(parents=True, exist_ok=True)
    watch = sorted(glob.glob(str(ROOT / '*.py'))) + sorted({str(b.wav) for b in ep.beats if b.wav})
    return Path(M.render_parts(str(script), ep.END, str(ep.out), str(ep.out / 'video_only.mp4'), watch=watch,
                               env=dict(os.environ), tag='caps' if CAPTIONS[0] else 'nocaps'))

# =====================================================================================
#  Stills, QA, thumbnail
# =====================================================================================
def stills(ep, frac=0.7, only=None):
    from PIL import Image
    d = ep.out / 'stills'; d.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, b in enumerate(ep.beats):
        if only is not None and i not in only: continue
        t = b.start + frac * (b.end - b.start)
        p = d / f'b{i:02d}.png'; frame(ep, t).write_to_png(str(p)); paths.append((i, p))
    # contact sheets of 12 (3 x 4), small thumbs with beat number
    for s in range(0, len(paths), 12):
        grp = paths[s:s + 12]
        tw, th = 270, 480
        sheet = Image.new('RGB', (tw * 6, th * 2), (30, 30, 30))
        for j, (i, p) in enumerate(grp):
            im = Image.open(p).convert('RGB').resize((tw, th))
            sheet.paste(im, ((j % 6) * tw, (j // 6) * th))
        sheet.save(d / f'sheet_{s // 12:02d}.png')
    if only is None:                                     # every transition too: start, middle, end of the move
        mv = [b for b in ep.beats if b.trans]
        for s in range(0, len(mv), 4):
            sheet = Image.new('RGB', (270 * 6, 480 * 2), (30, 30, 30))
            for j, b in enumerate(mv[s:s + 4]):
                for q, fr_ in enumerate((.25, .5, .78)):
                    p = d / 'move.png'; frame(ep, lerp(b.trans.t0, b.trans.t1, fr_)).write_to_png(str(p)); n_ = j * 3 + q
                    sheet.paste(Image.open(p).convert('RGB').resize((270, 480)), ((n_ % 6) * 270, (n_ // 6) * 480)); p.unlink()
            sheet.save(d / f'moves_{s // 4:02d}.png')
    print(f'stills -> {d}')

def qa(ep):
    global REC
    flagged = 0
    keep = {'text', 'tag', 'stamp', 'caption', 'face', 'label', 'card'}
    for i, b in enumerate(ep.beats):
        hits = set(); frame(ep, b.start)                # first picture of the beat: finds zero-scale crashes before the render does
        for frac in (0.3, 0.65, 0.98):
            REC = []
            frame(ep, b.start + frac * (b.end - b.start), fx=False)
            boxes = [r for r in REC if r[0] in keep]
            for a in range(len(boxes)):
                for d in range(a + 1, len(boxes)):
                    A, Bx = boxes[a], boxes[d]
                    if A[0] == Bx[0] == 'face': continue
                    ix = min(A[3], Bx[3]) - max(A[1], Bx[1]); iy = min(A[4], Bx[4]) - max(A[2], Bx[2])
                    if ix <= 0 or iy <= 0: continue
                    sa = (A[3] - A[1]) * (A[4] - A[2]); sb = (Bx[3] - Bx[1]) * (Bx[4] - Bx[2])
                    if ix * iy > 0.06 * min(sa, sb): hits.add((A[0], Bx[0], frac))
        REC = None
        if hits:
            flagged += 1
            print(f'  beat {i:02d} "{b.cap[:40]}": ' + ', '.join(f'{a}/{d}@{f}' for a, d, f in sorted(hits)))
    print(f'beats with overlaps: {flagged}')

def safe_name(title):
    """video title -> file name: letters, digits, spaces and . _ - only (works on every OS and app)"""
    t = title.replace('%', ' Percent').replace('&', 'and').replace('$', '').replace(':', ' -')
    t = ''.join(ch for ch in t if ch.isalnum() or ch in ' ._-')
    return ' '.join(t.split()).strip(' .-') or 'video'

def thumb_path(ep): return ep.out / f'{safe_name(ep.title)} - thumbnail.png'

def thumb(ep):
    if not ep.thumb:
        raise SystemExit(f'[{ep.name}] RULE: every video needs a thumbnail - define cover(c) and pass thumb=cover')
    ep.out.mkdir(parents=True, exist_ok=True)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    E.TNOW = 1.3; E.CAM[:] = [540, 960, 1.0, 0, 0]; ACTED[0] = getattr(ep, 'acted', False)
    ep.thumb(c)
    surf.write_to_png(str(thumb_path(ep)))
    print(f'thumbnail -> {thumb_path(ep)}')

# =====================================================================================
#  CLI
# =====================================================================================
def check_voices(ep):
    """speak one short line with every voice the episode uses; tells you exactly what is wrong"""
    ok = True
    try:
        import edge_tts  # noqa
    except ImportError:
        print('edge-tts is not installed in this Python. Run:  pip install edge-tts'); return False
    if not shutil.which('ffmpeg'):
        print('ffmpeg is not on PATH. Install it and reopen the terminal.'); return False
    for key, v in ep.voices.items():
        p = synth(ep, f'Voice check for {key}.', v, '+0%')
        print(f'  {key:8s} {v:34s} {"OK" if p else "FAILED"}')
        ok = ok and bool(p)
    if not ok:
        print('\nVoice check failed:\n  ' + '\n  '.join(TTS_ERRORS[-3:]))
        print('Usual fixes: check your internet connection, then  pip install -U edge-tts')
    return ok

def main(ep, script):
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if '--no-captions' in sys.argv: CAPTIONS[0] = False
    if cmd == 'segment':
        if os.environ.get('CDV_NO_CAPTIONS'): CAPTIONS[0] = False
        build_timeline(ep, allow_net=False)
        a, b_, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        render_range(ep, a / FPS, b_ / FPS, out); return
    if cmd == 'partx':                                    # one part of the resumable render (called by motion.render_parts)
        if os.environ.get('CDV_NO_CAPTIONS'): CAPTIONS[0] = False
        build_timeline(ep, allow_net=False); render_range(ep, float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]); return
    if cmd == 'check':
        check_voices(ep); return
    online = cmd in ('tts', 'all', 'render')
    end = build_timeline(ep, allow_net=online and '--no-tts' not in sys.argv)
    print(f'[{ep.name}] {len(ep.beats)} beats, {end:.1f} s')
    missing = [b for b in ep.beats if b.say and not b.wav]
    if online and missing and '--silent' not in sys.argv:
        print(f'\nSTOPPED: {len(missing)} of {len(ep.beats)} voice lines could not be made, '
              f'so the video would be silent.')
        if TTS_ERRORS: print('Reason: ' + TTS_ERRORS[0])
        print('Fix: check your internet, run  pip install -U edge-tts  then  python '
              f'{Path(script).name} check\n(or add --silent to render without a voice)')
        sys.exit(1)
    if cmd == 'tts': print('all voice lines ready'); return
    if cmd == 'stills':
        only = None
        if len(sys.argv) > 2 and sys.argv[2].isdigit(): only = {int(x) for x in sys.argv[2:] if x.isdigit()}
        stills(ep, only=only); return
    if cmd == 'qa': qa(ep); return
    if cmd == 'thumb': thumb(ep); return
    if cmd in ('render', 'all'):
        ep.out.mkdir(parents=True, exist_ok=True)
        thumb(ep)                                        # rule: thumbnail first, fails early if missing
        tagname = '_nocaps' if not CAPTIONS[0] else ''
        if not CAPTIONS[0]:                              # segment workers must know too
            os.environ['CDV_NO_CAPTIONS'] = '1'
        vid = render_parallel(ep, script)
        nm = safe_name(ep.title)
        aud = ep.out / f'{nm} - mix.wav'; mix_audio(ep, aud)
        final = ep.out / f'{nm}{" - no captions" if tagname else ""}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(vid), '-i', str(aud), '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(final)], check=True)
        vid.unlink(missing_ok=True)
        write_srt(ep, ep.out / f'{nm}.srt')
        thumb(ep)
        print(f'DONE -> {final}')
        print(f'  also: "{nm} - voice.wav", "{nm} - music and sfx.wav", "{nm} - mix.wav", "{nm}.srt", "{nm} - thumbnail.png"')
