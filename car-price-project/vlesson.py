"""
vlesson.py - the Code Artist classroom for 9:16 shorts (1080x1920).
Board on top, big word-by-word captions under it, teacher (left) and robot (right) below.
The teacher's pointer aims up at what she explains; when the robot works something out he
reaches up to the board with chalk. Captions are always on (most short-form video is watched muted).

Set os.environ['CA_VERTICAL'] = '1' BEFORE importing engine / toolkit / this module.

  VL = VLesson(SH)
  VL.point('p3', 'slope', (400, 500)); VL.robot_board(t0, t1, (600, 800)); VL.high_five(t)
  def scene(c, t, tg): classroom_v(c, tg, board_fn, VL.people(tg, robot_kw, teacher_kw)); VL.fin(c, tg, 'TITLE')
"""
import math
import engine as E
from engine import *
from toolkit import *
from lesson import Lesson

assert W == 1080 and H == 1920, 'set CA_VERTICAL=1 before importing'

BX0, BY0, BX1, BY1 = 40, 250, 1040, 1130         # board frame
IX0, IY0, IX1, IY1 = 62, 272, 1018, 1108         # green writing area
TX, RX, FEET = 260, 820, 1800                    # teacher x, robot x, feet line
TS, RS = 1.25, 1.2                               # character scale
CAP_Y = 1250                                     # caption centre


def classroom_v(c, tg, content, people=None, theme='evening'):
    """theme 'evening' = the original dim room; 'day' = bright, warm room"""
    day = theme == 'day'; cam(c, 0.7)
    vgrad(c, -400, -400, W + 800, H + 800, *((rgb('#f2c98a'), rgb('#e0a878')) if day else (rgb('#3a3a46'), rgb('#191920'))))
    if day:
        for k in range(-3, 10): line(c, k * 170, -400, k * 170, 1420, 3, rgb('#d9a868'))
    cam(c, 1.0)
    c.rectangle(-400, 1420, W + 800, 900); fill(c, rgb('#9b6b48' if day else '#3a2e26'))
    if day: line(c, -400, 1420, W + 400, 1420, 7)
    for k in range(-3, 12): line(c, -300 + k * 160, 1420, -300 + k * 160 - 160, 2300, 3, (0, 0, 0), 0.12)
    rr(c, BX0, BY0, BX1 - BX0, BY1 - BY0, 10); fs(c, rgb('#6b4a2e'), 6)
    c.rectangle(IX0, IY0, IX1 - IX0, IY1 - IY0); fill(c, GREENB)
    rr(c, BX0 + 40, BY1 - 6, BX1 - BX0 - 80, 22, 6); fs(c, rgb('#5a3d25'), 4)
    for k in range(3): rr(c, BX0 + 90 + k * 50, BY1 - 16, 34, 12, 4); fs(c, (0.96, 0.96, 0.92), 2)
    glow(c, 540, 650, 650, (1, 1, 1), 0.05)
    content(c, tg)
    dust(c, tg, 0, 1150, 1080, 600, n=14, seed=5)
    if people: people(c)


class VLesson(Lesson):
    def people(self, tg, rk=None, tk=None):
        def draw(c):
            kb, rtgt = self.board_k(tg)
            h5 = [h for h in self.fives if -0.5 < tg - h < 0.9]
            tkw, rkw = dict(flip=False), dict(flip=True)
            tgt = self.target(tg) if kb < 0.3 else None
            aim = None
            if tgt is not None and not h5:
                sx, sy = TX + 40 * TS, FEET - 178 * TS
                a = math.atan2(tgt[0] - sx, tgt[1] - sy)
                tkw['armR'] = a
                aim = (sx + math.sin(a) * 86 * TS, sy + math.cos(a) * 86 * TS, tgt)
            if kb > 0.3 and rtgt is not None:
                sx, sy = RX - 58 * RS, FEET - 180 * RS
                rkw['armR'] = lerp(-0.25, math.atan2(-(rtgt[0] - sx), rtgt[1] - sy), kb) + \
                    0.12 * math.sin(tg * 7) * (1 if self.S.speaking('MODEL', tg) else 0.2)
                rkw['prop'] = lambda c_, hx, hy: (rr(c_, hx - 6, hy - 26, 12, 30, 4), fs(c_, (1, 1, 1), 3))
            if h5: tkw['armR'] = 2.6; rkw['armR'] = 2.6; rkw.pop('prop', None)
            tkw.update(tk or {}); rkw.update(rk or {})
            self.teacher(c, TX, FEET, TS, **tkw)
            if aim:
                hx, hy, (gx, gy) = aim
                d = math.hypot(gx - hx, gy - hy); L_ = min(d - 10, 560)
                ex, ey = hx + (gx - hx) / d * L_, hy + (gy - hy) / d * L_
                line(c, hx, hy, ex, ey, 10, rgb('#6b4a2e')); c.arc(ex, ey, 8, 0, 2 * math.pi); fill(c, (1, 1, 1))
                pulse = 0.5 + 0.5 * math.sin(tg * 6)
                c.arc(gx, gy, 50 + 8 * pulse, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.6, 0.55 + 0.3 * pulse)
                c.set_line_width(6); c.stroke()
            self.model(c, RX, FEET, RS, **rkw)
            for h in h5:
                k = (tg - h) / 0.8
                if 0 < k < 1:
                    for j in range(8):
                        ang = j * math.pi / 4; r = 40 + 120 * ease(k)
                        star(c, 540 + math.cos(ang) * r, 1420 + math.sin(ang) * r, 18 * (1 - k) + 2, 8 * (1 - k) + 1)
                        fs(c, YEL, 2, 1 - k)
        return draw

    def camera(self, a, b, extra=None):
        """full frame while the board matters; gentle punch-in on whoever is just chatting"""
        S = self.S; ks = []
        for i, sp, *_ in S.L:
            s0 = S.T[i][0]
            if sp == 'CARD' or s0 < a - 0.01 or s0 >= b: continue
            kb, _ = self.board_k(s0 + 0.6)
            pointing = any(p0 < S.T[i][1] and p1 > s0 for p0, p1, _ in self.points)
            if sp == 'MODEL' and kb < 0.5: ks.append((s0 - 0.08, 640, 1450, 1.32))     # robot reaction close-up
            else: ks.append((s0 - 0.08, 540, 960, 1.0))
        return sorted(ks + (extra or []), key=lambda k: k[0])

    # ---- overlays drawn in screen space
    def captions(self, c, tg, size=64, CAP_Y=CAP_Y):
        S = self.S
        for i, sp, d, _, _ in S.L:
            if sp == 'CARD' or not (S.T[i][0] <= tg <= S.T[i][1] + 0.15): continue
            words = d.split(); frac = clamp((tg - S.T[i][0]) / max(0.1, S.T[i][1] - S.T[i][0]))
            pos, k = [], 0
            for wd in words: pos.append(k / max(1, len(d))); k += len(wd) + 1
            cur = max([j for j, p in enumerate(pos) if p <= frac] or [0])
            chunks, row = [], []
            for j, wd in enumerate(words):
                if row and (len(row) >= 5 or text_width(c, ' '.join(words[m] for m in row + [j]), size, 'Patrick Hand') > 900):
                    chunks.append(row); row = []
                row.append(j)
            chunks.append(row)
            ch = next(r for r in chunks if cur <= r[-1])
            line_s = ' '.join(words[m] for m in ch)
            wfull = text_width(c, line_s, size, 'Patrick Hand')
            edge = {'MODEL': rgb('#7fd6e8'), 'TEACHER': rgb('#6fd39a')}.get(sp, (1, 1, 1))
            rr(c, 540 - wfull / 2 - 34, CAP_Y - size * 0.95, wfull + 68, size * 1.45, 22)
            c.set_source_rgba(0, 0, 0, 0.72); c.fill_preserve(); c.set_source_rgba(*edge, 0.9); c.set_line_width(5); c.stroke()
            x = 540 - wfull / 2
            for m in ch:
                col = YEL if m == cur else (1, 1, 1)
                text(c, words[m], x, CAP_Y, size, col, font='Patrick Hand', align='l', bold=False)
                x += text_width(c, words[m] + ' ', size, 'Patrick Hand')
            return

    def fin(self, c, tg, title, sub='THE CODE ARTIST', hook=None, story=False):
        screen(c); vignette(c, 0.6)
        if hook: hook(c)
        ha = 1.0 if story else 1 - smooth((E.CAM[2] - 1.08) / 0.12)          # header hides during close-ups
        if ha > 0:
            rr(c, 140, 70, 800, 150, 26); c.set_source_rgba(0, 0, 0, (0.82 if story else 0.55) * ha); c.fill()
            text(c, sub, 540, 120, 34, CYAN, font='Patrick Hand', bold=False, a=ha)
            text(c, title, 540, 192, 66, YEL, maxw=760, a=ha)
        self.captions(c, tg, 70 if story else 64, 1310 if story else CAP_Y)


def hook_banner(c, tg, rows, t0, t1, y=640):
    """Big punchy text over the board for the first seconds. rows: [(text, colour, size, delay)].
    Pops in with overshoot, wobbles a little, drops out at t1. Draw in screen space (inside fin, before captions)."""
    out = 1 - smooth((tg - t1) / 0.25)
    if tg < t0 or out <= 0: return
    hs = [r[2] * 1.25 for r in rows]; tot = sum(hs); yy = y - tot / 2
    widths = [text_width(c, r[0], r[2]) for r in rows]
    bw = min(1000, max(widths) + 90)
    k0 = back((tg - t0) / 0.3) * out
    if k0 <= 0.02: return                                # nothing to see yet, and a zero scale crashes cairo
    c.save(); c.translate(540, y); c.rotate(-0.04 + 0.01 * math.sin(tg * 5)); c.scale(k0, k0); c.translate(-540, -y)
    rr(c, 540 - bw / 2, yy - 30, bw, tot + 60, 30); c.set_source_rgba(0.05, 0.05, 0.08, 0.86); c.fill_preserve()
    c.set_source_rgba(*YEL, 0.9); c.set_line_width(7); c.stroke()
    for (s, col, size, dl), h in zip(rows, hs):
        k = back((tg - t0 - dl) / 0.3)
        if k > 0:
            c.save(); c.translate(540, yy + h * 0.72); c.scale(k, k)
            text(c, s, 0, 0, size, col, maxw=bw - 60); c.restore()
        yy += h
    c.restore()
