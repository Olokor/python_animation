"""
THE SEVEN SHORTS (9:16) of "What Really Happened to Nokia and BlackBerry" - MindScope
    python shorts.py 1                one short: voices -> picture -> sound -> mp4 + srt + thumbnail   (numbers 1 to 7)
    python shorts.py all              all seven, one after the other
    python shorts.py list | voice 1 | thumb 1 | sheet 1
Stopped or crashed? Run the same command again: finished parts are kept. Words: short_scripts.py. Sets: scenes1.py and scenes2.py from the film.
"""
import sys, os
import video as V
from kit import *
from short_scripts import SHORTS
VW_, VH_ = 1080, 1920; OUT = 'output shorts'; Y0, PH_ = 330, 960                          # the picture window sits at y 330 to 1290
OFF = '--offline' in sys.argv or os.environ.get('NB_OFFLINE') == '1'
NATIVE = {'hero', 'finale', 'card', 'vote'}                                              # drawn for the tall frame; everything else is a set from the film
_cur = {}
def bg(c, a, b, t, cx=540, cy=900, k=.16):
    vgrad(c, 0, 0, VW_, VH_, rgb(a), rgb(b))
    for i in range(0, 24, 2): q = i / 24 * TAU + t * .05; c.new_path(); poly(c, [(cx, cy), (cx + 2400 * math.cos(q), cy + 2400 * math.sin(q)), (cx + 2400 * math.cos(q + .2), cy + 2400 * math.sin(q + .2))]); fill(c, (1, 1, 1), k)
@sc(flat=True, snd='thunk')
def hero(c, q):
    S = _cur['s']; bg(c, *S['bg'], q.t); glow(c, 540, 1000, 700, rgb('#fff0c0'), .45); who = q.kw['who']; md = q.kw['mood']; hit = min([q.e(i) for i in range(len(q.ev_t)) if q.e(i) > 0] + [9]); sq = wobble(hit, .07)
    c.new_path(); c.save(); c.translate(540, 1275); c.scale(1, .2); c.arc(0, 0, 470, 0, TAU); c.restore(); fill(c, (0, 0, 0), .22)
    if q.kw.get('burn'): [fire(c, q.tg + i, x, 1290, s) for i, (x, s) in enumerate(((190, 2.3), (900, 2.5), (540, 1.4)))]
    f = dict(shock=dict(brow=-1, smile=-.7, gaze=(.2 * math.sin(q.tg * 2), -.2)), proud=dict(brow=.1, smile=.9, lid=.25), worry=dict(brow=-.9, smile=-.5), calm=dict(brow=-.2, smile=.5))[md]; hd = PH['fear'] if md == 'shock' and hit < 2 else PH['shrug'] if md == 'worry' and hit < 1.5 else PH['hips'] if md == 'proud' else PH['wave'] if md == 'calm' else PH['rest']
    k = max(.05, sp(q.t + .25, 1.6, 6)); two = len(who) > 1
    for j, w in enumerate(who): HERO[w](c, q, (300 if j == 0 else 790) if two else 540, 1280, (1.35 if two else 1.95) * k, hd, squash=sq, **f)
    n = sum(1 for i in range(len(q.ev_t)) if q.e(i) > 0)
    if n: txt, z, col = q.kw['pl'][min(n, len(q.kw['pl'])) - 1]; plate(c, 540, 455, txt, hit, z, col, rot=-.03)
@sc(flat=True, snd='pop2')
def finale(c, q):
    S = _cur['s']; bg(c, '#1a1230', '#4a2a6a', q.t); glow(c, 540, 1000, 700, rgb('#ffb27a'), .4); brick(c, q, 300, 1280, 1.3, PH['wave'], smile=.8, brow=-.2, squash=wobble(q.t, .06)); berry(c, q, 790, 1280, 1.3, PH['wave'] if q.t > .5 else PH['rest'], smile=.8, brow=-.2, squash=wobble(q.t - .2, .06))
    plate(c, 540, 470, 'FULL STORY|ON MINDSCOPE', q.t - .15, 108, '#f4d35e', rot=-.02)
def card_v(c, q):
    FB(c, 0, 0, VW_, VH_, '#000000'); W_ = q.words(0); sz = 150 if len(W_) < 9 else 128; gap = sz * .24; pn = q.kw.get('punch') or 0; rows = [[]]; x = 0
    for i, (w, t) in enumerate(W_):
        ww = text_width(c, w, sz)
        if rows[-1] and (x + ww > 930 or (pn and i == pn)): rows.append([]); x = 0
        rows[-1].append((i, w, t, ww)); x += ww + gap
    for j, r in enumerate(rows):
        px = 540 - (sum(a[3] for a in r) + gap * (len(r) - 1)) / 2; y = 900 + (j - (len(rows) - 1) / 2) * sz * 1.15
        for i, w, t, ww in r:
            u = q.tg - t; n = math.ceil(len(w) * clamp(u / .22)) if u >= 0 else 0; text(c, w[:n], px, y, sz, rgb('#f4d35e') if pn and i >= pn else (1, 1, 1), align='l') if n else None; px += ww + gap
def vote_v(c, q):
    S = _cur['s']; bg(c, '#241a3c', '#5a3a7a', q.t, k=.06); [bigtext(c, l, 540, 250 + i * 135, min(140, 140 * 960 / max(1, text_width(c, l, 140))), '#ffffff') for i, l in enumerate(q.kw['q'].split('|'))]
    for k, (t_, col, y) in enumerate(((q.kw['a'], '#e0563a', 640), (q.kw['b'], '#3b82d8', 1130))):
        u = q.e(k) + .3
        if u > 0:
            with at(c, 540, y, max(.02, sp(u)), wobble(u, .05)):
                R(c, -480, -195, 960, 390, 40, col, 12); C(c, -350, 0, 92, '#fffdf4', 10); text(c, 'AB'[k], -350, 46, 140, INK); L = t_.split('|')
                for j, l in enumerate(L): z = 108 if j == 0 else 92; z = min(z, z * 600 / max(1, text_width(c, l, z))); text(c, l, 95, (j - (len(L) - 1) / 2) * 120 + 36, z, (1, 1, 1))
    q.e(1) > 0 and C(c, 540, 885, 62, '#f4d35e', 8); q.e(1) > 0 and text(c, 'OR', 540, 906, 68, INK)

# ------------------------------------------------------------------------------------------------ one tall frame
VIEW = [None]                                                                            # the part of the set you can see: x0, y0, x1, y1
_plate, _lower = plate, lower_label
REC, HIDE = [None], [set()]
def plate_in(c, x, y, s, u=9, size=56, *a, **k):
    """a sign that would be cut by the edge of the picture slides inside; a sign wider than the picture shrinks; one far outside is left out"""
    if VIEW[0] and u > 0:
        x0, y0, x1, y1 = VIEW[0]; m = c.get_matrix(); kx = max(.01, abs(m.xx) + abs(m.yx)); L = s.split('|'); hw = (max(text_width(c, l, size) for l in L) / 2 + 52) * kx
        if 2 * hw > x1 - x0: size *= (x1 - x0) / (2 * hw) * .98; hw = (x1 - x0) / 2 * .98
        hh = (size * .54 * len(L) + 34) * kx; px, py = c.user_to_device(x, y)
        if px < x0 - hw * .8 or px > x1 + hw * .8: return
        qx, qy = max(x0 + hw, min(x1 - hw, px)), max(y0 + hh, min(y1 - hh, py)) if abs(m.yx) < .01 else py
        if REC[0] is not None: REC[0].append((s, u, qx - hw, qy - hh, qx + hw, qy + hh, abs(qx - px) > 2)); return
        if s in HIDE[0]: return
        x, y = c.device_to_user(qx, qy)
    _plate(c, x, y, s, u, size, *a, **k)
def hidden(draw):
    """draw once on a tiny canvas to see which signs meet after sliding; the older one leaves"""
    REC[0] = []; draw(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))); B, REC[0] = REC[0], None; out = set()
    for i, p in enumerate(B):
        for q in B[i + 1:]:
            w, h = min(p[4], q[4]) - max(p[2], q[2]), min(p[5], q[5]) - max(p[3], q[3])
            if w > 0 and h > 0 and (p[6] or q[6]) and w * h > .05 * min((p[4] - p[2]) * (p[5] - p[3]), (q[4] - q[2]) * (q[5] - q[3])): out.add(p[0] if p[1] > q[1] else q[0])
    return out
def lower_in(c, s, a=1.0):
    if VIEW[0] is None: return _lower(c, s, a)
    if a > .05: x0, y0, x1, y1 = VIEW[0]; c.save(); c.identity_matrix(); z = 50; w = text_width(c, s, z); z *= min(1, (x1 - x0 - 120) / w); w = text_width(c, s, z); c.new_path(); rr(c, x0 + 24, y1 - 104, w + 56, 80, 8); c.set_source_rgba(.06, .06, .08, .85 * a); c.fill(); text(c, s, x0 + 52, y1 - 48, z, (1, 1, 1), align='l', a=a); c.restore()
import scenes1, scenes2
for m_ in (scenes1, scenes2): m_.plate = plate_in; m_.lower_label = lower_in
def window_cam(F, i, tg):
    """a close view of the set that slides to the thing being talked about; in a skit it cuts to the speaker"""
    q, s_ = F.qs[i], F.sc[i]; d = SC[q.name]; vw = q.kw.get('vw', 1150); who = next((l['who'] for l in reversed(q.lines) if F.tl.cut(l['id']) <= tg), q.lines[0]['who']); f = d['foc'].get(who); push = 1 + .05 * smooth((tg - s_.start) / max(3, s_.end - s_.start))
    if f: return f[0], f[1] + 10, 1150 / (f[2] * .92) / push
    lim = max(0, 1130 - vw / 2); keys = [(s_.start, q.kw.get('cx', 960 if not d['pos'] or d['flat'] else 960 + max(-lim, min(lim, (d['pos'][0][0] - 960)))))]
    if not d['flat'] and 'cx' not in q.kw:
        for k, t in enumerate(q.ev_t): keys += [(t - .35, keys[-1][1]), (t + .4, 960 + max(-lim, min(lim, (d['pos'][min(k, len(d['pos']) - 1)][0] - 960) if d['pos'] else 0)))]
    out = [keys[0]]
    for t, v in keys[1:]: out.append((max(t, out[-1][0] + .02), v))
    return M.keys(tg, out), 560, vw / push
def picture(F, i, tg):
    """scene i as a 1080x1920 surface, without captions"""
    q, sc_ = F.qs[i], F.sc[i]; E.TNOW = tg; q.t, q.tg = tg - sc_.start, tg; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW_, VH_); c = cairo.Context(s); S = _cur['s']
    if q.name in NATIVE: dict(hero=hero, finale=finale, card=card_v, vote=vote_v)[q.name](c, q); return s
    vgrad(c, 0, 0, VW_, VH_, rgb('#1a1230'), rgb('#3a1f48')); glow(c, 540, 820, 900, rgb(S['bg'][1]), .28)
    cx, cy, vw = window_cam(F, i, tg); k = VW_ / vw; sh = E.camera_at(sc_, tg); E.CAM[:] = [960, 540, 1, sh[3], sh[4]]; p = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW_, PH_); p.set_device_scale(k, k); p.set_device_offset(-(cx - vw / 2) * k, PH_ / 2 - cy * k); pc = cairo.Context(p); h_ = PH_ / k; VIEW[0] = (cx - vw / 2 + 14, cy - h_ / 2 + 14, cx + vw / 2 - 14, cy + h_ / 2 - 14); HIDE[0] = hidden(lambda cc: sc_.draw(cc, tg - sc_.start, tg)); sc_.draw(pc, tg - sc_.start, tg); VIEW[0] = None; HIDE[0] = set(); p.set_device_scale(1, 1); p.set_device_offset(0, 0)
    c.set_source_surface(p, 0, Y0); c.paint(); FB(c, 0, Y0 - 8, VW_, 10, '#f4d35e'); FB(c, 0, Y0 + PH_ - 2, VW_, 10, '#f4d35e'); return s
def topline(c, S):
    for j, (l, y, z, col) in enumerate(zip(S['top'], (150, 280), (118, 122), ('#ffffff', '#f4d35e'))): bigtext(c, l, 540, y, min(z, z * 1000 / max(1, text_width(c, l, z))), col)
def caption(c, q, tg, base):
    W_ = []
    for w, t in q.W:                                                                     # B B M is spoken as letters and shown as BBM
        if W_ and len(W_[-1][0]) <= 2 and W_[-1][0].isupper() and len(w.strip('.,?!')) == 1 and w[0] in 'BMNX' and W_[-1][0][0] in 'BQ': W_[-1] = (W_[-1][0] + w, W_[-1][1])
        else: W_.append((w, t))
    n = max([k for k, (w, t) in enumerate(W_) if t <= tg + .02] or [0]); g0 = 0; G_ = []
    for k, (w, t) in enumerate(W_):
        if k - g0 >= 4 or (k > g0 and W_[k - 1][0][-1] in '.?!,'): G_.append((g0, k)); g0 = k
    G_.append((g0, len(W_))); a, b = next((g for g in G_ if g[0] <= n < g[1]), G_[-1]); ws = [w for w, _ in W_[a:b]]; sz = 112; two = sum(text_width(c, w, sz) for w in ws) + 32 * (len(ws) - 1) > 980; h = (len(ws) + 1) // 2; rows = [ws[:h], ws[h:]] if two else [ws]; kk = a
    for j, r in enumerate(rows):
        tw = sum(text_width(c, w, sz) for w in r) + 32 * (len(r) - 1); z = min(1, 1000 / max(1, tw)); x = 540 - tw * z / 2
        for w in r: ww = text_width(c, w, sz) * z; bigtext(c, w, x + ww / 2, base + j * 128 + (0 if two else 55), sz * z, '#f4d35e' if kk == n else '#ffffff', out=10); x += ww + 32 * z; kk += 1
def tall(F, tg):
    tg = max(0, min(tg, F.END - .001)); i = next((k for k, s in enumerate(F.sc) if s.start <= tg < s.end), len(F.sc) - 1); q = F.qs[i]; u = tg - F.sc[i].start; s = picture(F, i, tg); c = cairo.Context(s); D = .3
    if i and q.kw.get('mv') and u < D:                                                   # a fast shove between two places, left and up in turn
        k = 1 - snap(u / D); old = picture(F, i - 1, F.sc[i].start - .02); new = s; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW_, VH_); c = cairo.Context(s); up = i % 4 > 1
        for im, o in ((old, k - 1), (new, k)): c.set_source_surface(im, 0 if up else o * VW_, o * VH_ if up else 0); c.paint()
        E.TNOW = tg; q.t, q.tg = u, tg
    c.identity_matrix()
    if q.name not in ('card', 'vote'): topline(c, _cur['s'])
    if q.name != 'card': caption(c, q, tg, 1420)
    g = tg / F.END; FB(c, 0, VH_ - 14, VW_ * g, 14, '#f4d35e'); s.flush(); return s

# ------------------------------------------------------------------------------------------------ build, render, sound, cover
def film(n):
    S = SHORTS[n]; _cur['s'] = S; F = V.Film(S['shots'], 's%d_' % n, OFF); i0 = F.chap_t
    for i, q in enumerate(F.qs):
        if q.kw.get('mv') and i: F.fx.append((F.sc[i].start - .06, 'swoosh', .5))
        if q.name == 'vote': F.fx.append((F.sc[i].start, 'bell', .3))
        if q.name in ('topdesk', 'date') or (q.name == 'shop' and len(q.lines) > 1 and q.lines[-1]['who'] != 'N'): F.fx.append((q.lines[-1]['t1'] + .08, 'boing', .25))
    return F
def thumb(n):
    S = SHORTS[n]; _cur['s'] = S; os.makedirs(OUT, exist_ok=True)
    class D:
        tg = 1.0; lines = []; st = dict(K=1, Y=1, led=1)
        def m(s, w): return 0
    q = D(); E.TNOW = .2; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW_, VH_); c = cairo.Context(s); bg(c, *S['bg'], 0, 540, 1200, .2); glow(c, 540, 1250, 850, rgb('#ffe9b0'), .6); a, b, who = S['cover']
    if n == 4: [fire(c, 1.1 + i, x, 1790, z) for i, (x, z) in enumerate(((160, 3.2), (930, 3.4)))]
    for j, w in enumerate(who): HERO[w](c, q, (290 if j == 0 else 790) if len(who) > 1 else 540, 1790, 1.55 if len(who) > 1 else 2.55, PH['fear'] if w == 'K' else PH['shrug'], brow=-1, smile=-.7, mouth=.8, blink=False, gaze=(.15, -.35))
    for l, y, z, col in ((a, 300, 250, '#ffffff'), (b, 540, 230, '#ffd84d')): bigtext(c, l, 540, y, min(z, z * 960 / max(1, text_width(c, l, z))), col, out=20)
    s.flush(); s.write_to_png(f"{OUT}/{S['title']} - thumbnail.png"); print('thumbnail saved')
def make(n):
    S = SHORTS[n]; F = film(n); os.makedirs(OUT, exist_ok=True); w = os.path.join(V.WORK, 'short%d' % n); os.makedirs(w, exist_ok=True); print(f"\nSHORT {n}: {S['title']}  ({F.END:.0f} s)", flush=True); thumb(n)
    if OFF: os.environ['NB_OFFLINE'] = '1'
    import hashlib; tag = hashlib.md5(repr([(l['id'], l['txt'], round(l['t0'], 3)) for l in F.tl.L.values()]).encode()).hexdigest()[:8] + str(n)
    vid = os.path.join(w, 'picture.mp4'); M.render_parts(os.path.abspath(__file__), F.END, w, vid, cmd=f'part{n}', part_s=10, watch=['shorts.py', 'kit.py', 'scenes1.py', 'scenes2.py', 'motion.py', 'engine.py'], tag=tag)
    wav = os.path.join(w, 'sound.wav'); V.mix(F, wav, [S['mood']], 70 + n); out = f"{OUT}/{S['title']}.mp4"
    V.subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    V.srt(F, f"{OUT}/{S['title']}.srt"); print('DONE ->', out, flush=True)

if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if not a.startswith('--')]; cmd = A[0] if A else 'list'; os.makedirs(V.WORK, exist_ok=True)
    if cmd.startswith('part') and cmd[4:].isdigit():
        F = film(int(cmd[4:])); t0, t1 = float(A[1]), float(A[2]); V.cv2.setNumThreads(1) if hasattr(V, 'cv2') else None
        M.save_video(A[3], (bytes(tall(F, i / FPS).get_data()) for i in range(int(round(t0 * FPS)), int(round(t1 * FPS)))), VW_, VH_, crf=19)
    elif cmd == 'list': print(__doc__); [print(f"  {n}  {s['title']}") for n, s in SHORTS.items()]
    elif cmd == 'all' or cmd.isdigit():
        if not V.shutil.which('ffmpeg'): sys.exit('ffmpeg was not found. Install it and make sure it is on PATH.')
        for n in (SHORTS if cmd == 'all' else [int(a) for a in A]): make(n)
    else:
        for n in ([int(a) for a in A[1:]] or SHORTS):
            if cmd == 'thumb': thumb(n)
            elif cmd == 'voice': print(n, f'{film(n).END:.1f} s')
            elif cmd == 'sheet':
                from PIL import Image
                F = film(n); T = [x for s in F.sc for x in ((s.start + .35 * (s.end - s.start)), s.end - .1)]; I = []
                for t in T: f = tall(F, t); I.append(Image.frombuffer('RGB', (VW_, VH_), bytes(f.get_data()), 'raw', 'BGRX', f.get_stride(), 1).resize((270, 480)))
                O = Image.new('RGB', (270 * 9, 480 * ((len(I) + 8) // 9))); [O.paste(m, (k % 9 * 270, k // 9 * 480)) for k, m in enumerate(I)]; os.makedirs(OUT, exist_ok=True); O.save(f'{OUT}/sheet {n}.png')
