"""
check_frames.py - draws EVERY frame of an episode on a tiny canvas, so crashes show up here and not after a long render.
    python check_frames.py ep08_hormuz_one_cent ep10_nigeria_101_percent          (file names without .py)
"""
import os, sys, traceback, importlib
sys.path.insert(0, os.getcwd()); names = sys.argv[1:]; sys.argv = ['check']; total = 0
import lib as L, engine as E, cairo
new = lambda: cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 16, 16))
for n in names:
    ep = importlib.import_module(n).EP; say0 = [(b.say, b.cap) for b in ep.beats]
    for speed in (1, 1.25, .8):
        for b, (say, cap) in zip(ep.beats, say0):
            t = say or cap; w = t.split(); b.say = say if speed == 1 else t + ' um' * int(len(w) * (speed - 1) + 1) if speed > 1 else ' '.join(w[:max(1, int(len(w) * speed + .99))])
        L.build_timeline(ep, allow_net=False); end = max(b.end for b in ep.beats); bad = {}; c = new()
        for i in range(int(end * 30)):
            tg = i / 30; b = next((b for b in ep.beats if b.start <= tg < b.end), ep.beats[-1]); E.TNOW = tg
            try: E.CAM[:] = L.camera(ep, b, tg); c.identity_matrix(); b.scene(c, max(0, min(1, (tg - b.start) / (b.end - b.start))), tg, b)
            except Exception: bad.setdefault(traceback.format_exc()[-400:], tg); c = new()
        for b in ep.beats[1:] if speed == 1 else ():
            for q in range(-6, 18, 4) if b.tr else ():
                try: L.frame(ep, max(0, b.start + q / 30))
                except Exception: bad.setdefault('TRANSITION %s ' % b.tr + traceback.format_exc()[-400:], b.start)
        total += len(bad); print('%-28s voice x%.2f  %4.0f s  %s' % (n, speed, end, 'clean' if not bad else 'PROBLEMS')); [print('  at %.2f s\n%s' % (t, e)) for e, t in bad.items()]
print('ALL CLEAN' if not total else 'FIX THE PROBLEMS ABOVE'); sys.exit(total > 0)
