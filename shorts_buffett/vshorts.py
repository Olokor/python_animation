"""
vshorts.py - turns MindScope's landscape cartoon scenes into 9:16 Shorts (1080x1920).

Frame layout (top to bottom). Each beat is AUTO-FITTED: a measuring pass finds every label, tag and face, then the
scene is zoomed as close as possible (0.56x-0.8x) while keeping all of them inside the window.
Frame layout:
  0-150     dark safe zone (the app's top bar sits here)
  170-500   HOOK BANNER: the short's title in big outlined text, on screen the whole time
  540-1350  the landscape scene, drawn at 1920x1080 by the normal engine, scaled 0.75 and cropped to 1080 wide
            around a per-beat focus x (default the centre) -> you see original x 240..1680
  1400-1680 BIG CAPTION: the spoken line in 3-5 word chunks, the current word in yellow
  1700-1920 left plain (like / comment / share buttons sit here)
Typed punch beats take the scene window and caption area for big typed text.
Debate beats ('COMMENT WAR') show a question with A/B options stacked vertically.

The engine stays in landscape mode (no CA_VERTICAL), so every scene in lively.py / buffett_scenes.py works unchanged.
"""
import os, sys, math, subprocess
import cairo
import numpy as np
import engine as E
from engine import *
from toolkit import Show

VW, VH = 1080, 1920
SC = 0.75                    # landscape -> vertical scale
WIN_Y = 540                  # top of the scene window
WIN_H = int(1080 * SC)       # 810
YEL = rgb('#ffd84a'); WH = (1, 1, 1)


def outlined(c, s, x, y, size, col, align='c', maxw=None, font='Caveat'):
    c.save()
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(s)
    if maxw and e.x_advance > maxw: size *= maxw / e.x_advance; c.set_font_size(size); e = c.text_extents(s)
    dx = {'l': 0, 'c': -e.x_advance / 2, 'r': -e.x_advance}[align]
    sw = size * 0.16
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(x + dx + size * 0.05, y + size * 0.06); c.text_path(s); c.set_source_rgba(0, 0, 0, 0.6); c.set_line_width(sw); c.stroke()
    c.move_to(x + dx, y); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(sw); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    c.restore()
    return e.x_advance


def wrap(c, s, size, maxw, font='Caveat'):
    words, rows, cur = s.split(), [], ''
    for wd in words:
        if text_width(c, (cur + ' ' + wd).strip(), size, font) > maxw and cur: rows.append(cur); cur = wd
        else: cur = (cur + ' ' + wd).strip()
    if cur: rows.append(cur)
    return rows


# ------------------------------------------------------------------ auto-fit: zoom each beat as close as possible
# while keeping every label, tag and face inside the 9:16 window
PROBE = {'on': False, 'box': []}


def _dev(c, pts):
    ds = [c.user_to_device(*p) for p in pts]
    return min(d[0] for d in ds), min(d[1] for d in ds), max(d[0] for d in ds), max(d[1] for d in ds)


def install_probe():
    """patch text / label_tag / stamp / person in every loaded module so a measuring pass can see their boxes"""
    import sys as _s
    _text, _tag, _stamp, _person = E.text, E.label_tag, E.stamp, E.person
    if getattr(E, '_probed', False): return
    def text_(c, s, x, y, size, col=(1, 1, 1), font='Caveat', align='c', bold=True, a=1.0, maxw=None):
        w = _text(c, s, x, y, size, col, font, align, bold, a, maxw)
        if PROBE['on'] and a > 0.3 and s.strip() and w < 1400:
            x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
            PROBE['box'].append(_dev(c, [(x0, y - 0.7 * size), (x0 + w, y + 0.2 * size)]))
        return w
    def tag_(c, x, y, label, k, rot=-0.12, col='#f4d35e', size=84, w=190):
        _tag(c, x, y, label, k, rot, col, size, w)
        if PROBE['on'] and k > 0:
            tw = max(w, E.text_width(c, label, size) + 80) * k
            PROBE['box'].append(_dev(c, [(x - tw / 2, y - 55), (x + tw / 2, y + 55)]))
    def stamp_(c, x, y, label, k, rot=-0.2, col='#d62f2f', size=150):
        _stamp(c, x, y, label, k, rot, col, size)
        if PROBE['on'] and k >= 1:
            tw = E.text_width(c, label, size) + 120
            PROBE['box'].append(_dev(c, [(x - tw / 2, y - 95), (x + tw / 2, y + 95)]))
    def person_(c, x, y, s=1.0, *a, **kw):
        _person(c, x, y, s, *a, **kw)
        if PROBE['on']:
            c.save(); c.translate(x, y); c.scale(s, s); PROBE['box'].append(_dev(c, [(-80, -350), (80, -200)])); c.restore()
    for m in list(_s.modules.values()):
        if m is None: continue
        for name, orig, fn in (('text', _text, text_), ('label_tag', _tag, tag_), ('stamp', _stamp, stamp_), ('person', _person, person_)):
            if getattr(m, name, None) is orig: setattr(m, name, fn)
    E._probed = True


def fit_window(boxes, pad=70, smin=1080 / 1920, smax=0.8):
    """boxes in landscape pixels -> (scale, focus_x)"""
    bs = [b for b in boxes if b[2] > 0 and b[0] < 1920 and b[3] > 0 and b[1] < 1080]
    if not bs: return 0.75, 960
    x0 = max(0, min(b[0] for b in bs) - pad); x1 = min(1920, max(b[2] for b in bs) + pad)
    sc = max(smin, min(smax, 1080 / max(1.0, x1 - x0)))
    half = 540 / sc
    fx = min(max((x0 + x1) / 2, half), 1920 - half)
    return sc, fx


class VShort:
    """One vertical short. beats use the same B()/PUNCH()/DEBATE() shapes as the long videos."""

    def __init__(self, here, title_rows, beats, voices, out_name, audio_kw, scene_lookup):
        self.here, self.title_rows, self.BEATS, self.audio_kw = here, title_rows, beats, audio_kw
        L = [(i, spk, t, tts, kw.get('gap', 0.12 if spk == 'NAR' else 0.08)) for i, spk, t, tts, sc, kw in beats]
        self.SH = Show(here, L, voices, out_name, card_len=1.0, part_label='')
        self.T = self.SH.T; self.END = self.SH.END + 0.6
        talk = lambda s: self.SH.talk(s, E.TNOW)
        self.SCENES, self.KIND, self.FIT = [], [], {}
        install_probe()
        for n, (i, spk, t, tts, sc, kw) in enumerate(beats):
            a = 0.0 if n == 0 else self.T[i][0] - 0.1
            b = (self.T[beats[n + 1][0]][0] - 0.1) if n + 1 < len(beats) else self.END
            fn = scene_lookup(sc, talk)
            args = {k: v for k, v in kw.items() if k not in ('gap', 'fx', 'shake', 'focus', 'z')}
            z = kw.get('z', 1.0)
            draw = self._draw(fn, args, i) if sc not in ('typed', 'debate') else (lambda c, t_, tg: None)
            shots = [(a, b, (960, 540, z), (968, 534, z * 1.06), smooth)]
            self.SCENES.append(Scene(sc, a, b, draw, shots))
            self.KIND.append((sc, i, kw, a, b, spk, t))
            if sc not in ('typed', 'debate'): self.SH.AMBI.append((a, b, kw.get('amb', 'office'), 0.8))
            s0, s1 = self.T[i]
            for frac, name, g in kw.get('fx', []): self.SH.sfx(s0 + frac * (s1 - s0), name, g)
            if 'shake' in kw: E.SHAKES.append((s0 + kw['shake'][0] * (s1 - s0), kw['shake'][1]))
            if sc == 'typed':
                self.SH.sfx(s0, 'thud', 0.5)
                nch = sum(len(r[0]) for r in kw['rows'])
                for q in range(0, nch, 2): self.SH.sfx(s0 + (q / nch) / 1.25 * (s1 - s0), 'tick', 0.3)
            if sc == 'debate': self.SH.sfx(s0, 'whoosh', 0.6); self.SH.sfx(s0 + 0.4 * (s1 - s0), 'pop', 0.6)

    def _draw(self, fn, args, lid):
        def draw(c, t, tg):
            a, b = self.T[lid]; k = clamp((tg - a) / max(0.2, b - a))
            fn(c, k, tg, **args)
            screen(c); vignette(c, 0.3)
        return draw

    # ------------------------------------------------------------ one vertical frame
    def fit(self, lid, kw, s0, s1):
        if lid in self.FIT: return self.FIT[lid]
        if 'focus' in kw: self.FIT[lid] = (kw.get('scale', 0.75), kw['focus']); return self.FIT[lid]
        PROBE['on'] = True; PROBE['box'] = []
        for f in (0.3, 0.65, 0.98): E.frame(self.SCENES, s0 + f * (s1 - s0), self.END)
        PROBE['on'] = False
        self.FIT[lid] = fit_window(PROBE['box']); return self.FIT[lid]

    def beat_at(self, tg):
        for row in self.KIND:
            if row[3] <= tg < row[4]: return row
        return self.KIND[-1]

    def frame(self, tg):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); c = cairo.Context(surf)
        g = cairo.LinearGradient(0, 0, 0, VH); g.add_color_stop_rgb(0, *rgb('#141a33')); g.add_color_stop_rgb(1, *rgb('#0b0e1c'))
        c.set_source(g); c.paint()
        sc, lid, kw, a, b, spk, line_txt = self.beat_at(tg)
        s0, s1 = self.T[lid]; k = clamp((tg - s0) / max(0.2, s1 - s0))
        # hook banner (always)
        rows = self.title_rows; size = 104
        for j, (s, col) in enumerate(rows):
            outlined(c, s, VW / 2, 290 + j * 118, size, col, maxw=1000)
        text(c, 'MINDSCOPE', VW / 2, 196, 34, (0.7, 0.75, 0.9))
        if sc == 'typed':
            self.typed(c, kw['rows'], k)
        elif sc == 'debate':
            self.debate(c, kw, k)
        else:
            sc_, fx = self.fit(lid, kw, s0, s1)
            land = E.frame(self.SCENES, tg, self.END)            # 1920x1080 with camera, shakes, grain
            wh = 1080 * sc_; wy = WIN_Y + (WIN_H - wh) / 2
            c.save(); c.rectangle(0, wy, VW, wh); c.clip()
            c.translate(VW / 2 - fx * sc_, wy); c.scale(sc_, sc_); c.set_source_surface(land, 0, 0); c.paint(); c.restore()
            line(c, 0, wy, VW, wy, 6, YEL); line(c, 0, wy + wh, VW, wy + wh, 6, YEL)
            self.caption(c, (spk + ': ' if spk != 'NAR' else '') + line_txt, k)
        if tg > self.END - 0.5: c.set_source_rgba(0, 0, 0, clamp((tg - (self.END - 0.5)) / 0.5)); c.paint()
        surf.flush()
        return surf

    def caption(self, c, s, k):
        words = s.split()
        if not words: return
        wi = min(len(words) - 1, int(k * 1.08 * len(words)))
        start = (wi // 4) * 4; chunk = words[start:start + 4]
        size = 92
        rows = [' '.join(chunk)]
        total = text_width(c, rows[0], size)
        if total > 980: size *= 980 / total
        x = VW / 2 - text_width(c, rows[0], size) / 2
        for j, wd in enumerate(chunk):
            col = YEL if start + j == wi else WH
            w = outlined(c, wd, x, 1520, size, col, align='l')
            x += w + text_width(c, ' ', size)

    def typed(self, c, rows, k):
        c.rectangle(0, WIN_Y - 20, VW, 1180); c.set_source_rgb(0, 0, 0); c.fill()
        tot = sum(len(r[0]) for r in rows); done = 0; y = 860 - 60 * len(rows)
        for j, (s, col) in enumerate(rows):
            a0 = done / tot; a1 = (done + len(s)) / tot; done += len(s)
            kk = clamp((k * 1.25 - a0) / max(0.01, a1 - a0))
            lines_ = wrap(c, s, 100, 960)
            for ln in lines_:
                m = int(len(ln) * kk + 0.999)
                full = text_width(c, ln, 100)
                if m > 0: text(c, ln[:m], VW / 2 - full / 2, y, 100, col, align='l')
                y += 125
            y += 30

    def debate(self, c, kw, k):
        text(c, 'COMMENT WAR', VW / 2, 640, 62, rgb('#ff8a7a'))
        y = 760
        for ln in wrap(c, kw['q'], 96, 980):
            outlined(c, ln, VW / 2, y, 96, WH); y += 110
        for j, (s, col) in enumerate(((kw['a_'], '#4f7cac'), (kw['b_'], '#d62f2f'))):
            aa = back(clamp(k * 3 - 0.4 - j * 0.35))
            if aa <= 0: continue
            cy = y + 120 + j * 250
            c.save(); c.translate(VW / 2, cy); c.scale(aa, aa)
            rr(c, -440, -100, 880, 200, 26); fs(c, rgb(col), 7)
            text(c, 'A' if j == 0 else 'B', -360, 30, 90, WH); text(c, s, 40, 24, 62, WH, maxw=700)
            c.restore()
        text(c, 'pick a side in the comments', VW / 2, 1760, 50, YEL, a=clamp(k * 3 - 1.6))

    # ------------------------------------------------------------ render / audio
    def render(self, out_path, t_from=0.0, t_to=None):
        t_to = self.END if t_to is None else t_to
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (VW, VH),
                              '-r', str(E.FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out_path],
                             stdin=subprocess.PIPE)
        for f in range(int(round(t_from * E.FPS)), int(round(t_to * E.FPS))):
            p.stdin.write(bytes(self.frame(f / E.FPS).get_data()))
        p.stdin.close(); p.wait()

    def still(self, t, path): self.frame(t).write_to_png(path)

    def run(self, cmd, script, sid):
        if cmd == 'voice': self.SH.make_voice()
        elif cmd == 'cover':
            self.still(min(1.2, self.END * 0.05), os.path.join(self.here, 'cover.png')); print('cover written')
        elif cmd == 'stills':
            os.makedirs(os.path.join(self.here, 'stills'), exist_ok=True)
            for i, *_ in self.BEATS:
                a, b = self.T[i]; self.still(a + 0.7 * (b - a), os.path.join(self.here, 'stills', i + '.png'))
            print('stills written')
        elif cmd == 'part':
            a, b, n = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
            self.render(os.path.join(self.here, 'part_%d.mp4' % n), a, b)
        elif cmd in ('render', 'all'):
            if cmd == 'all':
                self.SH.make_voice()
                subprocess.run([sys.executable, script, sid, 'render'], check=True); return
            parts = min(os.cpu_count() or 1, 6)
            cuts = [self.END * q / parts for q in range(parts + 1)]
            procs = [subprocess.Popen([sys.executable, script, sid, 'part', str(cuts[q]), str(cuts[q + 1]), str(q)]) for q in range(parts)]
            for p in procs: p.wait()
            lst = os.path.join(self.here, 'parts.txt')
            with open(lst, 'w') as f:
                for q in range(parts): f.write("file 'part_%d.mp4'\n" % q)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                            os.path.join(self.here, 'video_noaudio.mp4')], check=True)
            self.SH.END = self.END
            self.SH.build_audio(**self.audio_kw)
        else:
            print('commands: all | voice | render | stills | cover')
