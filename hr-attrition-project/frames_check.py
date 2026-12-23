"""frames_check.py a b - draws every frame from a to b (0..1 of the lesson) on a tiny canvas, to find crashes before a long render"""
import sys; a, b = map(float, sys.argv[1:3]); sys.argv = ['x']
import video as V, engine as E, motion as M, cairo, traceback
SH, SC = V.SH, V.SCENES; bad = {}; new = lambda: cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 16, 16)); c = new(); n0, n1 = int(SH.END * 30 * a), int(SH.END * 30 * b)
for i in range(n0, n1):
    tg = i / 30; s = next((s for s in SC if s.start <= tg < s.end), SC[-1]); E.TNOW = tg; E.CAM[:] = E.camera_at(s, tg)
    try: c.identity_matrix(); s.draw(c, tg - s.start, tg)
    except Exception: bad.setdefault(traceback.format_exc()[-400:], tg); c = new()
for tr in SH.TR:
    if a <= tr.t0 / SH.END < b:
        for i in range(int(tr.t0 * 30), int(tr.t1 * 30) + 2, 6):
            try: M.frame_fx(SC, i / 30, SH.END, SH.TR)
            except Exception: bad.setdefault('TRANSITION ' + traceback.format_exc()[-400:], i / 30)
print('%.2f-%.2f  %d frames  %s' % (a, b, n1 - n0, 'clean' if not bad else 'PROBLEMS')); [print('at %.2f s\n%s' % (t, e)) for e, t in bad.items()]
