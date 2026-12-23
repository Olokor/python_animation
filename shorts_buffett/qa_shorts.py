"""
qa_shorts.py - overlap + crop checker for the 9:16 shorts.

Patches text(), label_tag(), stamp() and person() in every loaded module so each frame records the screen-space
boxes of texts, tags/stamps and faces. Then it reports, per beat, any text that covers other text, and any text,
tag or stamp that covers a face. No video is written.

Also flags any text/tag/stamp cut off by each beat's auto-fitted 9:16 window.
Usage:   python3 qa_shorts.py            -> prints problems, exit code 1 if any
"""
import sys, math
sys.argv = ['x']
sys.path.insert(0, '.')
import engine as E
import shorts as S

BOX = []
DEPTH = [0]


def dev_box(c, pts):
    ds = [c.user_to_device(*p) for p in pts]
    xs = [d[0] for d in ds]; ys = [d[1] for d in ds]
    return min(xs), min(ys), max(xs), max(ys)


_text, _tag, _stamp, _person = E.text, E.label_tag, E.stamp, E.person


def text(c, s, x, y, size, col=(1, 1, 1), font='Caveat', align='c', bold=True, a=1.0, maxw=None):
    w = _text(c, s, x, y, size, col, font, align, bold, a, maxw)
    if DEPTH[0] == 0 and a > 0.3 and s.strip():
        sz = size * (w / max(1e-6, E.text_width(c, s, size, font))) if maxw else size
        x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
        BOX.append(('text', s, dev_box(c, [(x0, y - 0.72 * sz), (x0 + w, y - 0.72 * sz), (x0, y + 0.18 * sz), (x0 + w, y + 0.18 * sz)])))
    return w


def label_tag(c, x, y, label, k, rot=-0.12, col='#f4d35e', size=84, w=190):
    if k <= 0: return
    DEPTH[0] += 1
    try: _tag(c, x, y, label, k, rot, col, size, w)
    finally: DEPTH[0] -= 1
    tw = max(w, E.text_width(c, label, size) + 80) * k
    BOX.append(('tag', label, dev_box(c, [(x - tw / 2, y - 55 * k), (x + tw / 2, y - 55 * k), (x - tw / 2, y + 55 * k), (x + tw / 2, y + 55 * k)])))


def stamp(c, x, y, label, k, rot=-0.2, col='#d62f2f', size=150):
    if k <= 0: return
    DEPTH[0] += 1
    try: _stamp(c, x, y, label, k, rot, col, size)
    finally: DEPTH[0] -= 1
    if k >= 1:
        tw = E.text_width(c, label, size) + 120
        BOX.append(('stamp', label, dev_box(c, [(x - tw / 2, y - 95), (x + tw / 2, y + 95)])))


def person(c, x, y, s=1.0, *a, **kw):
    _person(c, x, y, s, *a, **kw)
    c.save(); c.translate(x, y); c.scale(s, s)
    BOX.append(('face', 'person', dev_box(c, [(-70, -340), (70, -340), (-70, -205), (70, -205)])))
    c.restore()


for m in list(sys.modules.values()):
    if m is None or m.__name__ in ('qa_shorts',): continue
    for name, orig, fn in (('text', _text, text), ('label_tag', _tag, label_tag), ('stamp', _stamp, stamp), ('person', _person, person)):
        if getattr(m, name, None) is orig: setattr(m, name, fn)


def inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    if w <= 0 or h <= 0: return 0.0
    ar = lambda r: max(1.0, (r[2] - r[0]) * (r[3] - r[1]))
    return w * h / min(ar(a), ar(b))


def on_screen(b): return b[2] > 0 and b[0] < E.W and b[3] > 60 and b[1] < E.H


HALF = 1080 / 0.75 / 2           # 720 px of the landscape frame on each side of the focus


def check(v, t, fit):
    sc_, fx = fit
    BOX.clear(); E.frame(v.SCENES, t, v.END)
    items = [b for b in BOX if on_screen(b[2])]
    out = []
    lo, hi = fx - 540 / sc_, fx + 540 / sc_
    for k_, s_, b_ in items:
        if k_ == 'face': continue
        if b_[2] - b_[0] > 1400 or b_[0] < 0 or b_[2] > 1920: continue      # marquees and things still sliding in from off-frame
        if b_[0] < lo - 4 or b_[2] > hi + 4: out.append('CROPPED %s "%s"' % (k_, s_[:24]))
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (ka, sa, ba), (kb, sb, bb) = items[i], items[j]
            kinds = {ka, kb}; r = inter(ba, bb)
            if kinds == {'face'}: continue
            if 'stamp' in kinds and 'face' not in kinds: continue
            if r > (0.12 if 'face' in kinds else 0.25): out.append('%s "%s" x %s "%s" (%.0f%%)' % (ka, sa[:20], kb, sb[:20], r * 100))
    return out


if __name__ == '__main__':
    bad = 0
    for n in range(1, 8):
        E.SHAKES.clear(); v = S.make('s%d' % n); v.SH.AUDIO = True
        for (sc, lid, kw, a, b, spk, txt) in v.KIND:
            if sc in ('typed', 'debate'): continue
            s0, s1 = v.T[lid]; probs = set()
            for f in (0.3, 0.65, 0.98):
                for p in check(v, s0 + f * (s1 - s0), v.fit(lid, kw, s0, s1)): probs.add(p)
            if probs: bad += 1; print('s%d-%-3s %-12s %s' % (n, lid, sc, ' | '.join(sorted(probs))[:240]))
    print('beats with problems:', bad)
    sys.exit(1 if bad else 0)
