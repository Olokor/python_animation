"""kit.py - joins words, your recorded voice, story scenes, notebook, chalkboard and sound."""
import os, sys, glob, subprocess, re, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, script, pages as PG, stage as ST, place, play
# Edge TTS voices (used on DEV_O's laptop for any line that has no recording yet)
VOICES = {'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'), 'TEACHER': ('en-US-AndrewNeural', '-4%', '+0Hz')}       # male teacher (DEV_O)
# Offline voices (Kokoro), used when CA_LOCAL_TTS=1: for previews made without internet
LOCAL = {'MODEL': ('bm_george', 0.95), 'TEACHER': ('am_michael', 1.0)}
VOICE_DIR = os.path.join(HERE, 'voice')            # DEV_O's recordings: voice/T03-05.m4a (wav, m4a, mp3 all fine)
TRIM = 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse'
def recording(i):
    for ext in ('wav', 'm4a', 'mp3', 'aac', 'ogg', 'flac'):
        p = os.path.join(VOICE_DIR, i + '.' + ext)
        if os.path.exists(p): return p
    return None
_kok = None
def kokoro(txt, voice, speed, out):
    global _kok
    if _kok is None:
        from kokoro_onnx import Kokoro
        md = os.environ.get('KOKORO_DIR', os.path.join(HERE, 'tts_models')); _kok = Kokoro(os.path.join(md, 'kokoro-v1.0.int8.onnx'), os.path.join(md, 'voices-v1.0.bin'))
    import soundfile as sf
    s, sr = _kok.create(txt, voice=voice, speed=speed, lang='en-us' if voice[0] == 'a' else 'en-gb'); sf.write(out + '.wav', s, sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out + '.wav', '-af', TRIM, '-ar', '44100', '-b:a', '160k', out], check=True); os.remove(out + '.wav')
_edge_voice = Show.make_voice
def make_voice(self):
    """1. your recording in voice/ if there is one  2. offline voice if CA_LOCAL_TTS=1  3. Edge TTS"""
    os.makedirs(self.aud, exist_ok=True); local = os.environ.get('CA_LOCAL_TTS') == '1'; need_edge = False
    for i in self.voiced():
        out = self.mp3(i); rec = recording(i)
        stamp = out + '.src'; h = hashlib.md5(self.TTS[i].encode()).hexdigest()[:10]; src = ('rec:%s:%d' % (os.path.basename(rec), os.path.getsize(rec))) if rec else (('local:%s:%s' % (LOCAL[self.SPK[i]][0], h)) if local else 'edge:' + h)
        if os.path.exists(out) and os.path.getsize(out) > 0 and os.path.exists(stamp) and open(stamp).read() == src: continue
        if os.path.exists(out): os.remove(out)
        if rec: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', rec, '-ac', '1', '-af', 'highpass=f=80,' + TRIM, '-ar', '44100', '-b:a', '160k', out], check=True); print('your voice', i)
        elif local: v, sp = LOCAL[self.SPK[i]]; kokoro(self.TTS[i], v, sp, out); print('preview voice', i, flush=True)
        else: need_edge = True; continue
        open(stamp, 'w').write(src)
    if need_edge:
        _edge_voice(self)
        for i in self.voiced():
            if not os.path.exists(self.mp3(i) + '.src'): open(self.mp3(i) + '.src', 'w').write('edge:' + hashlib.md5(self.TTS[i].encode()).hexdigest()[:10])
Show.make_voice = make_voice
# the length and loudness of every voice file are measured once and kept (voices.pkl): the video then starts in seconds, not minutes
import pickle, toolkit as _TK
_VP = os.path.join(HERE, 'out', 'voices.pkl'); _VC = pickle.load(open(_VP, 'rb')) if os.path.exists(_VP) else {}; _VN = [0]
_probe, _env = Show.probe, _TK.SND.audio_envelope
def _kept(kind, f):
    def g(p, *a, **k):
        q = (kind, os.path.basename(p), os.path.getsize(p), int(os.path.getmtime(p)))
        if q not in _VC: _VC[q] = f(p, *a, **k); _VN[0] += 1
        return _VC[q]
    return g
Show.probe = staticmethod(_kept('len', _probe)); _TK.SND.audio_envelope = _kept('env', _env)
def keep_voices():
    if _VN[0]: tmp = '%s.%d' % (_VP, os.getpid()); pickle.dump(_VC, open(tmp, 'wb')); os.replace(tmp, _VP); _VN[0] = 0
# board cues follow your real words: voice/words.json has the time of every word you said in each clip
_WJ = os.path.join(VOICE_DIR, 'words.json'); REC_WORDS = json.load(open(_WJ)) if os.path.exists(_WJ) else {}
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
_plain_at = Show.at
def word_at(self, i, word=None, frac=0.0):
    rw = REC_WORDS.get(i)
    if not word or not rw or not recording(i) or not getattr(self, 'AUDIO', False): return _plain_at(self, i, word, frac)
    txt = self.TTS[i]; k = txt.lower().find(word.lower())
    if k < 0: raise ValueError('word %r not in line %s' % (word, i))
    guess = round(len(txt[:k].split()) / max(1, len(txt.split())) * len(rw)); first = _norm(word.split()[0])
    near = [j for j in range(max(0, guess - 6), min(len(rw), guess + 7)) if rw[j][0] == first or (len(first) > 3 and rw[j][0].startswith(first[:4]))]
    j = min(near, key=lambda j: abs(j - guess)) if near else min(guess, len(rw) - 1)
    return min(self.T[i][1], self.T[i][0] + max(0.0, rw[j][1] - 0.08))
Show.at = word_at
MOOD = {i: m for m, q in play.MOOD.items() for i in q.split()}
def mood(T, tg):
    k = {}
    for i, m in MOOD.items():
        if i in T and T[i][0] - .2 <= tg <= T[i][1] + .4: k['mood'] = m; k['squash'] = M.wobble(tg - T[i][0], .1) if m == 'shocked' else 0
    return k
def wire(SH, LS, BK, lesson=True):
    """the teacher points at what she says, the robot writes what he says, and every action has its sound"""
    T, sfx = SH.T, SH.sfx; by = {}; order = [l[0] for l in SH.L]; run = []
    for p in BK.P:
        for it in p[2]: by.setdefault(it[7], []).append(it)
    for i in order + [None]:
        if i in by and SH.SPK[i] == 'MODEL': run.append(i)
        elif run: n = by[run[-1]][-1]; LS.robot_board(T[run[0]][0] - .4, T[run[-1]][1] + .25, (n[2], n[3] - 15)); run = []
        if i in by and SH.SPK[i] == 'TEACHER': [LS.points.append((t, T[i][1] + .2, (x, y - 15))) for t, _, x, y, _, col, _, _ in sorted(by[i], key=lambda q: q[0]) if col != PG.GREY]
    last = -9
    for t in sorted(it[0] for q in by.values() for it in q):
        if t - last > .35: sfx(t, 'chalk', .45); last = t
    for q in play.SOUND.split():                                       # line:sound:loudness[:cue word with _ for space]   no cue = in the middle of the line
        i, k, g, *w = q.split(':')
        if i in T: w = w[0].replace('_', ' ') if w else None; sfx((SH.at(i, w) if w and w in SH.TTS[i].lower() else T[i][0] + .55 * (T[i][1] - T[i][0])), k, float(g))
    for i in play.RIM.split():
        if i in T: sfx(T[i][1] + .08, 'rimshot', .5)
    for i in play.FIVE.split():
        if i in T and i in BK.ids: LS.high_five(T[i][1] + .05); sfx(T[i][1] + .05, 'clap', .9)
def stage_sound(SH, data, ids):
    for i in ids:
        for k, (txt, w, col) in enumerate(data.get(i, {}).get('pl', [])): SH.sfx(SH.at(i, w) if w and w.lower() in SH.TTS[i].lower() else SH.T[i][0], 'pop2', .7)
def book(order, n=None): b = PG.Book(order, n); b.ids = set(order); return b
# ------------------------------------------------------------------ the lesson
def make_video(file, title, label, nbname, seed):
    import cells, notebook as NBK
    OUT = os.path.join(HERE, 'out'); short = 'HR Project'      # short file names: Windows stops at 259 letters in a path
    os.makedirs(OUT, exist_ok=True); L = script.lines(); SH = Show(OUT, L, VOICES, short + '.mp4', part_label=label); keep_voices(); SH.first_chapter = script.TEXT.strip().split('\n')[0][2:]; T = SH.T; LS = Lesson(SH); PG.bind(SH); order = [l[0] for l in L]
    parts = dict(script.PARTS); kd_ = 'board'
    for a_, b_ in zip([None] + order, order):                          # a part that runs through a chapter card starts again after the card
        if SH.SPK[b_] == 'CARD': continue
        kd_ = parts.get(b_, kd_)
        if a_ and SH.SPK[a_] == 'CARD': parts[b_] = kd_
    segs = ST.segments([i for i in order if SH.SPK[i] != 'CARD'], parts); board = [i for k, ids in segs if k == 'board' for i in ids]; BK = book(board); wire(SH, LS, BK)
    nb = NBK.Notebook(SH, LS, cells.CELLS, play.CELLPLAN, nbname, play.START); NBK.FACE.update(play.FACES.split()); NBK.HOT.update({k: [(v, SH.at(i, w) if w else T[i][0]) for v, i, w in q] for k, q in play.HOT.items()})
    m = lambda tg: mood(T, tg); note = NBK.scene(nb, m, SH, LS); _cam = LS.camera; far = set(play.CLOSE.split())
    def board_cam(a, b):
        K = []
        for k in _cam(a, b): i = next((i for i in order if abs(k[0] - T[i][0] + .08) < .01), None); K.append(k if i in far or SH.SPK.get(i) == 'NAR' else (k[0], 955, 500, .955))
        return K
    def lesson(c, t, tg): classroom2(c, tg, BK.draw, LS.people(tg, m(tg), {}), theme='day'); SH.fin(c, tg, .3)
    PLAN = []; first = {ids[0]: (k, ids) for k, ids in segs}
    for i in order:
        if SH.SPK[i] == 'CARD': PLAN.append((i, SH.card(i), 'card', None, None))
        elif i in first:
            k, ids = first[i]
            if k == 'stage': st = ST.Stage(SH, LS, place.world, play.STAGE, ids, getattr(place, 'LOOK', None), getattr(place, 'over', None)); stage_sound(SH, play.STAGE, ids); PLAN.append((i, (lambda c, t, tg, st=st: (st.draw(c, t, tg), SH.fin(c, tg, .3))), 'S' + i, play.AMB, st.camera))
            elif k == 'note': PLAN.append((i, note, 'N' + i, 'room', NBK.camera(SH)))
            else: PLAN.append((i, lesson, 'B' + i, 'room', board_cam))
    SC = build_scenes(SH, PLAN); names = [p[2] for p in PLAN]; last = None
    for j in range(1, len(PLAN)):                                      # a move between places; hard cuts after chapter cards
        a, b = names[j - 1], names[j]
        if 'card' in (a, b): continue
        kd = ('portal_in' if a[0] == 'B' and b[0] == 'S' else 'portal_out' if a[0] == 'S' and b[0] == 'B' else 'push' if b[0] == 'N' else 'whip' if a[0] == 'S' else 'push'); kw = dict(board=True, dur=.8) if kd[:3] == 'por' else dict(dir={'N': 'left', 'B': 'right'}.get(b[0], 'up')); last == kd == 'whip' or SH.trans(b, kd, **kw); last = kd
    E.SHAKES[:] = [(SH.at(i, w) if w else T[i][0], g) for i, w, g in play.SHAKE]
    def stills(): return [T[i][1] - .05 if sp != 'CARD' else T[i][0] + 1.2 for i, sp, *_ in L]
    def main():
        cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
        if cmd in ('thumb', 'all', 'render'): place.thumb(os.path.join(OUT, short + ' - thumbnail.png'))
        if cmd != 'thumb': sys.argv = [sys.argv[0], cmd] + sys.argv[2:]; SH.main(os.path.abspath(file), SC, stills, dict(mood='warm', seed=seed, bpm=96))
    return dict(SH=SH, SC=SC, main=main, stills=stills, BK=BK, NB=nb)
