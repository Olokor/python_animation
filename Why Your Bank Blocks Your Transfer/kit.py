"""kit.py - joins words, pages, people, voices and sound for "Why Your Bank Blocks Your Transfer"."""
import os, sys, glob, subprocess, re, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, script, pages as PG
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
        stamp = out + '.src'; h = hashlib.md5(self.TTS[i].encode()).hexdigest()[:10]; src = ('rec:%s:%d' % (rec, os.path.getmtime(rec))) if rec else (('local:%s:%s' % (LOCAL[self.SPK[i]][0], h)) if local else 'edge:' + h)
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
MOOD = dict(happy='R06-FIT R00-01 R02-06 R03-04 R04-03 R04-05 R05-01 R06-02 R06-03 R07-02', worried='R00-02 R01-02 R02-05 R05-03 R05-04 R04-07 R07-03',
            shocked='R01-01 R04-04 R05-02 R06-06 R06-07 R02-04', angry='')
MOOD = {i: m for m, q in MOOD.items() for i in q.split()}
def wire(SH, LS, BK):
    """the teacher points at what she says, the robot goes to the board to write what he says"""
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
    for i, k, g in (('R00-02', 'buzz', .5), ('T01-02', 'buzz', .6), ('R02-04', 'ding', .7), ('T02-06', 'trombone', .45), ('R03-04', 'plink', .6), ('R03-05', 'chime', .8), ('R03-06', 'ding', .6),
                    ('R04-02', 'plink_hi', .6), ('R04-03', 'ding', .6), ('R04-04', 'buzz', .5), ('R04-05', 'chime', .6), ('R05-02', 'groan', .4), ('R06-03', 'chime', .8), ('R06-06', 'trombone', .5), ('R06-07', 'buzz', .5)):
        if i in T: sfx(T[i][0] + .55 * (T[i][1] - T[i][0]), k, g)
    for i in ('R02-06', 'R04-07', 'R06-02', 'R07-02', 'T07-07'):
        if i in T: sfx(T[i][1] + .08, 'rimshot', .5)
    for i in ('R03-05', 'R06-03'):
        if i in T: LS.high_five(T[i][1] + .05); sfx(T[i][1] + .05, 'clap', .9)
def mood(T, tg):
    k = {}
    for i, m in MOOD.items():
        if i in T and T[i][0] - .2 <= tg <= T[i][1] + .4: k['mood'] = m; k['squash'] = M.wobble(tg - T[i][0], .1) if m == 'shocked' else 0
    return k
