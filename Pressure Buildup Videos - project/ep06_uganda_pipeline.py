# Example episode. Copy into a project folder next to engine.py, lib.py, vivid.py and acts.py.
"""
EP06 - Why Uganda's oil needs a heater (9:16, acted, vivid)
FINGERPRINT 308171885: entry = a question by an ordinary person (a kid) | lens = the insider (pump
station night shift) | myth vs record | comparisons = group chat, phone battery | skit = tired
night-shift staff | ending = the number nobody puts on a thumbnail (50 degrees)

Sources (as of 10 Dec 2026): EACOP 1,443 km Hoima -> Tanga, world's longest electrically heated
crude pipeline, waxy crude kept at about 50 C, 24-inch, buried (Wikipedia, The Energy Year, P&GJ,
World Pipelines, Offshore Technology); ready to receive crude by mid-December 2026, first commercial
oil before end of June 2027, equipment held up by the Middle East war (Energy News Network, UG
Business, allAfrica / Observer); peak ~230,000 b/d (Tilenga ~190k + Kingfisher ~40k); cost ~$5.6B,
+55% vs initial estimates (IEEFA via IAEOGS).

Run:  python ep06_uganda_pipeline.py check   then   python ep06_uganda_pipeline.py all
"""
import math
import lib as L
from lib import *
import vivid as V
import acts as A

NAME = 'ep06_uganda_pipeline'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',
          'KID': 'en-US-AnaNeural',                    # the curious kid
          'T1': 'en-US-BrianMultilingualNeural',       # night-shift operator 1
          'T2': 'en-US-AvaMultilingualNeural'}         # night-shift operator 2

CAST = {
    'kid': dict(skin='#6e4630', shirt='#ffbe0b', pants='#3a86ff', hair='#120c08', style='curly'),
    't1':  dict(skin='#5e3a26', shirt='#fb8500', pants='#023047', hair='#120c08', style='short', hat='hardhat'),
    't2':  dict(skin='#8d5a3b', shirt='#fb8500', pants='#023047', hair='#120c08', style='bun', hat='hardhat', glasses=True),
    'eng': dict(skin='#7a4b33', shirt='#219ebc', pants='#023047', hair='#120c08', style='short', hat='hardhat'),
}

# =====================================================================================
def s_kid(c, k, tg, b):
    A.day_sky(c, tg, '#48cae4', '#ade8f4', '#caf0f8')
    E.cam(c, 0.8)
    c.arc(540, 1700, 1100, math.pi, 2 * math.pi); V.gfill(c, '#74c69d', 600, 1700, 0.15, outline=False)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#b08968', 1150, 1500, 0.1, outline=False)
    P(c, 380, 1270, 1.25, **CAST['kid'], mouth=b.talk(tg, 'KID'), armR=-1.3, mood='neutral', blink=blinking(tg, 0.2))
    A.polish_tin(c, 700, 1000, 0.9)
    glow(c, 820, 860, 80, rgb('#ff4d6d'), 0.4)
    A.thermometer(c, 860, 960, 180, 0.3)

def s_wax(c, k, tg, b):
    A.day_sky(c, tg, '#ffb703', '#ffd166', '#fff3b0')
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#9c6644', 1150, 1500, 0.1, outline=False)
    A.polish_tin(c, 330, 1000, 1.2)
    # crude blob on a spoon refuses to drip
    c.save(); c.translate(780, 800); c.rotate(0.3)
    rr(c, -20, 0, 40, 340, 18); V.hfill(c, '#adb5bd', -20, 20)
    c.save(); c.scale(1.6, 1); c.arc(0, -30, 70, 0, 2 * math.pi); c.restore(); V.gfill(c, '#adb5bd', -100, 40, 0.25)
    c.save(); c.scale(1.4, 0.8); c.arc(0, -40, 60, 0, 2 * math.pi); c.restore(); V.gfill(c, '#2b2118', -90, 10, 0.15)
    c.restore()
    tag(c, 540, 470, 'WAXY CRUDE', back((k - 0.15) / 0.15), size=66, col=A.AMBER)
    stamp(c, 780, 620, 'NO DRIP', (k - 0.5) / 0.08, size=60, col='#d62f2f')

def s_pipe(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 620, W + 1400, 1600); V.gfill(c, '#7f5539', 620, 1400, 0.15, outline=False)
    A.heated_pipe(c, tg, heat=smooth(k / 0.4), flow=smooth((k - 0.2) / 0.4), y=900)
    A.thermometer(c, 540, 1240, 160, 0.3 + 0.55 * smooth(k / 0.5))
    tag(c, 790, 470, '~50 C', back((k - 0.35) / 0.15), size=80, col='#ff8fa3')

def s_route(c, k, tg, b):
    c.identity_matrix(); E.cam(c, 0.9)
    V.sea(c, -700, tg, '#0a4f7a', '#062a43')
    E.cam(c, 1.0)
    c.move_to(-300, 300); c.line_to(860, 300); c.line_to(920, 560); c.line_to(880, 900); c.line_to(940, 1300)
    c.line_to(-300, 1300); c.close_path(); V.gfill(c, '#95d5b2', 300, 1300, 0.15)
    c.save(); c.translate(560, 620); c.scale(1.3, 1); c.arc(0, 0, 120, 0, 2 * math.pi); c.restore()   # Lake Victoria
    V.gfill(c, '#48cae4', 500, 740, 0.1)
    c.save(); c.translate(130, 470); c.scale(0.5, 1.3); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()     # Lake Albert
    V.gfill(c, '#48cae4', 380, 560, 0.1)
    T(c, 'UGANDA', 300, 380, 54, WHITE, outline=(INK, 8), kind='label')
    T(c, 'TANZANIA', 470, 1060, 60, WHITE, outline=(INK, 8), kind='label')
    pts = [(190, 520), (330, 760), (470, 880), (650, 980), (800, 960), (880, 900)]
    kk = smooth(k / 0.8)
    segs = list(zip(pts[:-1], pts[1:])); tot = sum(math.hypot(b_[0] - a[0], b_[1] - a[1]) for a, b_ in segs)
    d = tot * kk; c.move_to(*pts[0]); end = pts[0]
    for a, b_ in segs:
        ln = math.hypot(b_[0] - a[0], b_[1] - a[1])
        if d >= ln: c.line_to(*b_); d -= ln; end = b_
        else:
            end = (lerp(a[0], b_[0], d / ln), lerp(a[1], b_[1], d / ln)); c.line_to(*end); break
    c.set_source_rgb(*rgb('#ff4d6d')); c.set_line_width(12); c.stroke()
    glow(c, end[0], end[1], 70, rgb('#ff4d6d'), 0.6)
    for (x, y, lab) in ((190, 520, 'HOIMA'), (880, 900, 'TANGA')):
        c.arc(x, y, 16, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        T(c, lab, x + (0 if lab == 'HOIMA' else -40), y - 40, 50, WHITE, outline=(INK, 8))
    tag(c, 700, 470, '1,443 km', back((k - 0.6) / 0.15), size=72, col=A.AMBER)

def s_myth_pipe(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 620, W + 1400, 1600); V.gfill(c, '#7f5539', 620, 1400, 0.15, outline=False)
    A.heated_pipe(c, tg, heat=1.0, flow=0.0, y=900)
    rec = b.kw.get('stamp') == 'RECORD'
    stamp(c, 540, 470, b.kw['stamp'], (k - 0.1) / 0.08, size=96, col='#2a9d8f' if rec else '#d62f2f')
    if rec:
        calendar(c, 540, 1220, 'DEC', 'READY', 0.75)

def s_calendar(c, k, tg, b):
    A.office(c, tg, wall='#ffe8d6')
    E.cam(c, 1.0)
    months = ['JUL 2026', 'OCT 2026', 'DEC 2026', 'JUN 2027']
    i = min(3, int(k * 5))
    top, big = months[i].split()
    calendar(c, 540, 640, top, big, 1.8)
    for q in range(i):
        x = 200 + q * 90
        c.save(); c.translate(x, 1100 + q * 10); c.rotate(-0.4 + q * 0.3)
        rr(c, -60, -70, 120, 140, 8); V.gfill(c, '#f8f9fa', -70, 70, 0.05); c.restore()
    P(c, 880, 1200, 0.95, **CAST['eng'], mood='worried', blink=blinking(tg, 1), flip=True)

def s_stuck_ship(c, k, tg, b):
    A.sunset_sky(c, tg)
    V.sea(c, 960, tg, '#3a0ca3', '#10002b', d=1.0, glint='#ffd166')
    E.cam(c, 1.0)
    c.save(); c.translate(540, 1080)                        # cargo ship carrying equipment, stuck
    poly(c, [(-330, -40), (330, -40), (380, -90), (370, 20), (-310, 20)]); V.gfill(c, '#264653', -90, 20, 0.2)
    for q in range(5): V.box(c, -280 + q * 110, -150, 100, 110, ['#e63946', '#2a9d8f', '#ffb703'][q % 3], 6)
    c.restore()
    for q in range(3):                                      # anchor chain
        c.arc(700 + q * 8, 1110 + q * 30, 10, 0, 2 * math.pi); c.set_source_rgb(0.3, 0.3, 0.3); c.set_line_width(4); c.stroke()
    pulse = 0.5 + 0.5 * math.sin(tg * 6)
    glow(c, 860, 600, 160, rgb(A.PINK), 0.4 * pulse)
    tag(c, 330, 470, 'HELD UP', back((k - 0.2) / 0.15), size=72, col='#ff8fa3')

def s_chat(c, k, tg, b):
    A.day_sky(c, tg, '#c77dff', '#e0aaff', '#f3e8ff')
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#9d4edd', 1150, 1500, 0.1, outline=False)
    A.phone_chat(c, 540, 830, 0.95, [('l', 'Pipeline: ready'), ('r', 'Port: ready'), ('l', 'Wells: ready'),
                                     ('r', 'Equipment?'), ('l', '...')], k, tg)

def s_control(c, k, tg, b):
    A.control_room(c, tg)
    P(c, 300, 1290, 1.15, **CAST['t1'], mouth=b.talk(tg, 'T1'), blink=blinking(tg, 0.5), mood=b.kw.get('m1', 'neutral'))
    P(c, 790, 1290, 1.15, **CAST['t2'], flip=True, mouth=b.talk(tg, 'T2'), blink=blinking(tg, 2.1), mood=b.kw.get('m2', 'neutral'))
    V.box(c, 400, 1035, 46, 56, '#f8f9fa', 8); steam(c, tg, 423, 1030, 0.8)
    c.save(); c.translate(540, 470); V.glass_panel(c, -200, -60, 400, 110, 0.6, col='#3a0ca3')
    T(c, 'PS1  02:40', 0, 25, 70, rgb(A.LIME)); c.restore()

def s_fields(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 0.8)
    c.arc(540, 1600, 1100, math.pi, 2 * math.pi); V.gfill(c, '#52b788', 500, 1600, 0.15, outline=False)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#9c6644', 1150, 1500, 0.1, outline=False)
    for i, x in enumerate((200, 540, 880)):
        A.wellhead(c, x, 1150, 0.7, tg, open_=smooth((k - 0.1 - i * 0.1) / 0.3), turning=smooth((k - 0.1 - i * 0.1) / 0.3))
    tag(c, 540, 470, '~230,000 b/d at peak', back((k - 0.3) / 0.15), size=58, col=A.LIME)

def s_cost(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 620, W + 1400, 1600); V.gfill(c, '#7f5539', 620, 1400, 0.15, outline=False)
    A.heated_pipe(c, tg, heat=1.0, flow=0.0, y=1000)
    s = 0.7 + 0.5 * smooth((k - 0.1) / 0.6)
    c.save(); c.translate(540, 600); c.rotate(-0.1); c.scale(s, s)
    rr(c, -230, -80, 460, 160, 20); V.gfill(c, '#ffd166', -80, 80, 0.2)
    c.arc(-190, -40, 14, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    text(c, '$5.6B', 0, 30, 110, INK); L.reg(c, -230, -80, 460, 160, 'tag'); c.restore()
    stamp(c, 820, 830, '+55%', (k - 0.55) / 0.08, size=80, col='#d62f2f')

def s_battery(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1b263b'), rgb('#0d1b2a'))
    E.cam(c, 1.0)
    A.battery(c, 250, 620, 520, 240, 0.02 + 0.01 * math.sin(tg * 4), col='#e63946')
    T(c, '1%', 540, 990, 120, rgb('#ff4d6d'), outline=(INK, 10))
    for i, lab in enumerate(('PIPE', 'PORT', 'WELLS')):
        x = 250 + i * 290
        V.box(c, x - 110, 1080, 220, 90, '#2a9d8f', 14); text(c, lab + ' OK', x, 1140, 44, WHITE)

def s_fifty(c, k, tg, b):
    A.night_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#3c2a21', 1150, 1500, 0.1, outline=False)
    A.thermometer(c, 540, 1080, 420, 0.85, None)
    glow(c, 540, 820, 300, rgb('#ff4d6d'), 0.35)
    T(c, '50', 760, 720, 200, rgb('#ff4d6d'), outline=(INK, 14))
    T(c, 'degrees C', 760, 820, 60, WHITE, outline=(INK, 8))
    T(c, '230,000', 270, 560, 70, (0.6, 0.6, 0.65), outline=(INK, 6))
    if k > 0.2: line(c, 140, 545, 400, 545, 8, rgb('#ff4d6d'))

# =====================================================================================
def ops(spk, cap, say=None, **kw):
    cams = {'T1': ((320, 900, 1.22), (320, 900, 1.28)), 'T2': ((770, 900, 1.22), (770, 900, 1.28))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_control, say, kw=kw, cam=cams[spk], fx=fx)

BEATS = [
    B('KID', 'Why would oil need a heater?', s_kid, cam=((420, 900, 1.05), (420, 890, 1.12)), fx=[(0.0, 'pop', 1)]),
    B('N', "Because Uganda's crude is waxy. At surface temperature it behaves more like shoe polish than liquid.",
      s_wax, fx=[(0.15, 'pop', 1), (0.5, 'thud', 1)]),
    B('N', 'So the export pipeline is heated, to about 50 degrees Celsius.', s_pipe,
      'So the export pipeline is heated, to about fifty degrees Celsius.', fx=[(0.35, 'ding', 1)]),
    B('N', 'All 1,443 kilometres of it, from Hoima to the port of Tanga in Tanzania.', s_route,
      'All one thousand, four hundred and forty-three kilometres of it. From Hoima, to the port of Tanga, in Tanzania.',
      fx=[(0.05, 'whoosh', 1), (0.6, 'pop', 1)]),
    B('N', "The world's longest heated crude pipeline.", card_scene,
      kw={'lines': [("World's longest", WHITE), ('heated crude pipeline.', rgb(A.AMBER), 90)]}, card=True),
    B('N', 'Myth: the pipeline is what is holding Uganda back.', s_myth_pipe, kw={'stamp': 'MYTH'},
      fx=[(0.1, 'thud', 1)], shake=(0.1, 20)),
    B('N', 'Record: officials say it can receive crude by mid-December.', s_myth_pipe, kw={'stamp': 'RECORD'},
      fx=[(0.1, 'thud', 1)]),
    B('N', 'But first commercial oil has slipped again, to before the end of June 2027.', s_calendar,
      'But first commercial oil has slipped again, to before the end of June, twenty twenty-seven.',
      fx=[(0.2, 'swish', 1), (0.4, 'swish', 1), (0.6, 'swish', 1)]),
    B('N', 'The reason: equipment for the oilfields got held up by the war in the Middle East.', s_stuck_ship,
      fx=[(0.2, 'buzz', 1)]),
    B('N', 'Like a group chat where everyone has replied, except the one bringing the food.', s_chat,
      fx=[(0.2, 'pop', 0.6), (0.35, 'pop', 0.6), (0.5, 'pop', 0.6), (0.65, 'pop', 0.6)]),
    ops('T1', 'Pipeline at 50 degrees. All green.', 'Pipeline at fifty degrees. All green.'),
    ops('T2', 'Any crude yet?'),
    ops('T1', 'Not tonight.', m1='worried'),
    ops('T2', 'Then we wait. Again.', m2='worried', fx=[(0.95, 'rimshot', 1)]),
    B('N', 'At peak, the Tilenga and Kingfisher fields should pump about 230,000 barrels a day.', s_fields,
      'At peak, the Tilenga and Kingfisher fields should pump about two hundred and thirty thousand barrels a day.',
      fx=[(0.3, 'pop', 1)]),
    B('N', "Meanwhile the pipeline's cost has climbed to about 5.6 billion dollars. Around 55% over early estimates.",
      s_cost, "Meanwhile, the pipeline's cost has climbed to about five point six billion dollars. Around fifty-five "
              "percent over early estimates.", fx=[(0.2, 'cash', 1), (0.55, 'thud', 1)], shake=(0.55, 16)),
    B('N', 'Like a phone on 1%: everything is installed, nothing can start.', s_battery,
      'Like a phone on one percent. Everything is installed. Nothing can start.', fx=[(0.3, 'buzz', 0.8)]),
    B('N', 'Heated pipeline: smart engineering, or a costly gamble? A or B in the comments.', comment_war_scene,
      kw={'q': ['Heated pipeline:'], 'opts': [('A', 'Smart engineering', A.LIME), ('B', 'Costly gamble', '#ffb3c1')]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.45, 'pop', 1)]),
    B('N', 'Forget 230,000. The number that matters is 50: the degrees that keep this oil moving.', s_fifty,
      'Forget two hundred and thirty thousand. The number that matters is fifty. The degrees that keep this oil moving.',
      fx=[(0.2, 'thud', 1)], cam=((540, 860, 1.0), (560, 840, 1.07))),
    B('N', "Next: Nigeria's deepwater comeback, and why it is slow.", end_card_scene,
      "Next: Nigeria's deepwater comeback, and why it is slow.",
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ("Nigeria's deepwater", WHITE, 92),
                    ('comeback.', rgb(A.AMBER), 92)],
          'src': 'As of 10 Dec 2026: PAU via Energy News Network, UG Business, Observer; EACOP; IEEFA'}, hold=1.2),
]

def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#9d0208', '#e85d04', '#ffba08', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1150), (540 + math.cos(a) * 1500, 1150 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1150 + math.sin(a + 0.12) * 1500)]); fill(c, (1, 1, 1), 0.12)
    A.thermometer(c, 260, 1500, 520, 0.85)
    A.polish_tin(c, 300, 1650, 0.8)
    person(c, 800, 2080, 3.0, **CAST['kid'], mood='shocked')
    T(c, 'OIL NEEDS', 540, 470, 150, WHITE, outline=(INK, 18), kind=None)
    T(c, 'A HEATER?', 540, 650, 170, rgb('#fff275'), outline=(INK, 20), kind=None)
    V.bloom(c.get_target(), 0.35)

EP = Episode(NAME, "Why Uganda's Oil Needs a Heater", BEATS, VOICES, rate='+4%', mood='mystery',
             seed=308171885 % 1000, bpm=86, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.35)
EP.vig = 0.28

if __name__ == '__main__':
    L.main(EP, __file__)
