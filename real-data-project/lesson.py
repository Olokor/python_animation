"""
lesson.py - the Code Artist classroom: board on the left, teacher at the board's edge with a pointer that
aims at what she is explaining, the robot student beside her facing the board. When the robot works
something out, he walks up to the board and reaches toward it while the teacher steps aside.

Use:
  LS = Lesson(SH)                                   # SH = toolkit.Show
  LS.point('a3', 'facts', (400, 300))               # from that word on, the teacher points at (x, y)
  LS.robot_board(t0, t1, target=(600, 400))         # robot at the board between t0 and t1, reaching to target
  LS.high_five(t)
  classroom2(c, tg, board_fn, LS.people(c, tg, robot_kw, teacher_kw))
  keys = LS.camera(a, b)                            # automatic shots: board / board+teacher / speaker
"""
import math
import numpy as np
import engine as E
from engine import *
from toolkit import *

# board geometry (world coordinates)
BX0, BY0, BX1, BY1 = 110, 100, 1290, 700          # wooden frame
IX0, IY0, IX1, IY1 = 132, 122, 1268, 678          # green writing area
TEACH_X, ROBOT_X, ROBOT_BOARD_X, TEACH_ASIDE_X = 1395, 1690, 1390, 1640
FEET = 1030


def classroom2(c, tg, content, people=None, theme='evening'):
    """theme 'evening' = the original dim room; 'day' = bright, warm room (lighter, livelier; best for new videos)"""
    day = theme == 'day'; cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, *((rgb('#f2c98a'), rgb('#e0a878')) if day else (rgb('#3a3a46'), rgb('#191920'))))
    if day:
        for k in range(-2, 14): line(c, k * 170, -300, k * 170, 800, 3, rgb('#d9a868'))
    rr(c, 1560, 140, 330, 360, 10); fs(c, rgb('#5a4a3a'), 6)
    vgrad(c, 1575, 155, 300, 330, rgb('#8fc4ef'), rgb('#e6f2f7' if day else '#f4d9a8'))
    for k in range(5):
        hh = 60 + (k * 37) % 90
        c.rectangle(1580 + k * 60, 485 - hh, 48, hh); fill(c, rgb('#5a6a7a'))
    line(c, 1725, 155, 1725, 485, 6, rgb('#5a4a3a')); line(c, 1575, 320, 1875, 320, 6, rgb('#5a4a3a'))
    cam(c, 1.0)
    c.rectangle(-400, 800, W + 800, 600); fill(c, rgb('#9b6b48' if day else '#3a2e26'))
    if day: line(c, -400, 800, W + 400, 800, 7)
    for k in range(-2, 16): line(c, -300 + k * 160, 800, -300 + k * 160 - 120, 1400, 3, (0, 0, 0), 0.12)
    rr(c, BX0, BY0, BX1 - BX0, BY1 - BY0, 10); fs(c, rgb('#6b4a2e'), 6)
    c.rectangle(IX0, IY0, IX1 - IX0, IY1 - IY0); fill(c, GREENB)
    rr(c, BX0 + 40, BY1 - 6, BX1 - BX0 - 80, 22, 6); fs(c, rgb('#5a3d25'), 4)          # chalk ledge
    for k in range(3): rr(c, BX0 + 100 + k * 50, BY1 - 16, 34, 12, 4); fs(c, (0.96, 0.96, 0.92), 2)
    glow(c, (IX0 + IX1) / 2, 400, 700, (1, 1, 1), 0.05)
    content(c, tg)
    glow(c, 1720, 320, 600, rgb('#ffe2b0'), 0.12)
    dust(c, tg, 1350, 150, 550, 600, n=16, seed=5)
    if people: people(c)


class Lesson:
    def __init__(self, show):
        self.S = show
        self.points = []          # (t_start, t_end, (x, y))
        self.board = []           # (t0, t1, (x, y))
        self.fives = []
        self.teacher = teacher_fn(show); self.model = model_fn(show)

    # ---- authoring helpers
    def point(self, line_id, word, xy, until=None):
        t0 = self.S.at(line_id, word) if word else self.S.T[line_id][0]
        t1 = self.S.at(*until) if isinstance(until, tuple) else (until if until is not None else self.S.T[line_id][1] + 0.2)
        self.points.append((t0, t1, xy))

    def robot_board(self, t0, t1, target=(900, 400)): self.board.append((t0, t1, target))
    def high_five(self, t): self.fives.append(t)

    # ---- state at time tg
    def target(self, tg):
        cur = None
        for t0, t1, xy in self.points:
            if t0 <= tg <= t1: cur = xy
        return cur

    def board_k(self, tg):
        best, tgt = 0.0, None
        for a, b, xy in self.board:
            k = min(smooth((tg - a) / 0.8), 1 - smooth((tg - b) / 0.8))
            if k > best: best, tgt = k, xy
        return max(0.0, best), tgt

    def walking(self, tg): return any(abs(tg - a) < 0.8 or abs(tg - b) < 0.8 for a, b, _ in self.board)

    def robot_x(self, tg): return lerp(ROBOT_X, ROBOT_BOARD_X, self.board_k(tg)[0])

    def teach_x(self, tg): return lerp(TEACH_X, TEACH_ASIDE_X + 120, self.board_k(tg)[0])

    # ---- the cast
    def people(self, tg, rk=None, tk=None):
        def draw(c):
            kb, rtgt = self.board_k(tg)
            tx, rx = self.teach_x(tg), self.robot_x(tg)
            h5 = [h for h in self.fives if -0.5 < tg - h < 0.9]
            tkw = dict(flip=True); rkw = dict(flip=True, walk=1.0 if self.walking(tg) else 0.0)
            tgt = self.target(tg) if kb < 0.3 else None
            aim = None
            if tgt is not None and not h5:
                sx, sy = tx - 40, FEET - 178                     # teacher's right shoulder (facing the board)
                dx, dy = tgt[0] - sx, tgt[1] - sy
                a = math.atan2(-dx, dy)                          # local arm angle (flipped)
                tkw['armR'] = a + 0.1 * math.sin(tg * 3) * 0.2
                hx, hy = sx - math.sin(a) * 86, sy + math.cos(a) * 86
                aim = (hx, hy, tgt)
            if kb > 0.5 and rtgt is not None:
                s = 0.95; sx, sy = rx - 58 * s, FEET - 180 * s
                dx, dy = rtgt[0] - sx, rtgt[1] - sy
                rkw['armR'] = math.atan2(-dx, dy) + 0.15 * math.sin(tg * 7) * (1 if self.S.speaking('MODEL', tg) else 0.2)
                rkw['prop'] = lambda c_, hx, hy: (rr(c_, hx - 6, hy - 26, 12, 30, 4), fs(c_, (1, 1, 1), 3))
            if h5: tkw['armL'] = 2.7; rkw['armL'] = 2.7
            tkw.update(tk or {}); rkw.update(rk or {})
            self.teacher(c, tx, FEET, 1.0, **tkw)
            if aim:
                hx, hy, (gx, gy) = aim
                d = math.hypot(gx - hx, gy - hy); L_ = min(d - 10, 330)
                ex, ey = hx + (gx - hx) / d * L_, hy + (gy - hy) / d * L_
                line(c, hx, hy, ex, ey, 9, rgb('#6b4a2e')); c.arc(ex, ey, 7, 0, 2 * math.pi); fill(c, (1, 1, 1))
                pulse = 0.5 + 0.5 * math.sin(tg * 6)
                c.arc(gx, gy, 46 + 8 * pulse, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.6, 0.55 + 0.3 * pulse); c.set_line_width(5); c.stroke()
            self.model(c, rx, FEET, 0.95, **rkw)
            for h in h5:
                k = (tg - h) / 0.8
                if 0 < k < 1:
                    for j in range(8):
                        ang = j * math.pi / 4; r = 30 + 90 * ease(k)
                        star(c, (tx + rx) / 2 + math.cos(ang) * r, 640 + math.sin(ang) * r, 14 * (1 - k) + 2, 6 * (1 - k) + 1); fs(c, YEL, 2, 1 - k)
        return draw

    # ---- camera
    def camera(self, a, b, extra=None):
        """NAR -> board; teacher pointing -> board + teacher; robot at board -> board + robot; else speaker close-up"""
        S = self.S; ks = []
        for i, sp, *_ in S.L:
            s0 = S.T[i][0]
            if sp == 'CARD' or s0 < a - 0.01 or s0 >= b: continue
            mid = s0 + 0.6
            kb, _ = self.board_k(mid)
            if sp == 'NAR': ks.append((s0 - 0.08, 700, 410, 1.12))
            elif kb > 0.5: ks.append((s0 - 0.08, 900, 470, 1.0))
            elif sp == 'TEACHER' and any(p0 < S.T[i][1] and p1 > s0 for p0, p1, _ in self.points): ks.append((s0 - 0.08, 900, 480, 0.98))
            elif sp == 'TEACHER': ks.append((s0 - 0.08, self.teach_x(mid), 650, 1.55))
            else: ks.append((s0 - 0.08, self.robot_x(mid), 645, 1.55))
        if extra: ks += extra
        return ks


# ---- board drawing helpers (board-space)
def mat(c, x, y, M, cs=80, a=1.0, hl_row=None, hl_col=None, col=CH, label=None, fmt=None, done=None, cell_col=None):
    if a <= 0: return
    M = np.atleast_2d(np.array(M, dtype=float)); nr, nc = M.shape
    for r in range(nr):
        for q in range(nc):
            if done is not None and r * nc + q >= done: continue
            x0, y0 = x + q * cs, y + r * cs
            hi = (hl_row == r) or (hl_col == q)
            c.rectangle(x0, y0, cs - 6, cs - 6); fill(c, (cell_col or YEL) if hi else rgb('#2c4a3a'), (0.45 if hi else 1.0) * a)
            c.rectangle(x0, y0, cs - 6, cs - 6); c.set_source_rgba(*CH, 0.5 * a); c.set_line_width(2); c.stroke()
            v = M[r, q]; s = fmt(v) if fmt else (('%g' % v) if abs(v - round(v)) > 1e-9 else '%d' % round(v))
            chalk(c, s, x0 + (cs - 6) / 2, y0 + cs * 0.62, cs * 0.42, a, col, maxw=cs - 14)
    if label: chalk(c, label, x + nc * cs / 2 - 3, y - 18, 32, a, CYAN, maxw=max(200, nc * cs + 100))


def op(c, s, x, y, a=1.0, size=60): chalk(c, s, x, y, size, a, YEL)


def code_board(c, tg, src, t0, t1, out=(), t_out=None, hl=(), y0=IY0 + 6, h=None, size=32):
    code_panel(c, IX0 + 10, y0, IX1 - IX0 - 20, h or (IY1 - y0 - 8), src, t0, t1, tg, size=size, out_lines=out, t_out=t_out, hl=hl)


def chapter_dispatch(S, chapters, default=None):
    """chapters: [(card_id, board_fn)] -> board_content(c, tg)"""
    def board(c, tg):
        fn = default
        for cid, f in chapters:
            if tg >= S.T[cid][0]: fn = f
        if fn: fn(c, tg)
    return board
