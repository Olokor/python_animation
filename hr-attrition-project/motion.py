"""
motion.py - add-on for the cartoon-doc engine. engine.py is NOT changed; import this after it.
    from engine import *
    from motion import *
One file, shared by three skills: cartoon-documentary-videos, code-artist-videos, oil-gas-news-videos.
It reads the canvas size from engine.py, so it works at 1920x1080 and at 1080x1920.
Adds: scene-to-scene transitions, crisp dives, real perspective sets, acted characters,
faces for any object (talking mascots), springy props, voice-driven mouths, timeline and sound mix.
Needs: pycairo numpy opencv-python-headless. ASCII only.
"""
import math, subprocess, wave
import cairo, cv2
import numpy as np
import engine as E
from engine import (W, H, FPS, INK, clamp, ease, ease_in, smooth, back, lerp, rgb, rr, fs, fill, line,
                    poly, glow, vgrad, text, text_width, cam, screen, vignette)

cv2.setNumThreads(1)

def text(c, *a, **k):
    """engine text, then clear the path so the next arc never drags a stray line"""
    r = E.text(c, *a, **k); c.new_path(); return r

# ================================================================== timing / easing
def snap(x):                                   # very fast start, long soft landing
    x = clamp(x); return 1 - (1 - x) ** 5
def inout(x):
    x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def anticipate(x, pull=0.12):                  # leans the wrong way first, then goes and settles
    x = clamp(x)
    if x < .28: return -pull * math.sin(x / .28 * math.pi / 2)
    return lerp(-pull, 1, back((x - .28) / .72))
def spring(t, f=2.6, d=6.0):                   # 0 -> 1 (never exactly 0: a zero scale crashes cairo), overshoots and settles. t in seconds
    return 1e-3 if t <= 0 else 1 - math.exp(-d * t) * math.cos(2 * math.pi * f * t)
def wobble(t, amp=1.0, f=2.2, d=2.5):          # swing that dies out. t = seconds since the hit
    return 0.0 if t <= 0 else amp * math.exp(-d * t) * math.sin(2 * math.pi * f * t)
def keys(t, track):
    """Keyframes: [(time, value[, easing])]. value = number or tuple. Easing belongs to the arriving key."""
    if t <= track[0][0]: return track[0][1]
    for a, b in zip(track, track[1:]):
        if t < b[0]:
            k = (b[2] if len(b) > 2 else smooth)((t - a[0]) / max(1e-6, b[0] - a[0]))
            return tuple(lerp(p, q, k) for p, q in zip(a[1], b[1])) if isinstance(b[1], tuple) else lerp(a[1], b[1], k)
    return track[-1][1]

def snap_shot(t0, t1, close, wide, settle=0.4):
    """Shot pair after a black card: start tight, spring back to the wide in ~0.4 s, then creep."""
    cx, cy, z = wide
    return [(t0, t0 + settle, close, wide, snap), (t0 + settle, t1, wide, (cx, cy, z * 1.04), smooth)]

# ================================================================== transitions between scenes
class Trans:
    """One transition at a scene boundary.  Trans(kind, at, dur=None, **options)
    at = the cut time (the start of the next scene).
    push   dir='up|down|left|right'      whole world shoved by the next one, ink seam      0.42 s
    whip   dir='left|right|up|down'      blurred slam                                      0.20 s
    flip   -                             the picture turns like a card in space            0.30 s
    flood  sprite=f(c), size=, dir=      objects bury the screen, next scene underneath    0.95 s
    portal_in   rect=(x,y,w,h)           dive into a screen/photo/window in the OLD scene  0.75 s
    portal_out  rect=(x,y,w,h)           old scene shrinks into a frame in the NEW scene   0.75 s
    match  a=(x,y,r) b=(x,y,r) col=      one round shape becomes another                   0.40 s
    carry  sprite=f(c), width=, dir=     an object crosses and drags the new scene in      0.60 s
    tear   seed=                         the picture rips down the middle like paper       0.50 s
    iris   at_xy=(x,y)                   circle closes on a detail, opens on the next      0.60 s
    rect / a / b / at_xy are SCREEN pixels (use to_screen() to get them from scene coordinates).
    """
    D = dict(push=.42, whip=.20, flip=.30, flood=.95, portal_in=.75, portal_out=.75, match=.40, carry=.60,
             tear=.50, iris=.60)
    PRE = dict(push=.12, whip=.5, flip=.5, flood=.45, portal_in=.45, portal_out=.2, match=.5, carry=.35,
               tear=.1, iris=.5)                # share of the move that happens before the cut
    def __init__(self, kind, at, dur=None, **kw):
        self.kind, self.at, self.dur, self.kw = kind, at, dur or self.D[kind], kw
        self.t0 = at - self.dur * self.PRE[kind]; self.t1 = self.t0 + self.dur

def to_screen(x, y, shot, d=1.0):
    """scene coordinates -> screen pixels for a camera (cx,cy,zoom) and layer depth d"""
    cx, cy, z = shot; zd = 1 + (z - 1) * d
    return (W / 2 + (x - (W / 2 + (cx - W / 2) * d)) * zd, H / 2 + (y - (H / 2 + (cy - H / 2) * d)) * zd)

def _arr(s): s.flush(); return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())

def scene_img(sc, tg, view=None):
    """Draw one scene to pixels. view=(zoom, ox, oy) is applied in device space, so dives stay razor sharp."""
    tg = min(max(tg, sc.start), sc.end - 1e-3)
    E.TNOW = tg; E.CAM[:] = sc.cam_at(tg) if hasattr(sc, 'cam_at') else E.camera_at(sc, tg)      # cam_at: own camera (news beats)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    if view: s.set_device_scale(view[0], view[0]); s.set_device_offset(view[1], view[2])
    c = cairo.Context(s); c.set_source_rgb(0, 0, 0); c.paint()
    sc.draw(c, tg - sc.start, tg)
    return _arr(s).copy()

def _blit(dst, src, x, y):
    x, y = int(round(x)), int(round(y)); h, w = src.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 > x0 and y1 > y0: dst[y0:y1, x0:x1] = src[y0 - y:y1 - y, x0 - x:x1 - x]

_DIR = dict(up=(0, -1), down=(0, 1), left=(-1, 0), right=(1, 0))
_BLACK = lambda: np.full((H, W, 4), (12, 10, 10, 255), np.uint8)

def _slide(A, B, k, d, seam=0):
    dx, dy = _DIR[d]; out = _BLACK()
    _blit(out, A, dx * k * W, dy * k * H); _blit(out, B, dx * (k - 1) * W, dy * (k - 1) * H)
    if seam:
        if dx: p = int((k if dx > 0 else 1 - k) * W); out[:, max(0, p - seam):p + seam, :3] = 20
        else: p = int((k if dy > 0 else 1 - k) * H); out[max(0, p - seam):p + seam, :, :3] = 20
    return out

def _sprite(fn, size):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(size * 2), int(size * 2)); c = cairo.Context(s)
    c.translate(size, size); fn(c); s.flush(); return s

_FL = {}
def _flood(c, tr, k):
    key = id(tr)
    if key not in _FL:
        r = np.random.default_rng(tr.kw.get('seed', 5)); size = tr.kw.get('size', 150); st = size * .64; L = []
        for yy in np.arange(-st, H + st, st):
            for xx in np.arange(-st, W + st, st):
                L.append((xx + r.uniform(-.3, .3) * st, yy + r.uniform(-.3, .3) * st, r.uniform(-.7, .7), r.uniform(0, .3)))
        r.shuffle(L); _FL[key] = (_sprite(tr.kw['sprite'], size), size, L)
    spr, size, L = _FL[key]; dx, dy = _DIR[tr.kw.get('dir', 'left')]
    for x, y, rot, dl in L:                                        # in: fly to place. out: fly off the far side
        along = (x / W if dx else y / H); along = along if dx + dy < 0 else 1 - along
        a = snap((k - dl * .45 - .12 * along) / .24); b = ease_in((k - .56 - dl * .35 - .12 * along) / .3)
        if a <= 0 or b >= 1: continue
        off = (a - 1) + b * 1.0
        c.save(); c.translate(x + dx * off * W * 1.2, y + dy * off * H * 1.4); c.rotate(rot + off * 1.5)
        c.set_source_surface(spr, -size, -size); c.paint(); c.restore()

def _warp(img, yaw, back_=0.0):
    """rotate a full-screen picture around the vertical axis in perspective"""
    f = 1.4 * W; P = []
    for x, y in ((-W / 2, -H / 2), (W / 2, -H / 2), (W / 2, H / 2), (-W / 2, H / 2)):
        X, Z = x * math.cos(yaw), f + back_ * f + x * math.sin(yaw); P.append((W / 2 + X * f / Z, H / 2 + y * f / Z))
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (W, 0), (W, H), (0, H)]), np.float32(P))
    return cv2.warpPerspective(img, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(16, 12, 12, 255))

def _portal(outer, inner, tg, rect, z01):
    """outer zoomed so rect fills the screen at z01=1; inner lives inside rect."""
    x, y, w, h = rect; hh = w * H / W; y = y + (h - hh) / 2; Z = (W / w) ** z01
    fx = x / (1 - w / W) if w < W else 0; fy = y / (1 - hh / H) if hh < H else 0     # fixed point of the zoom
    img = scene_img(outer, tg, (Z, fx * (1 - Z), fy * (1 - Z)))
    rx, ry, rw = fx + (x - fx) * Z, fy + (y - fy) * Z, w * Z; k = rw / W
    B = scene_img(inner, tg)
    M = np.float32([[k, 0, rx], [0, k, ry]])
    cv2.warpAffine(B, M, (W, H), dst=img, flags=cv2.INTER_AREA if k < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_TRANSPARENT)
    b = max(0, int(7 * (1 - z01)))
    if b: cv2.rectangle(img, (int(rx), int(ry)), (int(rx + rw), int(ry + rw * H / W)), (20, 20, 20, 255), b, cv2.LINE_AA)
    return img

def _ctx(img):
    s = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def _compose(tr, a, b, tg):
    k = clamp((tg - tr.t0) / tr.dur); kw = tr.kw; kind = tr.kind
    if kind == 'push': return _slide(scene_img(a, tg), scene_img(b, tg), snap(k * .97), kw.get('dir', 'up'), 5)
    if kind == 'whip':
        d = kw.get('dir', 'left'); e = inout(k); v = (inout(k + .06) - inout(k - .06)) / .12
        out = _slide(scene_img(a, tg), scene_img(b, tg), e, d); n = max(1, int(v * (W if d in ('left', 'right') else H) * .085)) | 1
        return cv2.blur(out, (n, 1) if d in ('left', 'right') else (1, n))
    if kind == 'flip':
        if k < .5: return _warp(scene_img(a, tg), ease_in(k * 2) * 1.5, .25 * k * 2)
        return _warp(scene_img(b, tg), -(1 - ease(k * 2 - 1)) * 1.5, .25 * (2 - 2 * k))
    if kind == 'flood':
        img = scene_img(a if k < .5 else b, tg).copy(); s, c = _ctx(img); _flood(c, tr, k); s.flush(); return img
    if kind == 'portal_in': return _portal(a, b, tg, kw['rect'], inout(k))
    if kind == 'portal_out': return _portal(b, a, tg, kw['rect'], 1 - inout(k))
    if kind == 'match':
        A, B, e = kw['a'], kw['b'], inout(k); x, y, r = (lerp(A[i], B[i], e) for i in range(3))
        src, (ox, oy, orr) = (a, A) if k < .5 else (b, B); Z = r / orr
        img = scene_img(src, tg, (Z, x - ox * Z, y - oy * Z)).copy(); s, c = _ctx(img)
        al = 1 - abs(2 * k - 1) ** 3
        c.arc(x, y, r, 0, 2 * math.pi); fs(c, rgb(kw.get('col', '#f4d35e')), 8, al); s.flush(); return img
    if kind == 'carry':
        d = kw.get('dir', 'left'); wd = kw.get('width', 500); e = smooth(k); A, B = scene_img(a, tg), scene_img(b, tg)
        x = lerp(W + wd, -wd, e) if d == 'left' else lerp(-wd, W + wd, e); img = A; p = int(clamp(x / W) * W)
        if d == 'left': img[:, p:] = B[:, p:]
        else: img[:, :p] = B[:, :p]
        s, c = _ctx(img); c.translate(x, H / 2); kw['sprite'](c); s.flush(); return img
    if kind == 'tear':
        A, B = scene_img(a, tg), scene_img(b, tg); r = np.random.default_rng(kw.get('seed', 3))
        n = 26; ys = np.linspace(-20, H + 20, n); xs = W / 2 + np.linspace(140, -140, n) + r.uniform(-38, 38, n)
        e = ease_in(k) ; pad = r.uniform(8, 26, n); s, c = _ctx(B); sa, _ = _ctx(A)
        for sd in (-1, 1):
            c.save(); c.translate(sd * (W * .62 * e + 6), 90 * e * e); c.rotate(sd * .16 * e)
            def edge(px):
                c.new_path(); c.move_to(W / 2 + sd * W * .7, -20)
                for xx, yy, q in zip(xs, ys, pad): c.line_to(xx - sd * q * px, yy)
                c.line_to(W / 2 + sd * W * .7, H + 20); c.close_path()
            edge(1.0); c.set_source_rgb(.97, .95, .9); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
            edge(0.0); c.clip(); c.set_source_surface(sa, 0, 0); c.paint(); c.restore()
        s.flush(); return B
    if kind == 'iris':
        x, y = kw.get('at_xy', (W / 2, H / 2)); r = W * 1.15 * (1 - ease(k * 2) if k < .5 else ease_in(k * 2 - 1))
        img = scene_img(a if k < .5 else b, tg).copy(); s, c = _ctx(img)
        c.rectangle(0, 0, W, H); c.arc(x, y, max(r, .1), 0, 2 * math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.set_source_rgb(0, 0, 0); c.fill(); s.flush(); return img
    raise ValueError(kind)

CAPTION = None                                           # set by toolkit.Show: draws the subtitle over a transition
def frame_fx(scenes, tg, end, trans=()):
    """Like engine.frame, plus transitions. Returns a cairo surface."""
    for tr in trans:
        if tr.t0 <= tg < tr.t1:
            i = min(range(1, len(scenes)), key=lambda j: abs(scenes[j].start - tr.at))
            img = np.ascontiguousarray(_compose(tr, scenes[i - 1], scenes[i], tg)); s, c = _ctx(img)
            c.set_operator(cairo.OPERATOR_OVERLAY); c.set_source_surface(E.GRAIN, 0, 0); c.paint_with_alpha(.06); c.set_operator(cairo.OPERATOR_OVER)
            if CAPTION: CAPTION(c, tg)
            s.flush(); return s
    return E.frame(scenes, tg, end)

def save_video(out, frames, w=None, h=None, preset='veryfast', crf=18, extra=()):
    """Write raw frames (bytes) to an mp4. If ffmpeg stops, say why: its own message and the free disk space."""
    import os, tempfile
    log = tempfile.TemporaryFile(); broke = False
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{w or W}x{h or H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), *extra, '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE, stderr=log)
    try:
        for data in frames:                                                           # a drawing error is raised as itself
            try: p.stdin.write(data)
            except OSError: broke = True; break
    except BaseException:
        p.kill(); p.wait(); raise
    try: p.stdin.close()
    except OSError: broke = True
    code = p.wait()
    if broke or code:
        log.seek(0); why = log.read().decode('utf-8', 'replace').strip()[-1200:]
        raise RuntimeError(f'ffmpeg stopped while saving {os.path.basename(str(out))} (code {code}, {free_gb(out):.1f} GB free on this disk). ffmpeg says: {why or "nothing. Usually memory ran out or another program closed it."}')

def render_fx(scenes, end, out, trans=(), t_from=0.0, t_to=None, preset='veryfast', crf=18):
    """Drop-in for engine.render. Run one process per CPU core on separate time ranges, then concat."""
    t_to = end if t_to is None else t_to
    save_video(out, (bytes(frame_fx(scenes, i / FPS, end, trans).get_data()) for i in range(int(round(t_from * FPS)), int(round(t_to * FPS)))), preset=preset, crf=crf)

def free_gb(path):
    import os, shutil
    return shutil.disk_usage(os.path.dirname(os.path.abspath(str(path)))).free / 1e9

def stills_fx(scenes, end, times, trans=(), path_fmt='/tmp/fx_{:07.3f}.png'):
    out = []
    for t in times: p = path_fmt.format(t); frame_fx(scenes, t, end, trans).write_to_png(p); out.append(p)
    return out

# ================================================================== split screen
def panel(c, draw, t, tg, x, y, w, h, view=(W / 2, H / 2, 1.0), lw=7):
    """Draw a whole scene function inside a framed window of the current scene. Animate x/y with snap() to slide it in."""
    keep = list(E.CAM); E.CAM[:] = [view[0], view[1], view[2], 0, 0]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, max(1, int(w)), max(1, int(h))); k = max(w / W, h / H)
    s.set_device_scale(k, k); s.set_device_offset((w - W * k) / 2, (h - H * k) / 2)
    draw(cairo.Context(s), t, tg); s.set_device_scale(1, 1); s.set_device_offset(0, 0); E.CAM[:] = keep
    c.save(); screen(c); c.rectangle(x, y, w, h); c.set_source_surface(s, x, y); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.restore()

# ================================================================== real perspective sets
class P3:
    """Tiny 3D camera for streets, corridors, lifts, tank farms, desk fields.
    World units are metres: x right, y UP, z forward. Add shapes, then flush(c) paints far to near.
        p = P3(pos=(0, 1.7, -8 + tg * 4), yaw=0, pitch=-.1, roll=0); p.box(...); p.flush(c)"""
    def __init__(self, pos=(0, 1.7, -8), yaw=0.0, pitch=0.0, roll=0.0, f=1.0, fog=None, fog_far=90.0):
        self.p, self.cy, self.sy, self.cp, self.sp = pos, math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
        self.cr, self.sr, self.f, self.q, self.fog, self.far = math.cos(roll), math.sin(roll), f * min(W, H) * (1.25 if H > W else 1), [], fog, fog_far
    def view(self, v):
        x, y, z = v[0] - self.p[0], v[1] - self.p[1], v[2] - self.p[2]
        x, z = x * self.cy - z * self.sy, x * self.sy + z * self.cy
        y, z = y * self.cp - z * self.sp, y * self.sp + z * self.cp
        return (x * self.cr - y * self.sr, x * self.sr + y * self.cr, z)
    def scr(self, v): return (W / 2 + v[0] * self.f / v[2], H / 2 - v[1] * self.f / v[2])
    def project(self, v):                                            # -> (x, y, scale px per metre) or None
        q = self.view(v); return None if q[2] < .15 else (*self.scr(q), self.f / q[2])
    def _mix(self, col, z):
        col = rgb(col) if isinstance(col, str) else col
        if not self.fog: return col
        k = clamp(z / self.far) ** 1.2; f = rgb(self.fog); return tuple(lerp(a, b, k) for a, b in zip(col, f))
    def quad(self, pts, col, lw=3, near=.2, bias=0.0, a=1.0, fog=True):
        V = [self.view(p) for p in pts]; out = []
        for i, q in enumerate(V):                                    # clip against the near plane
            r = V[i - 1]
            if (q[2] >= near) != (r[2] >= near):
                k = (near - r[2]) / (q[2] - r[2]); out.append(tuple(lerp(r[j], q[j], k) for j in range(3)))
            if q[2] >= near: out.append(q)
        if len(out) < 3: return
        S = [self.scr(q) for q in out]
        if max(p[0] for p in S) < 0 or min(p[0] for p in S) > W or max(p[1] for p in S) < 0 or min(p[1] for p in S) > H: return
        z = sum(math.dist((0, 0, 0), q) for q in V) / len(V) + bias
        col = self._mix(col, min(q[2] for q in out) if fog else 0)
        def d(c, S=S, col=col, lw=min(lw, lw * 14 / max(z, 1))):
            poly(c, S); c.set_source_rgba(*col, a); c.fill_preserve()
            c.set_source_rgba(*INK, a * min(1, lw)); c.set_line_width(max(.6, lw)); c.stroke()
        self.q.append((z, d))
    def floor(self, col, y=0.0, size=400, bias=900, x0=None, x1=None):
        """ground (or a road strip x0..x1) cut into slices so it fades into the fog with distance"""
        a, b = -size if x0 is None else x0, size if x1 is None else x1; z = self.p[2] - 6; st = 5.0; i = 0
        while z < self.p[2] + size: self.quad([(a, y, z), (b, y, z), (b, y, z + st * 1.02), (a, y, z + st * 1.02)], col, 0, bias=bias + 500 - i); z += st; st *= 1.22; i += 1
    def box(self, x, y, z, w, h, d, col, lw=3, windows=None, bias=0.0):
        """x,z = centre, y = bottom. windows=(cols, rows, colour) draws lit windows on the sides"""
        c_ = rgb(col) if isinstance(col, str) else col; sh = lambda k: tuple(min(1, v * k) for v in c_)
        X0, X1, Y0, Y1, Z0, Z1 = x - w / 2, x + w / 2, y, y + h, z - d / 2, z + d / 2; px, py, pz = self.p
        F = []
        if pz < Z0: F.append(([(X0, Y0, Z0), (X1, Y0, Z0), (X1, Y1, Z0), (X0, Y1, Z0)], 1.0))
        if pz > Z1: F.append(([(X1, Y0, Z1), (X0, Y0, Z1), (X0, Y1, Z1), (X1, Y1, Z1)], 1.0))
        if px < X0: F.append(([(X0, Y0, Z1), (X0, Y0, Z0), (X0, Y1, Z0), (X0, Y1, Z1)], .78))
        if px > X1: F.append(([(X1, Y0, Z0), (X1, Y0, Z1), (X1, Y1, Z1), (X1, Y1, Z0)], .78))
        if py > Y1: F.append(([(X0, Y1, Z0), (X1, Y1, Z0), (X1, Y1, Z1), (X0, Y1, Z1)], 1.14))
        if py < Y0: F.append(([(X0, Y0, Z0), (X1, Y0, Z0), (X1, Y0, Z1), (X0, Y0, Z1)], .6))
        for P, k in F:
            self.quad(P, sh(k), lw, bias=bias)
            if windows and k <= 1.0 and k != .6:
                n, m, wc = windows; a, b, t_ = np.array(P[0]), np.array(P[1]) - P[0], np.array(P[3]) - P[0]
                for i in range(n):
                    for j in range(m):
                        if (i * 7 + j * 13 + int(abs(x) * 3 + z)) % 4 == 0: continue
                        u0, u1, v0, v1 = (i + .25) / n, (i + .75) / n, (j + .3) / m, (j + .78) / m
                        self.quad([tuple(a + b * u + t_ * v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], wc, 1.2, bias=bias - .15)
    def cyl(self, x, y, z, r, h, col, n=40, lw=2.5, top='#c9d0d6', level=None, level_col='#20252e', rings=0):
        """tank / pillar / silo. level=0..1 shows liquid through a cutaway gauge on the front"""
        A = [2 * math.pi * i / n for i in range(n + 1)]; c_ = rgb(col) if isinstance(col, str) else col; px, _, pz = self.p
        z0 = math.dist(self.p, (x, y, z)); B = []
        for a0, a1 in zip(A, A[1:]):
            am = (a0 + a1) / 2
            if (px - x) * math.cos(am) + (pz - z) * math.sin(am) < r: continue
            k = .72 + .34 * max(0, math.cos(am + 2.2)); P = [(x + r * math.cos(a), yy, z + r * math.sin(a)) for a, yy in ((a0, y), (a1, y), (a1, y + h), (a0, y + h))]
            B.append((P, tuple(min(1, v * k) for v in c_)))
        pts = [self.project((x + r * math.cos(a), y + yy * h, z + r * math.sin(a))) for yy in (0, 1) for a in A]
        if any(p is None for p in pts): return
        S = [[self.project(q) for q in P] for P, _ in B]; T = [self.project((x + r * math.cos(a), y + h, z + r * math.sin(a))) for a in A[:-1]]
        ga = math.atan2(pz - z, px - x); gz = [self.project((x + r * 1.01 * math.cos(ga + s * .16), y + h * v, z + r * 1.01 * math.sin(ga + s * .16))) for s, v in ((-1, .1), (1, .1), (1, .9), (-1, .9))]
        cols = [self._mix(q, z0) for _, q in B]; tc = self._mix(top, z0); above = self.p[1] > y + h; lw = max(.8, min(lw, lw * 14 / z0))
        RG = [[self.project((x + r * math.cos(a), y + h * (i + 1) / (rings + 1), z + r * math.sin(a))) for a in A if (px - x) * math.cos(a) + (pz - z) * math.sin(a) >= r] for i in range(rings)]
        def d(c):
            for P, q in zip(S, cols): poly(c, [p[:2] for p in P]); c.set_source_rgb(*q); c.fill_preserve(); c.set_line_width(1); c.stroke()
            hull = cv2.convexHull(np.float32([p[:2] for P in S for p in P]))[:, 0]
            poly(c, [tuple(map(float, p)) for p in hull]); c.set_source_rgb(*INK); c.set_line_width(lw * 1.6); c.stroke()
            for R in RG:
                for i, p in enumerate(R): (c.line_to if i else c.move_to)(*p[:2])
                c.set_source_rgba(*INK, .35); c.set_line_width(lw); c.stroke()
            if above: poly(c, [p[:2] for p in T]); fs(c, tc, lw * 1.3)
            if level is not None and all(gz):
                a_, b_, c2, d_ = [p[:2] for p in gz]; mx = lambda p, q, k: (lerp(p[0], q[0], k), lerp(p[1], q[1], k))
                poly(c, [a_, b_, c2, d_]); fs(c, (.93, .95, .97), lw)
                poly(c, [a_, b_, mx(b_, c2, clamp(level)), mx(a_, d_, clamp(level))]); fs(c, rgb(level_col), lw)
        self.q.append((z0, d))
    def surface(self, fn, xr, zr, n=22, height=1.0, cols=('#2b6cb0', '#4fb3a5', '#f4d35e', '#e8623a'), lw=1.2, vmax=None, clip=None):
        """y = height * fn(x, z) as a coloured mesh: loss landscapes, probability hills, reservoir tops.
        cols run low -> high. clip = highest fn value drawn (keeps steep bowls readable)"""
        X = np.linspace(*xr, n + 1); Z = np.linspace(*zr, n + 1); V = np.array([[fn(x, z) for x in X] for z in Z], float); lo, hi = V.min(), (vmax or clip or V.max()); C_ = [rgb(q) for q in cols]
        for j in range(n):
            for i in range(n):
                q = (V[j, i], V[j, i + 1], V[j + 1, i + 1], V[j + 1, i])
                if clip is not None and min(q) > clip: continue
                q = [min(v, clip) if clip is not None else v for v in q]; k = clamp((sum(q) / 4 - lo) / max(1e-9, hi - lo)) * (len(C_) - 1); a = min(int(k), len(C_) - 2); sh = .92 + .08 * ((i + j) % 2)
                col = tuple(lerp(u, v, k - a) * sh for u, v in zip(C_[a], C_[a + 1]))
                self.quad([(X[i], q[0] * height, Z[j]), (X[i + 1], q[1] * height, Z[j]), (X[i + 1], q[2] * height, Z[j + 1]), (X[i], q[3] * height, Z[j + 1])], col, lw, fog=False)
    def path(self, pts, col='#ffffff', lw=8, bias=-.5):
        """line through 3D points (a ball's trail, a pipeline route)"""
        S = [self.project(p) for p in pts]
        for a, b, p, q in zip(S, S[1:], pts, pts[1:]):
            if a and b: self.q.append((min(math.dist(self.p, p), math.dist(self.p, q)) + bias, lambda c, a=a, b=b: (line(c, *a[:2], *b[:2], lw + 5), line(c, *a[:2], *b[:2], lw, rgb(col)))))
    def ball(self, x, y, z, r=.2, col='#ff5a4a', bias=-1.0, draw=None):
        p = self.project((x, y + r, z))
        if not p: return
        def d(c):
            R_ = max(3, p[2] * r); c.arc(p[0], p[1], R_, 0, 2 * math.pi); c.set_source_rgb(*rgb(col)); c.fill_preserve(); shade(c, p[0], p[1], R_, .4); c.set_source_rgb(*INK); c.set_line_width(max(2, R_ * .1)); c.stroke()
            if draw: draw(c, p[0], p[1], R_)
        self.q.append((math.dist(self.p, (x, y, z)) + bias, d))
    def sprite(self, x, y, z, draw, size=1.0, bias=0.0):
        """stand any flat drawing in the 3D world. draw(c) uses pixels with feet at 0,0; size = metres per 345 px"""
        p = self.project((x, y, z))
        if not p or p[2] < .4: return
        k = p[2] * size / 345
        def d(c): c.save(); c.translate(p[0], p[1]); c.scale(k, k); draw(c); c.restore()
        self.q.append((math.dist(self.p, (x, y, z)) + bias, d))
    def label(self, s, org, ux, uy, size=1.0, col=INK, bias=-.3):
        """text painted on a wall. org = baseline start; ux, uy = 3D unit directions of the text"""
        o = self.project(org); a = self.project(tuple(org[i] + ux[i] for i in range(3))); b = self.project(tuple(org[i] + uy[i] for i in range(3)))
        if not (o and a and b): return
        def d(c):
            c.save(); c.transform(cairo.Matrix((a[0] - o[0]) / 100, (a[1] - o[1]) / 100, (o[0] - b[0]) / 100, (o[1] - b[1]) / 100, o[0], o[1]))
            text(c, s, 0, 0, size * 100, rgb(col) if isinstance(col, str) else col, align='l'); c.restore()
        self.q.append((math.dist(self.p, org) + bias, d))
    def flush(self, c):
        c.save(); screen(c); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for _, d in sorted(self.q, key=lambda q: -q[0]): c.new_path(); d(c)
        c.restore(); self.q = []

# ================================================================== faces and actors
def shade(c, cx, cy, r, a=.22):
    """soft form shadow inside the current path (call right after building it, keeps the path)"""
    g = cairo.RadialGradient(cx - r * .35, cy - r * .45, r * .2, cx, cy, r * 1.35)
    g.add_color_stop_rgba(0, 1, 1, 1, a * .7); g.add_color_stop_rgba(.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, a * 1.5)
    c.set_source(g); c.fill_preserve()

def face(c, x, y, r, gaze=(0, 0), lid=0.0, brow=0.0, mouth=0.0, smile=0.3, blink=False, turn=0.0, skin='#ffffff',
         eye=.27, sweat=0.0):
    """Expressive face for ANY object (barrel, coin, bank, planet). r = half width of the face area.
    gaze -1..1 each way, lid 0 open..1 shut, brow -1 worried..1 angry, smile -1..1, mouth 0..1 open, turn -1..1"""
    c.new_path(); c.save(); c.translate(x + turn * r * .38, y); sq = 1 - abs(turn) * .25; c.scale(sq, 1); e = r * eye * 1.5
    for sd in (-1, 1):
        ex = sd * r * .42; k = 1 - .18 * max(0, sd * turn)
        c.save(); c.translate(ex, -r * .18); c.scale(k, 1)
        if blink: line(c, -e * .8, 0, e * .8, 0, r * .07)
        else:
            c.save(); c.scale(.86, 1); c.arc(0, 0, e, 0, 2 * math.pi); c.restore(); fs(c, (1, 1, 1), r * .055)
            c.save(); c.scale(.86, 1); c.arc(0, 0, e * .95, 0, 2 * math.pi); c.restore(); c.clip()
            gx, gy = gaze[0] * e * .4 + turn * e * .22, gaze[1] * e * .42
            c.arc(gx, gy, e * .5, 0, 2 * math.pi); fill(c, INK); c.arc(gx - e * .16, gy - e * .2, e * .15, 0, 2 * math.pi); fill(c, (1, 1, 1))
            if lid > 0:
                c.rectangle(-e * 1.2, -e * 1.2, e * 2.4, e * 2.1 * lid + e * .2); fs(c, rgb(skin), r * .05)
        c.restore()
        by = -r * .18 - e * 1.32 - abs(brow) * e * .05; t = brow * e * .42
        line(c, ex - e * .75, by + t * sd, ex + e * .75, by - t * sd, r * .085)
    m, my = clamp(mouth), r * .48; w = r * (.30 + .1 * abs(smile)) * (1 - .2 * m)
    if m > .06:
        if smile < -.05: c.translate(0, 2 * my + r * .42 * m); c.scale(1, -1)      # unhappy open mouth turns down
        c.move_to(-w, my - smile * r * .1); c.curve_to(-w * .5, my - r * .03, w * .5, my - r * .03, w, my - smile * r * .1)
        c.curve_to(w * .8, my + r * .5 * m + r * .05, -w * .8, my + r * .5 * m + r * .05, -w, my - smile * r * .1); c.close_path()
        fs(c, rgb('#5a1620'), r * .055)
        if m > .4 and smile >= -.05: c.save(); c.translate(0, my + r * .33 * m); c.scale(1, .5); c.arc(0, 0, w * .45, 0, 2 * math.pi); c.restore(); fill(c, rgb('#d8606a'))
    else:
        c.move_to(-w, my - smile * r * .12); c.curve_to(-w * .5, my + smile * r * .16, w * .5, my + smile * r * .16, w, my - smile * r * .12)
        c.set_source_rgb(*INK); c.set_line_width(r * .075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
    if sweat > 0: sweat_drops(c, x, y, r, sweat)

def sweat_drops(c, x, y, r, t):
    """t = seconds since the shock"""
    for i, a in enumerate((-2.5, -2.0, -1.1, -.6)):
        k = (t * 1.5 + i * .23) % 1; d = r * (1.15 + .7 * k); px, py = x + math.cos(a) * d, y + math.sin(a) * d * .9 + 60 * k * k
        c.save(); c.translate(px, py); c.rotate(a + math.pi / 2); c.move_to(0, -r * .13); c.curve_to(r * .1, 0, r * .07, r * .1, 0, r * .1)
        c.curve_to(-r * .07, r * .1, -r * .1, 0, 0, -r * .13); fs(c, rgb('#bfe6ff'), 3, 1 - k); c.restore()

def limb(c, x0, y0, x1, y1, bend=1, L=62, lw=15, col=INK, hand=None, hr=12):
    """two-bone arm or leg that really reaches (x1,y1), with an elbow. bend = +1 / -1 picks the elbow side"""
    dx, dy = x1 - x0, y1 - y0; d = max(1e-3, math.hypot(dx, dy)); m = min(d, 2 * L * .999)
    x1, y1 = x0 + dx / d * m, y0 + dy / d * m; h = math.sqrt(max(0, L * L - m * m / 4))
    ex, ey = (x0 + x1) / 2 - dy / d * h * bend, (y0 + y1) / 2 + dx / d * h * bend
    for w, q in ((lw, INK), (lw * .52, rgb(col) if isinstance(col, str) else col)):
        c.move_to(x0, y0); c.curve_to(lerp(x0, ex, .85), lerp(y0, ey, .85), lerp(x1, ex, .85), lerp(y1, ey, .85), x1, y1)
        c.set_source_rgb(*q); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if hand: c.arc(x1, y1, hr, 0, 2 * math.pi); fs(c, rgb(hand), 4)
    return x1, y1

HANDS = dict(rest=((-62, -92), (62, -92)), shrug=((-118, -190), (118, -190)), point=((-62, -92), (150, -205)), up=((-96, -310), (96, -310)),
             hips=((-58, -120), (58, -120)), think=((-30, -130), (34, -222)), hold=((-30, -140), (34, -140)), stop=((-62, -92), (112, -225)),
             wave=((-62, -92), (104, -300)), facepalm=((-62, -92), (14, -285)))

def pose(t, track, dt=.28):
    """Blend between named poses with anticipation: pose(tg, [(0,'rest'),(3.2,'shrug'),(5,'point')]) -> hands"""
    cur = prev = track[0]
    for p in track:
        if t >= p[0]: prev, cur = cur, p
    a, b = HANDS[prev[1]] if isinstance(prev[1], str) else prev[1], HANDS[cur[1]] if isinstance(cur[1], str) else cur[1]
    k = anticipate((t - cur[0]) / dt) if cur is not prev else 1
    w = 10 * math.sin(t * 14) if cur[1] == 'wave' and k > .9 else 0
    return tuple((lerp(p[0], q[0], k) + (w if i else 0), lerp(p[1], q[1], k)) for i, (p, q) in enumerate(zip(a, b)))

def actor(c, x, y, s=1.0, look=None, hands=None, turn=0.0, gaze=(0, 0), brow=0.0, lid=0.0, mouth=0.0, smile=.2, blink=False, lean=0.0,
          squash=0.0, walk=0.0, sweat=0.0, held=None, nod=0.0):
    """The acted version of person(): elbows, reaching hands, head turns, eyelids, brows, weight.
    look: dict with the same keys as person(): skin shirt jacket tie pants hair style glasses beard hat robe
    hands: ((lx,ly),(rx,ry)) from pose(). turn -1 left..1 right. squash >0 flatter, <0 taller (use wobble()).
    held(c, x, y): drawn at the right hand. Feet at x,y; about 345 px tall at s=1."""
    L = dict(skin='#f2c9a0', shirt='#f4f1ea', jacket='#2c3e63', tie=None, pants='#22222a', hair='#2a1d16', style='short', glasses=False, beard=None, hat=None, robe=None)
    L.update(look or {}); t = E.TNOW; hands = hands or HANDS['rest']; top = rgb(L['robe'] or L['jacket'] or L['shirt']); sk = rgb(L['skin'])
    c.new_path(); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.save(); c.scale(1 + squash * .5, .17); c.arc(0, 0, 72, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), .25)
    ph = t * 9 + x * .01; hop = abs(math.sin(ph)) * 12 * walk; br = math.sin(t * 2.2 + x * .013)
    for i, sd in enumerate((-1, 1)):
        sw = math.sin(ph + i * math.pi) * walk; limb(c, sd * 17, -78 - hop, sd * 19 + sw * 44, -4 - max(0, math.cos(ph + i * math.pi)) * 22 * walk, -1, 41, 14, L['pants'])
        fx, fy = sd * 19 + sw * 44, -4 - max(0, math.cos(ph + i * math.pi)) * 22 * walk
        c.save(); c.translate(fx + 7 * (turn or .4 * sd), fy); c.scale(1, .5); c.arc(0, 0, 15, 0, 2 * math.pi); c.restore(); fs(c, (.12, .11, .12), 3)
    c.translate(0, -70 - hop); c.rotate(lean); c.scale(1 + squash * .45 + br * .006, 1 - squash + br * .008); c.translate(0, 70)
    if L['style'] == 'long': rr(c, -84, -318, 168, 178, 46); fs(c, rgb(L['hair']), 5)      # long hair hangs behind the body
    far = 0 if turn > 0 else 1
    def arm(i):
        sd = -1 if i == 0 else 1; hx, hy = hands[i]; hy += br * 2
        return limb(c, sd * 40, -178, hx, hy, -sd if hy > -165 else sd, 66, 16, top, L['skin'])
    if abs(turn) > .3: arm(far)
    if L['robe']: poly(c, [(-44, -205), (44, -205), (64, -6), (-64, -6)])
    else: c.save(); c.translate(0, -135); c.scale(1, 1.42); c.arc(0, 0, 52, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*top); c.fill_preserve(); shade(c, 0, -135, 70); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if L['jacket'] and not L['robe']:
        o = turn * 16; poly(c, [(-17 + o, -203), (o, -142), (17 + o, -203)]); fs(c, rgb(L['shirt']), 3)
        if L['tie']: poly(c, [(-6 + o, -198), (6 + o, -198), (8 + o, -150), (o, -138), (-8 + o, -150)]); fs(c, rgb(L['tie']), 3)
    hp = []
    for i in (0, 1):
        if not (abs(turn) > .3 and i == far) and hands[i][1] > -235: hp.append((i, arm(i)))
    # ---- head
    hy = -272; c.save(); c.translate(0, hy + 60); c.rotate(nod + .03 * math.sin(t * 1.3 + x * .007) + (.035 * math.sin(t * 8) if mouth > .1 else 0) - lean * .5); c.translate(0, -(hy + 60))
    ha, st = rgb(L['hair']), L['style']
    if st == 'bun': c.arc(-turn * 30, hy - 84, 28, 0, 2 * math.pi); fs(c, ha, 4)
    if st == 'curly':
        for k in range(10): a = math.pi * (.95 + k / 9 * 1.1); c.arc(math.cos(a) * 66, hy + math.sin(a) * 66, 24, 0, 2 * math.pi); fs(c, ha, 4)
    c.arc(0, hy, 74, 0, 2 * math.pi); c.set_source_rgb(*sk); c.fill_preserve(); shade(c, 0, hy, 74, .16); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(-math.copysign(78 - abs(turn) * 26, turn) if abs(turn) > .3 else 74, hy + 8, 11, 0, 2 * math.pi)
    if abs(turn) > .3: fs(c, sk, 4)
    else: c.new_path()
    c.save(); c.arc(0, hy, 71, 0, 2 * math.pi); c.clip()
    if L['beard']:
        c.move_to(-80, hy + 4); c.curve_to(-40 + turn * 30, hy + 26, 40 + turn * 30, hy + 26, 80, hy + 4); c.line_to(80, hy + 90); c.line_to(-80, hy + 90); c.close_path(); fill(c, ha, .3 if L['beard'] == 'stubble' else 1)
    if st in ('short', 'slick', 'bob', 'long', 'bun', 'curly'):
        q = -30 if st != 'slick' else -44
        c.move_to(-90, hy - 2); c.curve_to(-50 + turn * 46, hy + q - 12, 30 + turn * 46, hy + q - 22, 90, hy - 2); c.line_to(90, hy - 100); c.line_to(-90, hy - 100); c.close_path(); fs(c, ha, 5)
    c.restore(); c.arc(0, hy, 74, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if st == 'bald':
        for sd in (-1, 1): c.arc(sd * 70, hy + 4, 15, 0, 2 * math.pi); fs(c, ha, 3)
    # dot eyes keep the house look; lids, brows and gaze do the acting
    fx = turn * 34
    for sd in (-1, 1):
        ex, ey = fx + sd * 25 * (1 - .2 * abs(turn)) + gaze[0] * 5, hy - 2 + gaze[1] * 5
        if L['glasses']: c.arc(ex, ey, 20, 0, 2 * math.pi); fill(c, (1, 1, 1), .55)
        if blink or lid > .85: line(c, ex - 8, ey, ex + 8, ey, 4.5)
        else:
            c.arc(ex, ey, 7.5, 0, 2 * math.pi); fill(c, INK); c.arc(ex - 2, ey - 2.6, 2.2, 0, 2 * math.pi); fill(c, (1, 1, 1))
            if lid > .05: c.rectangle(ex - 10, ey - 10, 20, 17 * lid); fill(c, sk); line(c, ex - 9, ey - 10 + 17 * lid, ex + 9, ey - 10 + 17 * lid, 4)
        tb = brow * 7; by = ey - 25 - abs(brow) * 1.5 - (6 if brow < -.6 else 0); line(c, ex - 12, by + tb * sd, ex + 12, by - tb * sd, 5)
        if L['glasses']: c.arc(ex, ey, 20, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .0); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if L['glasses']: line(c, fx - 6, hy - 3, fx + 6, hy - 3, 4)
    c.save(); c.translate(fx, hy + 8); _mouth(c, mouth, smile); c.restore()
    _hat(c, L['hat'], hy)
    c.restore()
    if sweat > 0: sweat_drops(c, 0, hy, 74, sweat)
    for i in (0, 1):
        if hands[i][1] <= -235 and not (abs(turn) > .3 and i == far): hp.append((i, arm(i)))
    if held:
        P = dict(hp); h = P.get(1, hands[1]); held(c, *h); c.arc(h[0], h[1], 12, 0, 2 * math.pi); fs(c, sk, 4)
    c.restore()

def _mouth(c, m, smile):
    if m > .07:
        w = 15 - 4 * m
        if smile < -.25: c.translate(0, 46 + 24 * m); c.scale(1, -1)
        c.move_to(-w, 22 - smile * 4); c.curve_to(-w * .5, 20, w * .5, 20, w, 22 - smile * 4); c.curve_to(w, 24 + 30 * m, -w, 24 + 30 * m, -w, 22 - smile * 4)
        c.close_path(); fs(c, rgb('#5a1620'), 4)
    else:
        c.move_to(-15, 26 - smile * 7); c.curve_to(-7, 26 + smile * 9, 7, 26 + smile * 9, 15, 26 - smile * 7); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()

def _hat(c, hat, hy):
    if hat == 'hardhat': c.arc(0, hy - 22, 79, math.pi, 2 * math.pi); c.close_path(); fs(c, rgb('#f2b632'), 5); rr(c, -94, hy - 30, 188, 15, 7); fs(c, rgb('#e0a21f'), 4)
    elif hat == 'visor': rr(c, -78, hy - 42, 156, 20, 9); fs(c, rgb('#2f7d4f'), 4); poly(c, [(-40, hy - 24), (72, hy - 24), (96, hy - 6), (-20, hy - 10)]); fs(c, rgb('#3f9a63'), 4)
    elif hat == 'cap': c.arc(0, hy - 20, 77, math.pi, 2 * math.pi); c.close_path(); fs(c, rgb('#c8312c'), 5); rr(c, 10, hy - 30, 100, 14, 7); fs(c, rgb('#a82622'), 4)

def crowd(c, x0, y0, w, rows, cols, s=.28, seed=1, jump=0.0, colors=('#c8463c', '#3b6ea5', '#e0a63a', '#4b8b5a', '#7a4f8f', '#e9e4d8')):
    """cheap living crowd: hundreds of tiny people that shuffle, or jump with jump>0"""
    r = np.random.default_rng(seed); sk = ('#f2c9a0', '#8a5a3c', '#c68e63', '#5a3a28'); t = E.TNOW
    for j in range(rows):
        for i in range(cols):
            a, b, q = r.uniform(), int(r.integers(len(colors))), int(r.integers(4)); k = s * (1 + .12 * j)
            x = x0 + (i + .5 + .5 * (j % 2) + (a - .5) * .4) * w / cols; y = y0 + j * 120 * s - abs(math.sin(t * (6 + 3 * a) + a * 9)) * 60 * k * jump - 2 * math.sin(t * 2 + a * 9)
            c.save(); c.translate(x, y); c.scale(k, k); c.save(); c.scale(1, 1.3); c.arc(0, -40, 44, 0, 2 * math.pi); c.restore(); fs(c, rgb(colors[b]), 7)
            c.arc(0, -135, 46, 0, 2 * math.pi); fs(c, rgb(sk[q]), 7); c.arc(0, -138, 46, math.pi * 1.05, math.pi * 1.95); c.close_path(); fill(c, (.14, .1, .08)); c.restore()

def acted(c, x, y, s=1.0, skin='#f2c9a0', shirt='#3b5b8c', pants='#2b2b33', hair='#2a1d16', style='short', hat=None, beard=None, glasses=False,
          sunglasses=False, mouth=0.0, armL=0.15, armR=-0.15, tie=None, jacket=None, robe=None, flip=False, blink=False, headrot=0.0, walk=0.0, prop=None, mood='neutral', **k):
    """Same call as engine.person(), drawn by actor(): swap person( for acted( and an old character gets elbows, weight and eyebrows.
    Extra: turn gaze lid lean squash sweat. Arm angles mean the same as before, so pointing code keeps working."""
    look = dict(skin=skin, shirt=shirt, pants=pants, hair=hair, style=style, hat=hat, beard=beard, glasses=glasses, tie=tie, jacket=jacket, robe=robe)
    hands = tuple((sd * (40 + math.sin(a) * r), -178 + math.cos(a) * r) for sd, a in ((-1, armL), (1, armR)) for r in (118 if abs(a) > 2 else 86,))      # raised arms stretch
    brow, smile = dict(neutral=(0, .15), happy=(0, .9), worried=(-1, -.45), angry=(1, -.5), shocked=(-1, -.2)).get(mood, (0, .15))
    c.new_path(); c.save(); c.translate(x, y)
    if flip: c.scale(-1, 1)
    actor(c, 0, 0, s, look, hands, brow=k.pop('brow', brow), smile=k.pop('smile', smile), mouth=max(mouth, .75 if mood == 'shocked' else 0), blink=blink, walk=walk, nod=headrot, held=prop, **k)
    c.restore(); c.new_path()

# ================================================================== props with weight
def swing_tag(c, x, y, label, t, drop=500, col='#f0dca0', size=76, string=70, spin=True):
    """Price tag that falls in on a string, swings and spins on its cord. t = seconds since it starts falling"""
    if t <= 0: return
    yy = y - drop * (1 - ease_in(t / .22)) if t < .22 else y - abs(wobble(t - .22, 26, 1.8, 6)); u = t - .22
    c.save(); c.translate(x, yy); c.rotate(wobble(u, .5, 1.3, 1.5)); line(c, 0, -string if u > 0 else -900, 0, 0, 4)
    k = math.cos(2 * math.pi * 1.0 * math.exp(-3.2 * u)) if u < 1.2 else math.cos(.25 * math.sin(u * 1.7)) if spin and u > 0 else 1.0; k = math.copysign(max(.08, abs(k)), k)
    tw = text_width(c, label, size) + 70; c.scale(abs(k), 1)
    poly(c, [(-tw / 2 + 24, 0), (tw / 2 - 24, 0), (tw / 2, 26), (tw / 2, 136), (-tw / 2, 136), (-tw / 2, 26)]); fs(c, rgb(col) if k > 0 else tuple(v * .82 for v in rgb(col)), 6)
    c.arc(0, 22, 9, 0, 2 * math.pi); fs(c, (.3, .25, .2), 4)
    if k > 0: text(c, label, 0, 76 + size * .36, size, INK)
    c.restore()

def odometer(c, x, y, value, digits=4, size=90, prefix='$', neg=False, decimals=0, bg='#17181c', col='#f6f1e2'):
    """Rolling number wheels (lift display, meter, scoreboard). Animate value with keys(); digits really roll."""
    cw, ch = size * .72, size * 1.25; n = digits + decimals; v = abs(value) * 10 ** decimals
    tot = cw * (n + len(prefix) + (1 if neg or value < 0 else 0)) + (cw * .4 if decimals else 0); x0 = x - tot / 2
    rr(c, x0 - 22, y - ch / 2 - 18, tot + 44, ch + 36, 16); fs(c, rgb('#e2b23c'), 6); px = x0
    for ch_ in (('-' if value < 0 else ('-' if neg else '')) + prefix): text(c, ch_, px + cw / 2, y + size * .33, size, INK); px += cw
    for i in range(n):
        if decimals and i == digits: c.arc(px + cw * .2, y + size * .3, 7, 0, 2 * math.pi); fill(c, INK); px += cw * .4
        p = 10 ** (n - 1 - i); q = v / p; d = math.floor(q + 1e-9) % 10; fr = q - math.floor(q + 1e-9)
        roll = smooth((fr - (1 - 1 / p * 1.0)) * p) if p > 1 else fr; roll = roll if (p > 1 and fr > 1 - 1 / p) or p == 1 else 0
        c.save(); rr(c, px + 3, y - ch / 2, cw - 6, ch, 8); c.set_source_rgb(*rgb(bg)); c.fill_preserve(); c.clip()
        for k in (0, 1): text(c, str((d + k) % 10), px + cw / 2, y + size * .33 - (roll - k) * ch, size, rgb(col))
        g = cairo.LinearGradient(0, y - ch / 2, 0, y + ch / 2); g.add_color_stop_rgba(0, 0, 0, 0, .7); g.add_color_stop_rgba(.35, 0, 0, 0, 0); g.add_color_stop_rgba(.65, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .7)
        c.set_source(g); c.paint(); c.restore(); px += cw

def corkboard(c, x, y, w, h):
    rr(c, x - 26, y - 26, w + 52, h + 52, 10); fs(c, rgb('#6b4526'), 7); c.rectangle(x, y, w, h); fs(c, rgb('#c08a4e'), 4)
    r = np.random.default_rng(8)
    for _ in range(int(w * h / 5200)): a, b = r.uniform(), r.uniform(); c.arc(x + a * w, y + b * h, r.uniform(1.5, 3.5), 0, 2 * math.pi); fill(c, rgb('#8d5f30') if a > b else rgb('#dcae76'), .5)

def pin_note(c, x, y, w, h, t, lines=(), draw=None, paper='#fbf6e6', rot=-.04, size=48, seed=1, col=INK):
    """Torn note slapped onto the board at t=0: lands big, shrinks, wobbles on its pin. draw(c): picture instead of text"""
    if t <= 0: return
    k = 1 + .5 * (1 - snap(t / .25)); r = np.random.default_rng(seed)
    c.save(); c.translate(x, y - h / 2 + 18); c.rotate(rot + wobble(t - .1, .09, 2.4, 4)); c.scale(k, k); c.translate(0, h / 2 - 18)
    E_ = []; n = 9
    for (a0, b0), (a1, b1) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
        for i in range(n): E_.append((lerp(a0, a1, i / n) * w / 2 + r.uniform(-4, 4), lerp(b0, b1, i / n) * h / 2 + r.uniform(-4, 4)))
    c.translate(7, 9); poly(c, E_); fill(c, (0, 0, 0), .28); c.translate(-7, -9); poly(c, E_); fs(c, rgb(paper), 4)
    if draw: c.save(); c.rectangle(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28); c.clip(); draw(c); c.restore()
    for i, s in enumerate(lines): text(c, s, 0, (i - (len(lines) - 1) / 2) * size * 1.1 + size * .33, size, rgb(col) if isinstance(col, str) else col)
    c.arc(0, -h / 2 + 16, 11, 0, 2 * math.pi); fs(c, rgb('#d23b34'), 4); c.restore()

def red_string(c, pts, k, sag=40, col='#c9302c'):
    """string pulled from pin to pin as k goes 0..1"""
    n = len(pts) - 1
    for i in range(n):
        q = clamp(k * n - i)
        if q <= 0: break
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]; N = 18
        for j in range(int(N * q) + 1):
            u = j / N; (c.line_to if j else c.move_to)(lerp(x0, x1, u), lerp(y0, y1, u) + sag * 4 * u * (1 - u) * (1 + .8 * (1 - q)))
        c.set_source_rgb(*rgb(col)); c.set_line_width(5); c.stroke()

def word_card(c, t, words, y=None, size=88, col=(1, 1, 1), punch=None):
    """Black card typed at the speed of the voice. words=[(word, t_spoken)]; the letters of each word
    appear while it is being said. punch = index from which words turn yellow. Slow 3% push keeps it alive."""
    c.save(); screen(c); c.set_source_rgb(0, 0, 0); c.paint(); k = 1 + .03 * smooth((t - words[0][1]) / 3)
    c.translate(W / 2, H / 2); c.scale(k, k); sp = text_width(c, 'n', size) * .75; rows = [[]]; x = 0
    wd = [text_width(c, w, size) + sp for w, _ in words]; tot = sum(wd); one = tot < W * .8; cut = punch if punch and not one else 0
    part = lambda i: (wd[cut:] if i >= cut else wd[:cut]); lim_ = lambda i: W * .8 if sum(part(i)) < W * .8 else sum(part(i)) / math.ceil(sum(part(i)) / (W * .76)) * 1.24
    for i, (w, tw) in enumerate(words):                                # balanced rows; a punch line starts its own row
        ww = text_width(c, w, size)
        if x and (x + ww > lim_(i) or (i == punch and not one)): rows.append([]); x = 0
        rows[-1].append((i, w, tw, ww)); x += ww + sp
    for j, R in enumerate(rows):
        px = -(sum(r[3] for r in R) + sp * (len(R) - 1)) / 2; yy = (j - (len(rows) - 1) / 2) * size * 1.25 + size * .3
        for i, w, tw, ww in R:
            nx = words[i + 1][1] if i + 1 < len(words) else tw + .3; n = math.ceil(len(w) * clamp((t - tw) / max(.05, min(nx - tw, .35)))) if t >= tw else 0
            if n: text(c, w[:n], px, yy, size, rgb('#ffd84d') if punch is not None and i >= punch else col, align='l')
            px += ww + sp
    c.restore()

def quote_card(c, x, y, w, who, lines, date, t, accent='#2b6cb0'):
    """Real, short, sourced quote as a plain post/letter card. Springs up from below."""
    if t <= 0: return
    h = 150 + 62 * len(lines); c.save(); c.translate(x, y + 300 * (1 - min(1.2, spring(t, 1.5, 7)))); c.rotate(wobble(t, .03, 2, 4))
    rr(c, -w / 2 + 8, -h / 2 + 10, w, h, 20); fill(c, (0, 0, 0), .3); rr(c, -w / 2, -h / 2, w, h, 20); fs(c, (1, 1, 1), 5)
    c.arc(-w / 2 + 52, -h / 2 + 52, 26, 0, 2 * math.pi); fs(c, rgb(accent), 4); text(c, who, -w / 2 + 94, -h / 2 + 66, 42, INK, align='l')
    for i, s in enumerate(lines): text(c, s, -w / 2 + 34, -h / 2 + 134 + i * 62, 52, INK, align='l')
    text(c, date, -w / 2 + 34, h / 2 - 20, 32, (.5, .5, .5), align='l'); c.restore()

# ================================================================== voice, timeline, sound
SR = 44100
def load_wav(path):
    """any audio file -> mono float array at 44.1 kHz"""
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768
def trim(a, th=.012, pad=.03):
    i = np.where(np.abs(a) > th)[0]; p = int(pad * SR); return a[max(0, i[0] - p):i[-1] + p] if len(i) else a

class Timeline:
    """lines = [dict(id=, who=, audio=array, gap=seconds after)]. Cuts go in the breath: cut(id) is 0.08 s before the voice."""
    GAP = dict(tight=.12, line=.21, beat=.5, card=.65, chapter=2.6)
    def __init__(self, lines, lead=.35, tail=1.2):
        t = lead; self.L = {}; self.order = []
        for l in lines:
            d = len(l['audio']) / SR; g = l.get('gap', 'line'); self.L[l['id']] = dict(l, t0=t, t1=t + d); self.order.append(l['id']); t += d + (self.GAP[g] if isinstance(g, str) else g)
        self.end = t + tail
        for l in self.L.values():                                     # loudness envelope per 1/60 s drives the mouth
            a = np.abs(l['audio']); n = SR // 60; m = len(a) // n; e = a[:m * n].reshape(m, n).mean(1) if m else np.zeros(1)
            l['env'] = np.convolve(e / (np.percentile(e, 95) + 1e-6), [.25, .5, .25], 'same')
    def cut(self, id): return max(0, self.L[id]['t0'] - .08)
    def at(self, id, frac): l = self.L[id]; return lerp(l['t0'], l['t1'], frac)
    def mouth(self, who, tg):
        """0..1 opening that follows the real voice. Use in actor(mouth=...) and face(mouth=...)"""
        for l in self.L.values():
            if l['who'] == who and l['t0'] <= tg < l['t1']:
                e = l['env']; return clamp(float(e[min(len(e) - 1, int((tg - l['t0']) * 60))]) * .95 - .06)
        return 0.0
    def words(self, id, txt):
        """[(word, time)] spread by length with extra room after punctuation. Good to about 0.1 s"""
        l = self.L[id]; ws = txt.split(); wt = [len(w) + 1.5 + (3 if w[-1] in ',.;:?!' else 0) for w in ws]; tot = sum(wt); t = 0; o = []
        for w, k in zip(ws, wt): o.append((w, lerp(l['t0'], l['t1'], t / tot))); t += k
        return o

def _n(d): return np.arange(int(d * SR)) / SR
def _noise(d, seed=0): return np.random.default_rng(seed).normal(0, 1, int(d * SR))
def _lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def _swoosh(d=.38, seed=3, lo=70, hi=12):
    x = _noise(d, seed); k = np.linspace(0, 1, len(x)); return (_lp(x, lo) * 3 * (1 - k) + _lp(x, hi) * k) * np.sin(np.pi * k) ** 2 * .7
def _hit(f, d, dec, nz=.3): x = _n(d); return (np.sin(2 * np.pi * f * np.exp(-x * 7) * x) + nz * _lp(_noise(d, 4), 8) * np.exp(-x / .02)) * np.exp(-x / dec)
def _bell(f, d=1.4): x = _n(d); return sum(a * np.sin(2 * np.pi * f * m * x) * np.exp(-x * q) for a, m, q in ((.5, 1, 3), (.3, 2.76, 5), (.15, 5.4, 9))) * .5
SFX = dict(
    swoosh=lambda: _swoosh(), whip=lambda: _swoosh(.24, 5, 30, 5) * 1.3, thunk=lambda: _hit(150, .4, .07) * .9, boom=lambda: _hit(75, 1.1, .3, .5) * 1.1,
    paper=lambda: (_noise(.3, 6) - _lp(_noise(.3, 6), 9)) * np.abs(np.sin(_n(.3) * 48)) * np.exp(-_n(.3) * 9) * .3,
    tear=lambda: (_noise(.5, 7) - _lp(_noise(.5, 7), 6)) * (.4 + .6 * np.abs(np.sin(_n(.5) * 130))) * np.minimum(1, _n(.5) * 9) * np.exp(-_n(.5) * 3) * .35,
    key=lambda: (_noise(.035, 8)) * np.exp(-_n(.035) / .006) * .16, ratchet=lambda: np.tile(_noise(.05, 9) * np.exp(-_n(.05) / .005), 8) * .16,
    bell=lambda: _bell(880), register=lambda: np.concatenate([_hit(300, .09, .03), _bell(1500, 1.0) * .8]), pop2=lambda: np.sin(2 * np.pi * (380 + 2600 * _n(.09)) * _n(.09)) * np.exp(-_n(.09) / .03) * .4,
    riser=lambda: _lp(_noise(1.2, 10), 14) * np.linspace(0, 1, int(1.2 * SR)) ** 3 * 1.3, down=lambda: np.sin(2 * np.pi * np.cumsum(520 * np.exp(-_n(.9) * 2.2)) / SR) * np.exp(-_n(.9) * 2) * .3,
    flood=lambda: _lp(_noise(.95, 11), 5) * np.sin(np.pi * np.linspace(0, 1, int(.95 * SR))) * .5, boing=lambda: np.sin(2 * np.pi * (170 + 60 * np.sin(2 * np.pi * 9 * _n(.5)) * np.exp(-_n(.5) * 5)) * _n(.5)) * np.exp(-_n(.5) * 6) * .4)

def mixdown(tl, events, path, mood='tense', bpm=92, seed=0, music=.5, duck=.55, music_wav=None, silence=()):
    """Voice + music that ducks under it + effects -> finished stereo wav.
    events [(time, name, gain)] (names from SFX above or the engine's). silence [(t0,t1)] drops the music for a punch line."""
    N = int(tl.end * SR); v = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    for l in tl.L.values(): i = int(l['t0'] * SR); a = l['audio'][:N - i]; v[i:i + len(a)] += a / (np.abs(a).max() + 1e-6) * .8
    old = dict(pop=E.sfx_pop, ding=E.sfx_ding, thud=E.sfx_thud, tick=E.sfx_tick, whoosh=E.sfx_whoosh); R = np.random.default_rng(seed)
    for t, name, g in events:
        s = (SFX.get(name) or old[name])(); p = R.uniform(.94, 1.06); s = np.interp(np.arange(0, len(s) - 1, p), np.arange(len(s)), s)   # tiny pitch change, never the same twice
        i = int(max(0, t) * SR); n = min(len(s), N - i)
        if n > 0: fx[i:i + n] += g * s[:n]
    m = load_wav(music_wav) if music_wav else groove(tl.end, mood, bpm, seed); m = np.resize(m, N).astype(np.float32); m /= np.abs(m).max() + 1e-6
    b = SR // 50; e = np.abs(v[:N // b * b]).reshape(-1, b).max(1) > .03; e = np.convolve(e, np.ones(14) / 14, 'same'); g = 1 - duck * np.repeat(e, b); g = np.concatenate([g, np.full(N - len(g), g[-1])])
    for a, z in silence: q = _n(tl.end)[:N]; g[:len(q)] *= 1 - np.clip(np.minimum((q - a) / .05, (z - q) / .25), 0, 1)
    f = np.clip(np.minimum(np.arange(N) / (.4 * SR), (N - np.arange(N)) / (1.0 * SR)), 0, 1); mus = m * g * music * .33 * f; d = int(.011 * SR)
    o = np.stack([v + fx * .75 + mus, v + fx * .75 + np.roll(mus, d)], 1); o = np.tanh(o * 1.1); o = o / np.abs(o).max() * .93
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype(np.int16).tobytes()); w.close()

def groove(dur, mood='tense', bpm=92, seed=0):
    """Plucky documentary groove (bass, pizzicato, brushed hat). New seed = new pattern, so no two videos share a bed."""
    R = np.random.default_rng(seed); N = int(dur * SR); m = np.zeros(N + SR, np.float32); s8 = 60 / bpm / 2
    P = dict(tense=[(45, 0), (45, 0), (41, 1), (43, 1)], warm=[(48, 1), (45, 0), (41, 1), (43, 1)], mystery=[(45, 0), (46, 1), (45, 0), (40, 1)], sad=[(45, 0), (41, 1), (48, 1), (43, 1)], epic=[(38, 0), (46, 1), (41, 1), (48, 1)])[mood]
    pat = [R.integers(0, 4) if R.random() < .62 else -1 for _ in range(16)]; bass = [1] + [int(R.random() < .3) for _ in range(7)]; bass[4] = 1; hz = lambda n: 440 * 2 ** ((n - 69) / 12)
    def pl(f, d, q): x = _n(d); return (np.sin(2 * np.pi * f * x) + .35 * np.sin(4 * np.pi * f * x) + .12 * np.sin(6 * np.pi * f * x)) * np.exp(-x * q) * np.minimum(1, x * 400)
    hat = (_noise(.05, 12) - _lp(_noise(.05, 12), 5)) * np.exp(-_n(.05) * 90)
    for i in range(int(dur / s8)):
        a = int(i * s8 * SR); root, maj = P[(i // 8) % 4]; ch = (12, 16 if maj else 15, 19, 24)
        def add(x, g): m[a:a + len(x)] += (g * x)[:len(m) - a]
        if bass[i % 8]: add(pl(hz(root - 12 + (12 if root < 43 else 0)), .5, 6), .55)
        if pat[i % 16] >= 0: add(pl(hz(root + ch[pat[i % 16]] + 12), .4, 11), .22)
        add(hat, .05 if i % 2 else .02)
    return m[:N]

# ================================================================== render that survives a stop
def render_parts(script, end, work, out, cmd='partx', part_s=15, workers=None, watch=(), env=None, tag='', retries=2):
    """Cut the film into short parts, run `python script <cmd> t0 t1 file` for each, join them into `out` (no sound).
    Finished parts are kept: run again after a crash, a flat battery or Ctrl+C and it continues. A part that fails is tried
    again by itself. Changing any file in `watch` starts fresh, unless you add --keep: then finished parts are reused as long
    as the voices and the timing are the same (use it when a fix only touches a part that is not rendered yet)."""
    import sys, os, hashlib, time, shutil
    code = hashlib.md5()
    for f in watch:
        if os.path.exists(f): code.update(open(f, 'rb').read())
    key = 'parts_' + hashlib.md5(f'{end:.4f}|{tag}|{part_s}'.encode()).hexdigest()[:6] + '_'; d = os.path.join(work, key + code.hexdigest()[:6]); os.makedirs(work, exist_ok=True)
    old = sorted((os.path.join(work, q) for q in os.listdir(work) if q.startswith('parts_') and os.path.join(work, q) != d), key=os.path.getmtime)
    if not os.path.isdir(d):
        same = [q for q in old if os.path.basename(q).startswith(key)]
        if same and '--keep' in sys.argv: d = same[-1]; old.remove(d); print('render: --keep, finished parts are reused although the code changed', flush=True)
        elif same: print('render: the code changed, so the picture starts again. (Add --keep to reuse the finished parts.)', flush=True)
    os.makedirs(d, exist_ok=True); n = int(round(end * FPS)); st = part_s * FPS; J = []; P = []
    for a in range(0, n, st): b = min(n, a + st); p = os.path.join(d, f'{a:06d}_{b:06d}.mp4'); P.append(p); J += [] if os.path.exists(p) else [(a, b, p, 0)]
    cpu = os.cpu_count() or 2; workers = workers or (max(1, min(6, cpu - 2)) if cpu > 3 else cpu); tot = sum(b - a for a, b, _, _ in J); done = 0; t0 = time.time(); run = []
    print(f'render: {end / 60:.1f} min of video, {len(P) - len(J)} of {len(P)} parts already done, {workers} at a time', flush=True)
    need = tot / FPS * .0006 + end * .0012 + .5                                       # GB: parts still to make, the joined film and the final film
    if free_gb(work) < need: print(f'WARNING: only {free_gb(work):.1f} GB free, this film may need about {need:.1f} GB. Free some space, but keep the folder {d}', flush=True)
    try:
        while J or run:
            while J and len(run) < workers:
                a, b, p, k = J.pop(0); tmp = p[:-4] + '.part.mp4'; run.append((subprocess.Popen([sys.executable, script, cmd, str(a / FPS), str(b / FPS), tmp], env=env), a, b, p, tmp, k))
            time.sleep(.2)
            for r in run[:]:
                q, a, b, p, tmp, k = r
                if q.poll() is None: continue
                run.remove(r)
                if q.returncode or not os.path.exists(tmp):
                    if k >= retries: raise SystemExit(f'Part {a / FPS:.0f}-{b / FPS:.0f} s failed {k + 1} times. Read the reason above, then run the same command again: {sum(os.path.exists(x) for x in P)} of {len(P)} parts are safe.')
                    print(f'  part {a / FPS:.0f}-{b / FPS:.0f} s failed, trying again ({k + 1} of {retries}), one at a time from now on', flush=True); workers = 1; J.insert(0, (a, b, p, k + 1)); continue
                os.replace(tmp, p); done += b - a; el = time.time() - t0; print(f'  {100 * done / max(1, tot):5.1f}%  about {el / done * (tot - done) / 60:.0f} min left', flush=True)
    finally:
        for r in run: r[0].terminate()
    lst = os.path.join(d, 'list.txt')
    with open(lst, 'w') as f: f.write(''.join(f"file '{os.path.basename(p)}'\n" for p in P))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)
    for q in old: shutil.rmtree(q, ignore_errors=True)                                 # parts of older versions only fill the disk
    return out

TR_SOUND = dict(push='swoosh', whip='whip', flip='whip', flood='flood', portal_in='swoosh', portal_out='swoosh', match='pop2', carry='swoosh', tear='tear', iris='down')

# ================================================================== QA
def qa_overlap(scenes, end, times, trans=(), ignore=(), bleed=True):
    """Flags text drawn over other text, and text running off the screen. Prints each problem, returns the count."""
    ot, bad = E.text, 0; box = []
    def spy(c, s, x, y, size, *a, **k):
        adv = ot(c, s, x, y, size, *a, **k); al = k.get('align', a[2] if len(a) > 2 else 'c'); x0 = x - (adv / 2 if al == 'c' else adv if al == 'r' else 0)
        q = [c.user_to_device(px, py) for px in (x0, x0 + adv) for py in (y - size * .55, y)]; xs, ys = [p[0] for p in q], [p[1] for p in q]
        if len(s.strip()) > 1 and k.get('a', 1) > .3: box.append((s, min(xs), min(ys), max(xs), max(ys)))
        return adv
    E.text = spy
    try:
        for t in times:
            box.clear(); frame_fx(scenes, t, end, trans)
            B = [b for b in box if b[0] not in ignore and b[2] - b[4] < 0 and b[3] > 0 and b[1] < W and b[4] > 0 and b[2] < H]
            for i, p in enumerate(B):
                if bleed and (p[1] < -4 or p[3] > W + 4 or p[2] < -4 or p[4] > H + 4): print(f'{t:.2f}s off screen: {p[0]!r}'); bad += 1
                for q in B[i + 1:]:
                    iw, ih = min(p[3], q[3]) - max(p[1], q[1]), min(p[4], q[4]) - max(p[2], q[2])
                    if iw > 6 and ih > 6 and p[0] != q[0]: print(f'{t:.2f}s overlap: {p[0]!r} / {q[0]!r}'); bad += 1
    finally: E.text = ot
    print('problems:', bad); return bad
