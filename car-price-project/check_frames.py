"""
check_frames.py - draws EVERY frame of a video on a tiny canvas, so crashes show up here and not after hours of rendering.
    python check_frames.py video short1 short2          (file names without .py)
It runs each one three times: normal voices, slower voices and faster voices. Must print "clean" for all.
"""
import os, sys, subprocess, traceback
def one(name, speed):
    sys.path.insert(0, os.getcwd()); sys.argv = [name]
    if name.startswith('short'): os.environ['CA_VERTICAL'] = '1'
    import toolkit, engine as E, motion as M, cairo, importlib
    est = toolkit.Show.__init__
    def init(self, here, L, *a, **k):                                   # longer or shorter lines = other voices
        if speed != 1:
            N = []
            for i, s, d, t, g in L:
                q = t or d; n = len(q.split()); N.append((i, s, d, t if s == 'CARD' or speed < 1 else q + ' um' * int(n * (speed - 1) + 1), g * (.6 if speed < 1 else 1)))
            L = N
        est(self, here, L, *a, **k)
    toolkit.Show.__init__ = init; X = importlib.import_module(name); SH = X.SH; SC = getattr(X, 'SCENES', None) or X.SC; bad = {}
    new = lambda: cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 16, 16)); c = new(); n = int(SH.END * 30)
    for i in range(n):
        tg = i / 30; s = next((s for s in SC if s.start <= tg < s.end), SC[-1]); E.TNOW = tg; E.CAM[:] = E.camera_at(s, tg)
        try: c.identity_matrix(); s.draw(c, tg - s.start, tg)
        except Exception: bad.setdefault(traceback.format_exc()[-400:], tg); c = new()
    if speed == 1:
        for tr in SH.TR:
            for i in range(int(tr.t0 * 30), int(tr.t1 * 30) + 2, 3):
                try: M.frame_fx(SC, i / 30, SH.END, SH.TR)
                except Exception: bad.setdefault('TRANSITION ' + traceback.format_exc()[-400:], i / 30)
    print('%-10s voice x%.2f  %4.0f s  %5d frames  %s' % (name, speed, SH.END, n, 'clean' if not bad else 'PROBLEMS')); [print('  at %.2f s\n%s' % (t, e)) for e, t in bad.items()]; return len(bad)
if __name__ == '__main__':
    if sys.argv[1] == '--one': sys.exit(1 if one(sys.argv[2], float(sys.argv[3])) else 0)
    r = [subprocess.run([sys.executable, os.path.abspath(__file__), '--one', n, str(v)]).returncode for n in sys.argv[1:] for v in (1, 1.25, .8)]
    print('ALL CLEAN' if not any(r) else 'FIX THE PROBLEMS ABOVE'); sys.exit(any(r))
