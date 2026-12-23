# Example episode. Copy into a project folder next to the files from scripts/.
"""
EP00 - MOTION DEMO: the day a barrel of oil cost less than nothing (9:16, acted, vivid). A history piece, not news.
Shows the motion upgrade: a mascot with a voice, real 3D sets, transitions with a meaning, props with weight.

Facts: WTI May 2020 futures: $18.27 on Fri 17 Apr 2020, settled at -$37.63 on Mon 20 Apr 2020 (EIA, CFTC staff report).
Run:  python ep00_motion_demo.py check   then   python ep00_motion_demo.py all
"""
import math
import numpy as np
import lib as L
from lib import *
import vivid as V
import acts as A
import motion as M
import props as PR
from mascots import barrel_guy, REST, UP, SHRUG, WAVE

NAME = 'ep00_motion_demo'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'BAR': 'en-US-BrianMultilingualNeural', 'AN': 'en-US-EmmaMultilingualNeural'}
ANALYST = dict(skin='#8d5a3b', jacket='#264653', shirt='#f8f9fa', hair='#120c08', style='bun', glasses=True)

def mouth(b, tg): return b.talk(tg, 'BAR')
def bk(tg, s=.4): return blinking(tg, s)

# ------------------------------------------------------------------ 1 the hero, proud of his price
def s_hero(c, k, tg, b):
    V.sky(c, '#f77f00', '#fcbf49', '#ffe8b0'); E.cam(c, .6); glow(c, 760, 760, 620, (1, .95, .75), .7); c.arc(760, 760, 120, 0, 7); fill(c, (1, .97, .86))
    E.cam(c, .85); refinery(c, 820, 1130, .95, tg); E.cam(c, 1); V.ground(c, 1120, '#7a4a30')
    c.save(); c.translate(540, 1215); c.scale(1, .2); c.arc(0, 0, 300, 0, 7); c.restore(); fs(c, rgb('#d3a968'), 7)
    part = b.kw['part']; u = tg - b.start
    if part == 0: calendar(c, 250, 560, 'APRIL', '2020', 1.5 * M.spring(u - .4, 2, 6))
    if part == 1:
        M.swing_tag(c, 800, 420, '$18.27', tg - b.at(.45), 800, size=92, string=360)
        if tg > b.at(.45): plate(c, 800, 440, 330, 130)
    pose = {0: [(0, REST)], 1: [(0, REST), (b.at(.45), WAVE)], 2: [(0, WAVE), (b.at(.45), REST)]}[part]
    barrel_guy(c, 500, 1220, 1.5, M.pose(tg, pose), squash=M.wobble(u if part != 1 else tg - b.at(.5), .08, 2.6, 5), mouth=mouth(b, tg), smile=.85, gaze=(.8, -.7) if part == 1 else (0, 0),
               lid=.45 if part == 2 else 0, blink=bk(tg), turn=.25)

# ------------------------------------------------------------------ 2 the empty street: real perspective, the camera walks
def s_street(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#4ea8de'), rgb('#e8f4f4')); t = tg - b.start; z = -6 + 1.3 * t
    p = M.P3((.4 * math.sin(t * .6), 2.0, z), yaw=.05 * math.sin(t * .7), pitch=.02, f=.95, fog='#dfeaec', fog_far=95); p.floor('#6d7178', x0=-4.2, x1=4.2)
    for i in range(-1, 12): q = i * 7.0; p.quad([(-.12, .01, q), (.12, .01, q), (.12, .01, q + 3), (-.12, .01, q + 3)], '#f7f2dc', 0, bias=300)
    for sd in (-1, 1):
        p.floor('#c4bfb2', .02, x0=min(sd * 4.2, sd * 60), x1=max(sd * 4.2, sd * 60))
        for i in range(10):
            r = np.random.default_rng(i * 2 + (sd > 0)); h = r.uniform(8, 20); q = -4 + i * 8.4
            p.box(sd * 9.6, 0, q, 7, h, 8, ('#e76f51', '#e9c46a', '#2a9d8f', '#b56576', '#f4a261')[int(r.integers(5))], windows=(4, int(h / 2.1), '#264653'))
            p.box(sd * 5.9, 2.5, q, .9, .25, 5.6, ('#d62828', '#2a9d8f', '#f4a261')[i % 3]); p.box(sd * 4.7, 0, q + 4, .14, 5, .14, '#3a3d42')
    for i in range(12): a = tg * 2 + i; p.sprite(-4 + (i * 1.7 + t * 1.6) % 8, .15 + .25 * abs(math.sin(a)), z + 3 + i * 2.3, lambda c_, a=a: (c_.rotate(a * 2), rr(c_, -14, -18, 28, 36, 3), fs(c_, (.97, .95, .88), 4)), 1.6)
    p.sprite(.1, 0, z + 7.8, lambda c_: barrel_guy(c_, 0, 0, .95, walk=1, gaze=(math.sin(tg * 2.4), 0), brow=-.7, smile=-.5, turn=.55 * math.sin(tg * 1.9), blink=bk(tg)), 2.5)
    p.flush(c); c.identity_matrix()

# ------------------------------------------------------------------ 3 the tank farm fills up, crane shot
def s_tanks(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#f4a261'), rgb('#ffe9c9')); t = tg - b.start; D = b.dur
    p = M.P3((-7 + t * 1.6, M.keys(t, [(0, 3), (D, 8.5)]), -22 + t), yaw=M.keys(t, [(0, .25), (D, .0)]), pitch=M.keys(t, [(0, -.10), (D, -.42)]), f=.95, fog='#f7d9ae', fog_far=120); p.floor('#c9a56c')
    for j in range(5):
        for i in range(5):
            x, z = -24 + i * 12, j * 13; lv = clamp(.30 + .5 * smooth((t - .2 - .06 * (i + j)) / (D * .7))); p.cyl(x, 0, z, 4.2, 5.2, '#eef0ee', rings=2, level=lv)
            if lv > .77: q = M.wobble(t - D * .72 - .05 * (i + j), .3, 3, 3); p.sprite(x, 5.2 + abs(q) * 2, z, lambda c_: (rr(c_, -62, -126, 124, 110, 12), fs(c_, rgb('#d62828'), 8), text(c_, 'FULL', 0, -50, 62)), 2.8, -4)
    p.sprite(p.p[0] + 1.0, 0, -9.5, lambda c_: barrel_guy(c_, 0, 0, .95, walk=1, brow=-1, smile=-.5, turn=.5 * math.sin(t * 2), gaze=(.6 * math.sin(t * 2), -.5), blink=bk(tg), sweat=t), 2.4, -3)
    p.flush(c); c.identity_matrix(); top_label(c, 'CUSHING, OKLAHOMA', lab_alpha(k, b.dur))

# ------------------------------------------------------------------ 4 the price on a phone. The next cut dives into that screen
PX, PY, PWID = 540, 800, 400                                     # the phone screen: same 9:16 shape as the video
def s_phone(c, k, tg, b):
    office_bg(c, '#ffd6a5', '#8a5a3b', tg=tg, seed=4); u = tg - b.start; s = M.spring(u, 2, 6); hh = PWID * H / W
    c.save(); c.translate(PX, PY); c.scale(s, s); rr(c, -PWID / 2 - 26, -hh / 2 - 44, PWID + 52, hh + 88, 46); fs(c, rgb('#1c1f26'), 8)
    c.rectangle(-PWID / 2, -hh / 2, PWID, hh); c.clip(); vgrad(c, -300, -hh / 2, 600, hh, rgb('#12263f'), rgb('#0b132b'))
    n = 40; q = clamp(u / (b.dur * .7)); pts = [(-PWID / 2 + 20 + (PWID - 40) * i / n, -90 + 8 * math.sin(i * 1.9) + (210 * ((i - 22) / 18) ** 2 if i > 22 else 0)) for i in range(int(n * q) + 1)]
    for a, z in zip(pts, pts[1:]): line(c, *a, *z, 9, rgb('#ff4d6d'))
    if pts: glow(c, *pts[-1], 60, rgb('#ff4d6d'), .8)
    c.restore(); c.save(); c.translate(PX, PY); L.T(c, 'OIL PRICE', 0, -hh / 2 + 90, 62, WHITE, a=clamp(u * 3 - .6)); c.restore()

# ------------------------------------------------------------------ 5 the price rides a lift, down through zero
def price(ep_b, tg):
    z = ep_b['count']; e = ep_b['close']
    return M.keys(tg, [(z.start, 18.27), (z.at(.08), 10, ease_in), (z.at(.24), 5), (z.at(.42), 0.0), (z.at(.56), 0.0), (z.vend, -9, ease_in), (e.at(.5), -37.63, ease)])
def s_lift(c, k, tg, b):
    pr = price(KEY, tg); land = KEY['close'].at(.5); dep = (18.27 - pr) * 2.1; c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#4ea8de'), rgb('#dbeef7'))
    p = M.P3((0, 36 - dep, -4), pitch=-.05, f=.8, fog='#d5e8f2', fog_far=150); p.floor('#8fae7c', bias=2000)
    for i in range(22):
        r = np.random.default_rng(i + 20); h = r.uniform(8, 34); p.box(-40 + i * 3.8, 0, r.uniform(34, 80), 4.4, h, 5, ('#8c9db0', '#a9b7c4', '#748699')[i % 3], windows=(3, int(h / 2.6), '#dfe9f0'))
    if 36 - dep > .6: p.flush(c)
    E.cam(c, .9); gy = H * .52 + (36 - dep) * 120                   # the earth swallows the cab once the price is below zero
    if gy < H + 500:
        c.rectangle(-500, gy, W + 1000, 12000); fs(c, rgb('#5a3d2b'), 8); c.rectangle(-500, gy, W + 1000, 40); fs(c, rgb('#6f9a52'), 6); R = np.random.default_rng(2)
        for i in range(190):
            yy, xx, q = gy + 90 + R.uniform(0, 7600), R.uniform(-200, W + 200), R.uniform(16, 60)
            if -90 < yy < H + 90: c.save(); c.translate(xx, yy); c.scale(1.4, .8); c.arc(0, 0, q, 0, 7); c.restore(); fs(c, rgb(('#47301f', '#6b4a34', '#7d5a41')[i % 3]), 4)
    sp = min(1, abs(price(KEY, tg + .04) - pr) * 1.6); E.cam(c, 1); air = 50 * sp if tg < land else 0; u = tg - land
    for i in range(12):
        if sp > .15: yy = (i * 273 - tg * 5200) % 2200 - 150; line(c, 60 + i * 88, yy, 60 + i * 88, yy + 190 * sp, 6, WHITE, .5 * sp)
    for x in (110, 970): line(c, x, -500, x, 2600, 30); line(c, x, -500, x, 2600, 18, rgb('#d9a52e'))
    c.save(); c.translate(0, math.sin(tg * 61) * 5 * sp); rr(c, 145, 560, 790, 690, 22); c.set_source_rgba(1, 1, 1, .12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke()
    rr(c, 145, 560, 790, 690, 22); c.set_source_rgb(*rgb('#ffb703')); c.set_line_width(14); c.stroke(); c.rectangle(138, 1215, 804, 60); fs(c, rgb('#b5822a'), 6)
    scared = tg > KEY['count'].start + .1
    barrel_guy(c, 540, 1215 - air, 1.45, M.pose(tg, [(0, REST), (KEY['going'].start, WAVE), (KEY['count'].start, ((-230, -250), (230, -250))), (KEY['close'].start, ((-200, -400), (200, -400))), (land, REST)]), squash=M.wobble(u, .22, 2.6, 4) if u > 0 else -.1 * sp,
               mouth=max(mouth(b, tg), .85 * (sp > .35) * scared), smile=-.6 if scared else .8, gaze=(0, -.8) if not scared else (.1, .5 if u < 0 else -.7), brow=-1 if scared else .1, blink=bk(tg, 1.1))
    c.restore(); M.odometer(c, 540, 430, pr, 2, 128, '$', decimals=2); plate(c, 540, 430, 560, 170)

# ------------------------------------------------------------------ 6 the skit, two acted people
def s_skit(c, k, tg, b):
    office_bg(c, '#bde0fe', '#9b6b48', tg=tg, seed=2); wall_clock(c, 760, 480, 80, 14.5); joke = b.kw.get('joke'); u = tg - b.start
    barrel_guy(c, 320, 1250, 1.25, M.pose(tg, [(0, REST), (b.start, SHRUG if not joke else WAVE)]), mouth=mouth(b, tg), smile=.7 if joke else -.4, brow=-.1 if joke else -1, gaze=(.9, -.3), turn=.4, squash=M.wobble(u, .1, 2.8, 4.5), blink=bk(tg))
    M.actor(c, 805, 1250, 1.7, ANALYST, M.pose(tg, [(0, 'hold'), (b.start + .1, 'stop'), (b.at(.4), 'shrug')] if not joke else [(0, 'hold'), (b.vend, 'facepalm')]), turn=-.6, mouth=b.talk(tg, 'AN'), gaze=(-.7, .1), brow=.35, lid=.4 if joke else 0, blink=bk(tg, 1.7) or (joke and tg > b.vend), smile=-.1, held=None)
    L.face_box(c, 805, 1250 - 270 * 1.7, 74 * 1.7)

# ------------------------------------------------------------------ 7 the skit shrinks into a photo on the wall: the answer
FX0, FY0, FW = 200, 350, 360; FH = FW * H / W
def s_wall(c, k, tg, b):
    E.cam(c, .8); vgrad(c, -400, -400, W + 800, H + 800, rgb('#5f3b2a'), rgb('#2b1a12')); glow(c, 540, 500, 900, rgb('#ffcf87'), .4); E.cam(c, 1); M.corkboard(c, 60, 300, 960, 1000)
    c.save(); rr(c, FX0 - 16, FY0 - 16, FW + 32, FH + 60, 4); fs(c, (.99, .98, .95), 5); c.restore()
    PH.draw(c)
    M.pin_note(c, 800, 560, 330, 210, tg - b.at(.12), ['NOT', 'THE OIL'], seed=2, rot=.05, size=70); M.pin_note(c, 800, 900, 340, 260, tg - b.at(.62), ['THE', 'PARKING'], seed=4, rot=-.04, size=84, col='#c9302c', paper='#fff3b8')
    M.red_string(c, [(380, 345), (800, 465), (800, 780)], clamp((tg - b.at(.2)) / max(.1, b.at(.6) - b.at(.2))), 24)
    if tg > b.at(.12) + .5: plate(c, 800, 560, 300, 180)
    if tg > b.at(.62) + .5: plate(c, 800, 900, 310, 230)
class _Photo:
    """the last picture of the skit, kept and pinned to the wall"""
    surf = None
    def draw(self, c):
        if self.surf is None:
            keep = list(E.CAM), E.TNOW, L.REC; L.REC = None; a = KEY['lunch']; self.a = np.ascontiguousarray(M.scene_img(L._BeatScene(EP, a), a.end)); self.surf = cairo.ImageSurface.create_for_data(self.a, cairo.FORMAT_ARGB32, W, H); E.CAM[:], E.TNOW, L.REC = keep
        c.save(); c.translate(FX0, FY0); c.scale(FW / W, FW / W); c.set_source_surface(self.surf, 0, 0); c.paint(); c.restore()
PH = _Photo()

BEATS = [
    B('N', 'April 2020. This barrel of oil is about to have a very bad weekend.', s_hero, 'April, twenty twenty. This barrel of oil is about to have a very bad weekend.', kw={'part': 0}, cam=((540, 1000, 1.5), (540, 960, 1.0)), fx=[(0, 'boing', .5), (.2, 'pop2', .7)]),
    B('N', 'On Friday, he is worth 18 dollars and 27 cents.', s_hero, 'On Friday, he is worth eighteen dollars and twenty-seven cents.', kw={'part': 1}, fx=[(.45, 'register', .8)], shake=(.47, 10)),
    B('BAR', 'I know. I look good.', s_hero, kw={'part': 2}, cam=((510, 930, 1.35), (510, 925, 1.4))),
    B('N', 'But the whole world has gone indoors.', s_street, tr='push', trk=dict(dir='left')),
    B('N', 'And in Cushing, Oklahoma, the tanks are filling up.', s_tanks, tr='whip', trk=dict(dir='left'), fx=[(.3, 'ratchet', .4), (.5, 'ratchet', .4), (.72, 'thunk', .6), (.8, 'thunk', .6)]),
    B('N', 'Nobody has room for him.', card_scene, kw={'lines': [('Nobody has room', WHITE), ('for him.', rgb(A.AMBER))]}, card=True),
    B('N', 'By Monday, his price is on every phone.', s_phone, fx=[(0, 'swoosh', .6), (.5, 'down', .6)], cam=((540, 960, 1.0), (540, 960, 1.0))),
    B('BAR', 'Going up?', s_lift, tr='portal_in', trk=dict(rect=(PX - PWID / 2, PY - PWID * H / W / 2, PWID, PWID * H / W), dur=.8), fx=[(0, 'bell', .5)]),
    B('N', 'Ten. Five. Zero. And it does not stop at zero.', s_lift, fx=[(.08, 'ratchet', .6), (.24, 'ratchet', .6), (.42, 'bell', .6), (.6, 'down', .9)]),
    B('N', 'It closes at minus 37 dollars and 63 cents.', s_lift, 'It closes at minus thirty-seven dollars and sixty-three cents.', fx=[(.1, 'riser', .5), (.5, 'boom', 1.2)], shake=(.5, 28)),
    B('AN', 'So now we pay someone to take you.', s_skit, tr='flood', trk=dict(sprite=lambda c: (c.translate(0, 85), c.scale(1.5, 1.5), A.barrel(c, 0, 0, 1.3, col='#e8623a')), size=170, dir='down')),
    B('BAR', 'Does it come with lunch?', s_skit, kw={'joke': True}, fx=[(1.0, 'rimshot', 1)]),
    B('N', 'It was never about the oil. It was about the parking.', s_wall, tr='portal_out', trk=dict(rect=(FX0, FY0, FW, FH), dur=.8), fx=[(.12, 'paper', .8), (.62, 'paper', .8), (.66, 'thunk', .6)], cam=((540, 960, 1.0), (540, 960, 1.04))),
    B('N', 'What broke the price: full tanks, empty roads, or traders who waited too long?', comment_war_scene, tr='tear', kw={'q': ['What broke the price?'], 'opts': [('A', 'Full tanks', A.LIME), ('B', 'Empty roads', '#ffb3c1'), ('C', 'Late traders', A.AMBER)]}, fx=[(0.1, 'pop2', 1), (.2, 'pop2', 1), (.3, 'pop2', 1)]),
    B('N', 'Next: who fills the tanks today?', end_card_scene, kw={'lines': [('NEXT ON THE FEED', (.7, .75, .8), 54), ('Who fills', WHITE, 92), ('the tanks today?', rgb(A.AMBER), 92)], 'src': 'Sources: EIA, CFTC staff report (WTI May 2020 contract)'}, hold=1.2),
]
KEY = dict(going=BEATS[7], count=BEATS[8], close=BEATS[9], lunch=BEATS[11])

def cover(c):
    V.sky(c, '#d00000', '#f77f00', '#ffd166', 1.0); E.cam(c, 1.0)
    for i in range(24): a = i / 24 * 2 * math.pi; poly(c, [(540, 1250), (540 + math.cos(a) * 1600, 1250 + math.sin(a) * 1600), (540 + math.cos(a + .12) * 1600, 1250 + math.sin(a + .12) * 1600)]); fill(c, WHITE, .15)
    barrel_guy(c, 540, 1830, 2.9, ((-168, -390), (168, -390)), mouth=.9, brow=-1, smile=-.7, gaze=(0, -.8), eye=.31)
    T(c, '-$37.63', 540, 500, 230, rgb('#fff275'), outline=(INK, 24), kind=None); T(c, 'FOR A BARREL?', 540, 665, 130, WHITE, outline=(INK, 20), kind=None); V.bloom(c.get_target(), .35)

EP = Episode(NAME, 'The Day Oil Cost Less Than Nothing', BEATS, VOICES, rate='+4%', mood='tense', seed=417, bpm=100, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.35)
EP.vig, EP.acted, EP.lead = 0.28, True, 0.08                  # acted people, cuts land just before the line

if __name__ == '__main__':
    L.main(EP, __file__)
