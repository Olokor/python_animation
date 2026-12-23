"""
toolkit.py - reusable pieces for cartoon explainer videos (The Code Artist style).

Show       : script lines -> timeline, Edge TTS voices, real lip sync, captions, render + mix driver
robot()    : the Model mascot (equaliser mouth driven by voice loudness)
teacher()  : the teacher (person() with lip sync)
Plot/axes/points/decision_map/code_panel/chalk : board teaching tools
classroom(): the shared classroom set with the chalkboard
"""
import os, sys, re, platform, subprocess, asyncio
import numpy as np
import engine as E
from engine import *
import sound as SND
import motion as M                                       # transitions, 3D, acted characters, springs (see SKILL.md section 10)

MONO = 'Consolas' if platform.system() == 'Windows' else 'DejaVu Sans Mono'
YEL = rgb('#f4d35e'); CYAN = rgb('#9ad1d4'); RED = rgb('#ff8a7a'); CH = (0.95, 0.95, 0.9)
RIPE = rgb('#f2a03a'); UNRIPE = rgb('#5aa9e6'); GREENB = rgb('#1f3a2c')


def appear(tg, t0, d=0.45): return ease((tg - t0) / d)


def mix(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))


def chalk(c, s, x, y, size=52, a=1.0, col=CH, align='c', maxw=None):
    if a <= 0: return
    text(c, s, x, y, size, col, font='Patrick Hand', bold=False, a=a, align=align, maxw=maxw)


# ------------------------------------------------------------------ the show: script, voices, timeline, lip sync
class Show:
    """
    lines: [(id, speaker, on_screen_text, tts_text_or_None, gap_after)]; speaker 'CARD' = chapter title card.
    voices: {speaker: (edge_voice, rate, pitch)}
    """
    def __init__(self, here, lines, voices, out_name, card_len=1.6, part_label=''):
        self.here, self.L, self.voices, self.out = here, lines, voices, os.path.join(here, out_name)
        self.aud = os.path.join(here, 'audio'); self.part_label = part_label
        self.DISP = {i: d for i, _, d, _, _ in lines}
        self.TTS = {i: (t or d) for i, _, d, t, _ in lines}
        self.SPK = {i: s for i, s, _, _, _ in lines}
        self.AUDIO = all(os.path.exists(self.mp3(i)) and os.path.getsize(self.mp3(i)) > 0 for i in self.voiced())
        self.T, self.ENV = {}, {}
        t = 0.4
        for i, s, d, tt, gap in lines:
            if s == 'CARD': dur = card_len
            else:
                dur = self.probe(self.mp3(i)) if self.AUDIO else len(self.TTS[i].split()) / 2.6 + 0.25
                self.ENV[i] = SND.audio_envelope(self.mp3(i)) if self.AUDIO else SND.text_envelope(self.TTS[i], dur)
            self.T[i] = (t, t + dur); t += dur + gap
        self.END = t
        self.SFX, self.AMBI = [], []
        self.TR, self.SC = [], []                        # transitions, scenes (filled by build_scenes)
        self.glide = 0.55                                # seconds a board-to-board camera move takes; 0 = hard cuts as before
        self.acted = False                               # teacher drawn with elbows, brows and weight; False = the old drawing

    def mp3(self, i): return os.path.join(self.aud, i + '.mp3')
    def voiced(self): return [i for i, s, *_ in self.L if s != 'CARD']

    @staticmethod
    def probe(path):
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                           capture_output=True, text=True)
        return float(r.stdout.strip())

    def at(self, i, word=None, frac=0.0):
        s, e = self.T[i]
        if word:
            k = self.TTS[i].lower().find(word.lower())
            if k < 0: raise ValueError('word %r not in line %s' % (word, i))
            frac = k / len(self.TTS[i])
        return s + (e - s) * frac

    def talk(self, spk, tg):
        for i, s, *_ in self.L:
            if s == spk and self.T[i][0] <= tg <= self.T[i][1]:
                return SND.mouth_from_env(self.ENV[i], tg - self.T[i][0])
        return 0.0

    def speaking(self, spk, tg): return any(s == spk and self.T[i][0] <= tg <= self.T[i][1] for i, s, *_ in self.L)

    def sfx(self, t, kind, g=1.0): self.SFX.append((t, kind, g))

    def trans(self, scene_name, kind, board=False, sound=True, **kw):
        """Animated transition INTO the scene called scene_name in the PLAN (call after build_scenes).
        SH.trans('hill', 'portal_in', board=True)     dive through the chalkboard into the scene
        SH.trans('lesson2', 'portal_out', board=True) the scene shrinks and becomes a picture on the chalkboard
        kinds: push whip flip flood portal_in portal_out match carry tear iris (motion.Trans)"""
        j = next(k for k, s in enumerate(self.SC) if s.name == scene_name)
        if j == 0: raise ValueError('no scene before ' + scene_name)
        if board and 'rect' not in kw:
            s = self.SC[j - 1] if kind == 'portal_in' else self.SC[j]
            sh = s.shots[-1][3] if kind == 'portal_in' else s.shots[0][2]
            bx = (62, 272, 1018, 1108) if H > W else (132, 122, 1268, 678)
            x0, y0 = M.to_screen(bx[0], bx[1], sh); x1, y1 = M.to_screen(bx[2], bx[3], sh); kw['rect'] = (x0, y0, x1 - x0, y1 - y0)
        tr = M.Trans(kind, self.SC[j].start, **kw); self.TR.append(tr); M.CAPTION = self.caption; self.SC[j].enter = 'cut'
        if sound: self.sfx(tr.t0, M.TR_SOUND[kind], 0.8)
        return tr

    # -- subtitles: always on. Burned into wide videos (SH.captions = False turns that off) and always saved as .srt
    def cues(self):
        """every line cut into short subtitles of at most two rows: [(start, end, speaker, [rows])]"""
        if getattr(self, '_cues', None): return self._cues
        out = []
        for i, s, d, _, _ in self.L:
            if s == 'CARD': continue
            t0, t1 = self.T[i]; parts = []
            def halve(q):                                                        # a long sentence is cut near the middle, at a comma if there is one
                if len(q) <= 84: parts.append(q); return
                w = q.split(); score = lambda j: abs(len(' '.join(w[:j])) - len(q) / 2) - (22 if w[j - 1][-1] in ',:;' else 0); j = min(range(1, len(w)), key=score); halve(' '.join(w[:j])); halve(' '.join(w[j:]))
            for q in re.split(r'(?<=[.?!]) ', d): halve(q)
            blocks = []
            for q in parts:                                                      # short neighbours share one subtitle
                if blocks and len(blocks[-1]) + 1 + len(q) <= 72 and (len(q) < 34 or len(blocks[-1]) < 34): blocks[-1] += ' ' + q
                else: blocks.append(q)
            tot = sum(len(q) + 4 for q in blocks); at_ = t0
            for k, q in enumerate(blocks):
                e = at_ + (t1 - t0) * (len(q) + 4) / tot; rows = [q]
                if len(q) > 44:
                    w = q.split(); m = min(range(1, len(w)), key=lambda j: abs(len(' '.join(w[:j])) - len(' '.join(w[j:])))); rows = [' '.join(w[:m]), ' '.join(w[m:])]
                out.append((at_, e + (0.25 if k == len(blocks) - 1 else 0), s, rows)); at_ = e
        self._cues = out; return out

    def caption(self, c, tg):
        if not getattr(self, 'captions', True) or H > W: return                      # shorts draw their own word-by-word captions
        for t0, t1, s, rows in self.cues():
            if t0 <= tg < t1:
                c.save(); screen(c); z = 50; lh = 58; w = max(text_width(c, r, z, 'Patrick Hand') for r in rows) + 56; h = lh * len(rows) + 22; y = H - 26 - h
                c.new_path(); rr(c, W / 2 - w / 2, y, w, h, 16); c.set_source_rgba(0.04, 0.04, 0.06, 0.78); c.fill()
                for k, r in enumerate(rows): E.text(c, r, W / 2, y + 52 + k * lh, z, {'TEACHER': YEL, 'MODEL': (0.62, 0.92, 1.0)}.get(s, (1, 1, 1)), font='Patrick Hand', bold=False)
                c.restore(); return

    def fin(self, c, tg, v=0.7):
        screen(c); vignette(c, v)
        if not any(tr.t0 <= tg < tr.t1 for tr in self.TR): self.caption(c, tg)       # during a transition motion.py draws it once, on top of both scenes

    def fade_label(self, c, s, t0, hold=2.8):
        lower_label(c, s, ease((E.TNOW - t0) / 0.5) * (1 - smooth((E.TNOW - t0 - hold) / 0.4)))

    def card(self, cid):
        def draw(c, t, tg):
            title_card(c, tg, self.DISP[cid], self.T[cid][0])
            k = ease((tg - self.T[cid][0] - 0.2) / 0.5)
            if k > 0 and self.part_label: text(c, self.part_label, W / 2, H / 2 - 110, 46, YEL, a=k)
        return draw

    # -- voices
    async def _save(self, txt, voice, path):
        import edge_tts
        name, rate, pitch = (tuple(voice) + ('+0%', '+0Hz'))[:3]
        await edge_tts.Communicate(txt, name, rate=rate, pitch=pitch).save(path)

    def make_voice(self):
        os.makedirs(self.aud, exist_ok=True)

        async def go():
            for i in self.voiced():
                if os.path.exists(self.mp3(i)) and os.path.getsize(self.mp3(i)) > 0:
                    print('skip', i); continue
                for attempt in range(3):
                    try:
                        await self._save(self.TTS[i], self.voices[self.SPK[i]], self.mp3(i)); print('voice', i); break
                    except Exception as ex:
                        print('retry', i, ex)
                        if os.path.exists(self.mp3(i)): os.remove(self.mp3(i))
                else:
                    raise SystemExit('Could not make audio for %s' % i)
        asyncio.run(go())

    def audition(self, speaker, candidates):
        """python video.py audition -> writes ./audition/<voice>.mp3 of that speaker's first lines, to pick a voice."""
        d = os.path.join(self.here, 'audition'); os.makedirs(d, exist_ok=True)
        txt = ' '.join(self.TTS[i] for i in self.voiced() if self.SPK[i] == speaker)[:260]

        async def go():
            for v in candidates:
                p = os.path.join(d, '%s_%s_%s.mp3' % (v[0], v[1].replace('%', 'pct'), v[2]))
                await self._save(txt, v, p); print('wrote', p)
        asyncio.run(go())

    # -- render + sound
    def build_audio(self, mood='warm', seed=0, bpm=90, bed_volume=0.35, music_gain=0.45):
        bed = os.path.join(self.here, 'bed.wav')
        SND.build_soundtrack(self.END, self.SFX, self.AMBI, bed, mood=mood, seed=seed, bpm=bpm, music_gain=music_gain)
        mixp = os.path.join(self.here, 'final_audio.wav')
        if self.AUDIO:
            # every voice line is levelled to the same loudness, then the music and ambience duck under speech
            # long films have hundreds of lines: voices are joined 25 at a time (Windows limits the length of one command)
            ids = self.voiced(); stems = []
            for b in range(0, len(ids), 25):
                part = ids[b:b + 25]; fl = []; stem = 'voices_%02d.wav' % (b // 25); cmd = ['ffmpeg', '-y', '-loglevel', 'error']; t0 = self.T[part[0]][0]
                for k, i in enumerate(part):
                    cmd += ['-i', os.path.join('audio', i + '.mp3')]; ms = int((self.T[i][0] - t0) * 1000)
                    fl.append('[%d:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo,adelay=%d|%d[v%d]' % (k, ms, ms, k))
                fl.append(''.join('[v%d]' % k for k in range(len(part))) + 'amix=inputs=%d:normalize=0[out]' % len(part))
                subprocess.run(cmd + ['-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '44100', stem], check=True, cwd=self.here); stems.append((stem, int(t0 * 1000)))
            fl = ['[%d:a]adelay=%d|%d[s%d]' % (k + 1, ms, ms, k) for k, (_, ms) in enumerate(stems)]
            fl.append(''.join('[s%d]' % k for k in range(len(stems))) + 'amix=inputs=%d:normalize=0,asplit=2[vox][key]' % len(stems))
            fl.append('[0:a]volume=%.2f[bedv]' % bed_volume)
            fl.append('[bedv][key]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[duck]')
            fl.append('[vox][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]')
            cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', 'bed.wav']
            for st, _ in stems: cmd += ['-i', st]
            cmd += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '44100', mixp]
            subprocess.run(cmd, check=True, cwd=self.here)
            for st, _ in stems: os.remove(os.path.join(self.here, st))
        else:
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', bed, '-af', 'volume=0.9', mixp], check=True)
        vid = os.path.join(self.here, 'video_noaudio.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', mixp, '-c:v', 'copy', '-c:a', 'aac',
                        '-b:a', '192k', '-shortest', self.out], check=True)
        self.write_srt()
        print('done:', self.out, 'duration %.1fs' % self.END, '(voiced)' if self.AUDIO else '(preview, no voice)')

    def write_srt(self):
        """subtitles for YouTube (upload next to the video)"""
        def ts(t): return '%02d:%02d:%02d,%03d' % (int(t // 3600), int(t % 3600 // 60), int(t % 60), int((t % 1) * 1000))
        rows = []
        for t0, t1, s, q in self.cues():
            who = '' if s == 'NAR' else ('Robot: ' if s == 'MODEL' else 'Teacher: ')
            rows.append('%d\n%s --> %s\n%s\n' % (len(rows) + 1, ts(t0), ts(t1 - 0.02), who + '\n'.join(q)))
        p = os.path.splitext(self.out)[0] + '.srt'
        with open(p, 'w', encoding='ascii', errors='replace') as f: f.write('\n'.join(rows))
        print('subtitles:', p); self.write_chapters()

    # -- the YouTube timeline: one line per chapter card. YouTube wants 0:00 first, at least three, each 10 s or longer
    def chapters(self, first='Intro'):
        rows = [(0.0, first)] + [(self.T[i][0], d) for i, s, d, *_ in self.L if s == 'CARD']; rows = rows[1:] if len(rows) > 1 and rows[1][0] < 1 else rows; out = []
        for t, d in rows:
            if out and t - out[-1][0] < 10: continue
            out.append((t, d))
        if out: out[0] = (0.0, out[0][1])
        f = lambda t: '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if self.END >= 3600 else '%d:%02d' % (t // 60, t % 60)
        return [f(int(t)) + ' ' + d for t, d in out]

    def write_chapters(self):
        """<title> - timeline.txt, and <title> - description.txt when SH.description (with {timeline} in it) is set"""
        b = os.path.splitext(self.out)[0]; q = '\n'.join(self.chapters(getattr(self, 'first_chapter', 'Intro'))); note = '' if self.AUDIO else '\n(estimated times: run again after the voices are made)'
        with open(b + ' - timeline.txt', 'w', encoding='ascii', errors='replace') as f: f.write(q + note + '\n')
        if getattr(self, 'description', ''):
            with open(b + ' - description.txt', 'w', encoding='ascii', errors='replace') as f: f.write(self.description.replace('{timeline}', q + note) + '\n')
        print('youtube timeline:', b + ' - timeline.txt')

    def main(self, script_path, scenes, stills_times, audio_kw, audition_args=None):
        check_fonts()
        cmd = sys.argv[1] if len(sys.argv) > 1 else 'render'
        if cmd == 'voice': self.make_voice()
        elif cmd == 'audition': self.audition(*audition_args)
        elif cmd == 'stills':
            os.makedirs(os.path.join(self.here, 'stills'), exist_ok=True)
            M.stills_fx(scenes, self.END, stills_times(), self.TR, os.path.join(self.here, 'stills', 'still_{:07.2f}.png'))
            print('stills written, END %.1f' % self.END)
        elif cmd == 'chapters':
            print('\n'.join(self.chapters(getattr(self, 'first_chapter', 'Intro')))); self.write_srt()
        elif cmd == 'part':
            a, b, k = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
            E.render(scenes, self.END, os.path.join(self.here, 'part_%d.mp4' % k), a, b)
        elif cmd == 'partx': M.render_fx(scenes, self.END, sys.argv[4], self.TR, float(sys.argv[2]), float(sys.argv[3]))
        elif cmd == 'qa': M.qa_overlap(scenes, self.END, [s.start + (s.end - s.start) * q for s in scenes for q in np.linspace(.03, .97, max(4, int((s.end - s.start) / 4)))], self.TR)
        elif cmd == 'mix': self.build_audio(**audio_kw)
        elif cmd in ('render', 'all'):
            if cmd == 'all':
                self.make_voice()
                r = subprocess.run([sys.executable, script_path, 'render'] + sys.argv[2:]).returncode; sys.exit(r) if r else None; return
            here = os.path.dirname(os.path.abspath(script_path))         # finished parts are kept: stop and run again to continue
            watch = [os.path.join(here, f) for f in sorted(os.listdir(here)) if f.endswith('.py') and (f == os.path.basename(script_path) or not (f == 'video.py' or re.match(r'short\d', f)))]          # other videos in the folder do not matter
            M.render_parts(script_path, self.END, os.path.join(self.here, 'work'), os.path.join(self.here, 'video_noaudio.mp4'), part_s=20, watch=watch,
                           tag=str(self.AUDIO))
            self.build_audio(**audio_kw)


def shots(keys, end, drift=1.05, glide=0.0):
    """keys [(t, cx, cy, zoom)] -> shot list: hard cut at each key, slow push-in until the next.
    glide > 0: between two wide views (zoom under 1.3) the camera travels instead of cutting; close-ups still cut."""
    out = []
    for k, (t0, cx, cy, z) in enumerate(keys):
        t1 = keys[k + 1][0] if k + 1 < len(keys) else end
        p = out[-1][3] if out else None
        if p and glide and max(p[2], z) < 1.3 and t1 - t0 > glide + 0.3 and math.dist(p[:2], (cx, cy)) + 900 * abs(p[2] - z) > 25:
            out.append((t0, t0 + glide, p, (cx, cy, z), M.inout)); t0 += glide
        out.append((t0, t1, (cx, cy, z), (cx + 8, cy - 6, z * drift), smooth))
    return out


def build_scenes(show, plan):
    """plan: [(first_line_id, draw_fn, name, ambience_or_None, keys_fn_or_None)]"""
    starts = [(0.0 if k == 0 else (show.T[i][0] if show.SPK[i] == 'CARD' else show.T[i][0] - 0.3)) for k, (i, *_) in enumerate(plan)]
    sc = []
    for k, (i, fn, kind, amb, keyf) in enumerate(plan):
        a = starts[k]; b = starts[k + 1] if k + 1 < len(plan) else show.END
        keys = keyf(a, b) if keyf else [(a, 960, 540, 1.0)]
        keys = sorted([kk for kk in keys if a - 0.01 <= kk[0] < b], key=lambda kk: kk[0])
        if not keys or keys[0][0] > a + 0.01: keys = [(a,) + (keys[0][1:] if keys else (960, 540, 1.0))] + keys
        enter = 'fade' if kind != 'card' and k > 0 and plan[k - 1][2] == 'card' else 'cut'
        sc.append(Scene(kind, a, b, fn, shots(keys, b, 1.0 if kind == 'card' else 1.05, show.glide), enter=enter))
        if amb: show.AMBI.append((a, b, amb, 1.0))
        if kind == 'card': show.sfx(a, 'whoosh', 0.6)
    show.SC = sc
    return sc


# ------------------------------------------------------------------ characters
def robot(c, x, y, s=1.0, mouth=0.0, blink=False, armL=0.25, armR=-0.25, mood='neutral', flip=False, walk=0.0,
          body='#8fb8c9', shades=False, frozen=0.0, prop=None, squash=0.0, gaze=(0, 0), lid=0.0, lean=0.0):
    """The Model mascot. Mouth is an equaliser driven by real voice loudness. frozen 0..1 adds ice; shades = sunglasses."""
    c.save(); c.translate(x, y)
    if flip: c.scale(-1, 1)
    c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.25)
    shiver = math.sin(E.TNOW * 60) * 3 * frozen
    bob = abs(math.sin(E.TNOW * 2.3 + x * 0.01)) * 5 * (1 - frozen) + abs(math.sin(E.TNOW * 9)) * 10 * walk
    c.translate(shiver, -bob); c.rotate(lean); c.scale(1 + squash * 0.45, 1 - squash)          # squash: use M.wobble(tg - hit, .12)
    sw = math.sin(E.TNOW * 9) * 0.35 * walk
    for k, dx in enumerate((-22, 22)):
        fx = dx + (sw if k else -sw) * 50
        line(c, dx, -70, fx, -14, 16); line(c, dx, -70, fx, -14, 9, rgb('#5d7f8c'))
        rr(c, fx - 22, -20, 44, 20, 8); fs(c, rgb('#5d7f8c'), 4)
    hands = []
    for side, ang in ((-1, armL), (1, armR)):
        sx, sy = side * 58, -180
        ex, ey = sx + side * math.sin(ang) * 80, sy + math.cos(ang) * 80
        line(c, sx, sy, ex, ey, 15); line(c, sx, sy, ex, ey, 8, rgb('#5d7f8c'))
        c.arc(ex, ey, 12, 0, 2 * math.pi); fs(c, rgb(body), 4); hands.append((ex, ey))
    rr(c, -58, -215, 116, 150, 26); fs(c, rgb(body), 5)
    rr(c, -30, -185, 60, 40, 8); fs(c, rgb('#1b2b33'), 3)
    c.arc(0, -165, 8, 0, 2 * math.pi); fill(c, rgb('#ffcf5a') if math.sin(E.TNOW * 4) > 0 else rgb('#7a5c1a'))
    line(c, 0, -215, 0, -232, 12)
    hy = -300
    tilt = 0.04 * math.sin(E.TNOW * 1.4 + x * 0.01) * (1 - frozen) + (0.05 * math.sin(E.TNOW * 7) if mouth > 0.1 else 0)
    c.save(); c.translate(0, hy + 60); c.rotate(tilt); c.translate(0, -(hy + 60))
    line(c, 0, hy - 64, 0, hy - 104, 5)
    c.arc(0, hy - 108, 12, 0, 2 * math.pi); fs(c, rgb('#ff6b5a') if (E.TNOW * 1.5) % 1 < 0.6 else rgb('#7a2a22'), 4)
    rr(c, -86, hy - 66, 172, 136, 34); fs(c, rgb('#b9d6e2'), 5)
    rr(c, -66, hy - 48, 132, 100, 20); fill(c, rgb('#16252c'))
    eye = rgb('#7df9ff'); gx, gy = gaze[0] * 9, gaze[1] * 8
    for dx in (-28 + gx, 28 + gx):
        if blink: line(c, dx - 10, hy - 8, dx + 10, hy - 8, 6, eye)
        elif mood == 'happy':
            c.arc(dx, hy - 6, 11, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*eye); c.set_line_width(6); c.stroke()
        else:
            h = 32 if mood == 'shocked' else 24
            rr(c, dx - 9, hy + gy - 8 - h / 2 + h * 0.8 * lid, 18, max(4, h * (1 - 0.8 * lid)), 8 if lid < 0.4 else 2); fill(c, eye)
        if mood in ('worried', 'angry'):
            d = 5 if mood == 'worried' else -5
            line(c, dx - 14, hy - 34 + (d if dx < gx else -d), dx + 14, hy - 34 - (d if dx < gx else -d), 4, eye)
    if shades:
        for dx in (-30, 30): rr(c, dx - 26, hy - 26, 52, 32, 8); fill(c, (0.05, 0.05, 0.06))
        line(c, -6, hy - 14, 6, hy - 14, 5, (0.05, 0.05, 0.06))
    if mouth > 0.04 or mood == 'shocked':
        m = max(mouth, 0.7 if mood == 'shocked' else 0)
        for j, wgt in enumerate((0.55, 0.85, 1.0, 0.85, 0.55)):
            hh = 4 + 30 * m * wgt * (0.8 + 0.2 * math.sin(E.TNOW * 40 + j * 1.7))
            rr(c, -30 + j * 13, hy + 30 - hh / 2, 8, hh, 3); fill(c, eye)
    elif mood == 'happy':
        c.arc(0, hy + 22, 16, 0.15 * math.pi, 0.85 * math.pi); c.set_source_rgb(*eye); c.set_line_width(5); c.stroke()
    else:
        line(c, -18, hy + 30, 18, hy + 30, 5, eye)
    if frozen > 0:                                           # snow cap and icicles
        c.arc(0, hy - 66, 80 * frozen, math.pi, 2 * math.pi); fill(c, (0.97, 0.98, 1.0), 0.95)
        for k in range(6):
            xx = -70 + k * 28; ln = (18 + (k * 13) % 22) * frozen
            poly(c, [(xx - 7, hy + 70), (xx + 7, hy + 70), (xx, hy + 70 + ln)]); fill(c, (0.85, 0.93, 1.0), 0.9)
    c.restore()
    if prop: prop(c, *hands[1])
    c.restore()


def teacher_fn(show):
    def teacher(c, x, y, s=1.0, **kw):
        kw.setdefault('mouth', show.talk('TEACHER', E.TNOW)); kw.setdefault('blink', blinking(E.TNOW, 1.9))
        kw.setdefault('armR', 1.1 + 0.25 * math.sin(E.TNOW * 5) if show.speaking('TEACHER', E.TNOW) else 0.2)
        kw.setdefault('mood', 'happy' if not show.speaking('TEACHER', E.TNOW) else 'neutral')
        if not getattr(show, 'acted', False): [kw.pop(q, None) for q in ('lid', 'lean', 'gaze', 'squash', 'brow')]      # the classic drawing has no such joints
        (M.acted if getattr(show, 'acted', False) else person)(c, x, y, s, skin='#6b4430', shirt='#2e7d5b', pants='#2b2b33', hair='#1b120d', style='short', beard='stubble', glasses=False, **kw)
    return teacher


def model_fn(show):
    def model(c, x, y, s=1.0, **kw):
        kw.setdefault('mouth', show.talk('MODEL', E.TNOW)); kw.setdefault('blink', blinking(E.TNOW, 0.6))
        robot(c, x, y, s, **kw)
    return model


# ------------------------------------------------------------------ board tools
class Plot:
    def __init__(self, x0, y0, x1, y1, xr=(-1.7, 2.7), yr=(-1.45, 1.75)): self.b, self.xr, self.yr = (x0, y0, x1, y1), xr, yr
    def X(self, x): return self.b[0] + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.b[2] - self.b[0])
    def Y(self, y): return self.b[3] - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.b[3] - self.b[1])


def axes(c, P, a=1.0, xl='', yl=''):
    if a <= 0: return
    x0, y0, x1, y1 = P.b
    line(c, x0, y1, x0 + (x1 - x0) * a, y1, 4, CH); line(c, x0, y1, x0, y1 - (y1 - y0) * a, 4, CH)
    if xl: chalk(c, xl, x1 - 40, y1 + 44, 36, a)
    if yl: chalk(c, yl, x0 - 6, y0 - 14, 36, a, CH, 'l')


def dots(c, P, Xs, ys, tg, t0, dur=2.0, r=7, a=1.0, hollow=False):
    n = len(Xs)
    for k, (p, lab) in enumerate(zip(Xs, ys)):
        kk = clamp((tg - t0) * n / dur - k)
        if kk <= 0: continue
        col = RIPE if lab == 1 else UNRIPE
        c.arc(P.X(p[0]), P.Y(p[1]), r * (0.6 + 0.4 * back(kk)), 0, 2 * math.pi)
        if hollow: c.set_source_rgba(*col, a); c.set_line_width(3); c.stroke()
        else: fill(c, col, a)


def decision_map(c, P, g, k, a=0.32):
    """paint predictions (grid of probabilities) as coloured cells, sweeping left to right with k 0..1"""
    if k <= 0: return
    ny, nx = g.shape
    cw, chh = (P.b[2] - P.b[0]) / nx, (P.b[3] - P.b[1]) / ny
    cols = int(math.ceil(nx * clamp(k)))
    for j in range(ny):
        for i in range(cols):
            p = g[j, i]
            c.rectangle(P.b[0] + i * cw, P.b[1] + j * chh, cw + 0.6, chh + 0.6)
            fill(c, RIPE if p >= 0.5 else UNRIPE, a * (0.45 + 0.55 * abs(p - 0.5) * 2))


def star_pt(c, x, y, r, a=1.0):
    star(c, x, y, r, r * 0.45); fs(c, (1, 1, 1), 4, a)


PY_KW = set('from import for in def return print None True False and or not if else as range lambda'.split())


def code_panel(c, x, y, w, h, src, t0, t1, tg, size=30, out_lines=(), t_out=None, title='python', hl=()):
    """dark editor panel; src types in from t0 to t1; out_lines print at t_out. Long lines shrink to fit."""
    rr(c, x, y, w, h, 14); fs(c, rgb('#141821'), 5)
    rr(c, x, y, w, 46, 14); fill(c, rgb('#232a36'))
    for k, col in enumerate(('#ff5f56', '#ffbd2e', '#27c93f')): c.arc(x + 26 + k * 26, y + 23, 8, 0, 2 * math.pi); fill(c, rgb(col))
    text(c, title, x + w / 2, y + 32, 26, (0.7, 0.75, 0.8), font=MONO, bold=False)
    c.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    longest = max(src.split('\n'), key=len)
    c.set_font_size(size)
    if c.text_extents(longest).x_advance > w - 48: size = size * (w - 48) / c.text_extents(longest).x_advance
    c.set_font_size(size)
    nshow = int(len(src) * clamp((tg - t0) / max(0.01, t1 - t0)))
    lh = size * 1.32; cy = y + 46 + lh
    for row, ha, hb in hl:                          # highlight the line being explained
        k = min(appear(tg, ha, 0.2), 1 - appear(tg, hb, 0.2))
        if k > 0:
            c.rectangle(x + 10, cy + row * lh - size * 1.02, w - 20, lh); fill(c, YEL, 0.22 * k)
            c.rectangle(x + 10, cy + row * lh - size * 1.02, 6, lh); fill(c, YEL, k)
    c.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    for row in src[:nshow].split('\n'):
        cx = x + 24
        for tok in re.findall(r"#.*|'[^']*'?|\d+\.?\d*|\w+|\s+|.", row):
            if tok.startswith('#'): col = (0.5, 0.62, 0.55)
            elif tok.startswith("'"): col = rgb('#c3e88d')
            elif re.fullmatch(r'\d+\.?\d*', tok): col = rgb('#f78c6c')
            elif tok in PY_KW: col = rgb('#c792ea')
            elif re.fullmatch(r'[A-Z]\w+', tok): col = rgb('#ffcb6b')
            else: col = (0.88, 0.9, 0.92)
            c.move_to(cx, cy); c.set_source_rgb(*col); c.show_text(tok)
            cx += c.text_extents(tok).x_advance if tok.strip() else c.text_extents('a' * len(tok)).x_advance
        cy += lh
    if nshow < len(src) and int(tg * 2.5) % 2 == 0:
        c.rectangle(x + 24, cy - lh - size * 0.8, 3, size); fill(c, (1, 1, 1))
    if t_out is not None and tg > t_out:
        cy += lh * 0.3
        for k, ol in enumerate(out_lines):
            if tg > t_out + k * 0.3:
                c.move_to(x + 24, cy); c.set_source_rgb(*rgb('#7df9ff')); c.show_text(ol); cy += lh
    c.new_path()


def board_clear(c, x0, y0, x1, y1): c.rectangle(x0, y0, x1 - x0, y1 - y0); fill(c, GREENB)


def classroom(c, tg, content, people=None):
    """shared classroom: chalkboard 145..1395 x 115..715, window on the right; people(c) draws the cast."""
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#3a3a46'), rgb('#191920'))
    rr(c, 1500, 120, 340, 380, 10); fs(c, rgb('#5a4a3a'), 6)
    vgrad(c, 1515, 135, 310, 350, rgb('#8fc4ef'), rgb('#f4d9a8'))
    for k in range(5):
        hh = 60 + (k * 37) % 90
        c.rectangle(1520 + k * 62, 485 - hh, 50, hh); fill(c, rgb('#5a6a7a'))
    line(c, 1670, 135, 1670, 485, 6, rgb('#5a4a3a')); line(c, 1515, 310, 1825, 310, 6, rgb('#5a4a3a'))
    cam(c, 1.0)
    c.rectangle(-400, 790, W + 800, 600); fill(c, rgb('#3a2e26'))
    rr(c, 120, 90, 1300, 650, 10); fs(c, rgb('#6b4a2e'), 6)
    c.rectangle(145, 115, 1250, 600); fill(c, GREENB)
    glow(c, 770, 400, 700, (1, 1, 1), 0.05)
    content(c, tg)
    glow(c, 1650, 300, 600, rgb('#ffe2b0'), 0.12)
    dust(c, tg, 1450, 150, 450, 600, n=18, seed=5)
    if people: people(c)
