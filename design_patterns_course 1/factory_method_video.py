"""The Art of Writing Better Code: Design Patterns from Zero
Episode 1 - The Factory Method Pattern

Eleven Manim scenes, each narrated with the fixed en-US-GuyNeural voice.
Render order is listed in SCENE_ORDER and handled by render_all.py.
"""
import re

import numpy as np
from manim import *
from manim_voiceover import VoiceoverScene

from edge_tts_service import EdgeTTSService

# ---------------------------------------------------------------- palette
C_BG = "#0B1026"
C_TXT = "#F2F5FF"
C_DIM = "#9AA6D0"
C_APP = "#4C9BFF"    # blue: application / client code
C_ABS = "#A66BFF"    # purple: abstract classes and interfaces
C_CON = "#22D3EE"    # cyan: concrete implementations
C_FOC = "#FFD43B"    # yellow: focus / important calls
C_OK = "#3DDC84"     # green: success
C_BAD = "#FF5C5C"    # red: coupling / problems
KW_COLOR = "#C4A7FF"

SANS = "Arial"
MONO = "Consolas"

SCENE_ORDER = [
    "Scene01Hook", "Scene02WhatArePatterns", "Scene03Categories",
    "Scene04Problem", "Scene05FactoryMethod", "Scene06Python",
    "Scene07Java", "Scene08Compare", "Scene09SimpleVsFactory",
    "Scene10RealWorld", "Scene11Recap",
]


# ---------------------------------------------------------------- helpers
def P(x, y):
    return np.array([x, y, 0.0])


def txt(s, fs=24, color=C_TXT, font=SANS, weight=NORMAL):
    return Text(s, font=font, font_size=fs, color=color, weight=weight)


def fit(m, max_w=None, max_h=None):
    if max_w and m.width > max_w:
        m.scale_to_fit_width(max_w)
    if max_h and m.height > max_h:
        m.scale_to_fit_height(max_h)
    return m


def T(tr, frac=0.5, lo=0.6, hi=4.0):
    """Animation run_time derived from the real narration duration."""
    return max(lo, min(hi, tr.duration * frac))


_CW = {}


def char_w(fs):
    if fs not in _CW:
        _CW[fs] = Text("M" * 20, font=MONO, font_size=fs).width / 20
    return _CW[fs]


class Box(VGroup):
    def __init__(self, label, color, w=3.2, h=0.9, fs=22, sub=None):
        rect = RoundedRectangle(
            corner_radius=0.12, width=w, height=h, stroke_color=color,
            stroke_width=3, fill_color=color, fill_opacity=0.16)
        t = fit(txt(label, fs, C_TXT, weight=BOLD), w - 0.3,
                h * (0.42 if sub else 0.8))
        parts = [rect, t]
        if sub:
            s = fit(txt(sub, max(fs - 6, 11), C_DIM, MONO), w - 0.3)
            t.move_to(rect.get_center() + UP * h * 0.2)
            s.move_to(rect.get_center() + DOWN * h * 0.22)
            parts.append(s)
        else:
            t.move_to(rect)
        super().__init__(*parts)
        self.rect = rect
        self.name_text = t
        self.accent = color


def obj(label, color, r=0.5, fs=14):
    c = Circle(radius=r, stroke_color=color, stroke_width=3,
               fill_color=color, fill_opacity=0.35)
    t = fit(txt(label, fs), r * 1.6)
    t.move_to(c)
    return VGroup(c, t)


def arr(a, b, color=C_TXT, dashed=False, buff=0.08, sw=4):
    if dashed:
        v = b - a
        n = np.linalg.norm(v)
        u = v / n if n > 0 else v
        line = DashedLine(a + u * buff, b - u * buff, color=color,
                          stroke_width=sw, dash_length=0.14)
        try:
            line.add_tip(tip_length=0.2, tip_width=0.2)
        except Exception:
            pass
        return line
    return Arrow(a, b, color=color, buff=buff, stroke_width=sw,
                 max_tip_length_to_length_ratio=0.3,
                 max_stroke_width_to_length_ratio=8)


def tag(s, color=C_FOC):
    t = txt(s, 18, color, MONO)
    r = RoundedRectangle(corner_radius=0.08, width=t.width + 0.3,
                         height=t.height + 0.25, stroke_color=color,
                         stroke_width=2, fill_color=color, fill_opacity=0.12)
    t.move_to(r)
    return VGroup(r, t)


def card(title, body, color, w=4.0, h=3.0, fs=20):
    r = RoundedRectangle(corner_radius=0.18, width=w, height=h,
                         stroke_color=color, stroke_width=3,
                         fill_color=color, fill_opacity=0.1)
    t = txt(title, 28, color, weight=BOLD).move_to(r.get_top() + DOWN * 0.5)
    b = fit(txt(body, fs, C_TXT), w - 0.4, h - 1.2)
    b.move_to(r.get_center() + DOWN * 0.3)
    return VGroup(r, t, b)


KW = re.compile(r"\b(class|def|return|import|from|if|elif|raise|public|"
                r"abstract|void|extends|implements|new|interface|static|self)\b")
DEC = re.compile(r"@\w+")


class CodePanel(VGroup):
    """Code block built from one Text per line so lines can be revealed and
    highlighted individually. Indentation is handled by position."""

    def __init__(self, lines, fs=20, title=None, max_w=7.4):
        cw = char_w(fs)
        lh = fs * 0.0175
        rows = VGroup()
        for i, line in enumerate(lines):
            ind = len(line) - len(line.lstrip(" "))
            s = line.strip()
            if not s:
                m = Rectangle(width=0.02, height=0.02, stroke_width=0,
                              fill_opacity=0)
            else:
                m = Text(s, font=MONO, font_size=fs, color=C_TXT,
                         disable_ligatures=True)
                idx = [j for j, ch in enumerate(s) if not ch.isspace()]
                if len(m) == len(idx):
                    pos = {j: k for k, j in enumerate(idx)}
                    for rx, col in ((KW, KW_COLOR), (DEC, C_FOC)):
                        for mt in rx.finditer(s):
                            for j in range(mt.start(), mt.end()):
                                m[pos[j]].set_color(col)
            m.move_to(P(ind * cw, -i * lh), aligned_edge=LEFT)
            rows.add(m)
        rows.move_to(ORIGIN)
        ttl = None
        core = rows
        if title:
            ttl = txt(title, 16, C_DIM, SANS)
            ttl.next_to(rows, UP, buff=0.25, aligned_edge=LEFT)
            core = VGroup(rows, ttl)
        bg = RoundedRectangle(
            corner_radius=0.15, width=core.width + 0.7,
            height=core.height + 0.6, stroke_color="#2B3A6B",
            stroke_width=2, fill_color="#111A3C", fill_opacity=1)
        bg.move_to(core)
        parts = [bg] + ([ttl] if ttl else []) + [rows]
        super().__init__(*parts)
        self.bg = bg
        self.rows = rows
        self.ttl = ttl
        if self.width > max_w:
            self.scale_to_fit_width(max_w)

    def pitch(self):
        if len(self.rows) > 1:
            return abs(self.rows[1].get_center()[1]
                       - self.rows[0].get_center()[1])
        return 0.4

    def hl(self, a, b=None, color=C_FOC):
        b = a if b is None else b
        h = (b - a + 1) * self.pitch()
        yc = (self.rows[a].get_center()[1] + self.rows[b].get_center()[1]) / 2
        r = Rectangle(width=self.bg.width - 0.2, height=h, stroke_width=0,
                      fill_color=color, fill_opacity=0.22)
        r.move_to(P(self.bg.get_center()[0], yc))
        return r

    def reveal(self, a, b, rt=1.2):
        return LaggedStart(
            *[FadeIn(self.rows[k], shift=RIGHT * 0.15)
              for k in range(a, b + 1)],
            lag_ratio=0.5, run_time=rt)

    def open(self):
        anims = [FadeIn(self.bg)]
        if self.ttl is not None:
            anims.append(FadeIn(self.ttl))
        return anims


def go(dot, pts):
    path = VMobject()
    path.set_points_as_corners([np.array(p, dtype=float) for p in pts])
    return MoveAlongPath(dot, path)


class Arch:
    """Compact architecture column used beside the code in Scenes 6 and 7."""

    def __init__(self):
        X = 4.6
        self.X = X
        self.client = Box("Client", C_APP, 2.0, 0.6, 16).move_to(P(X, 3.1))
        self.creator = Box("NotificationCreator", C_ABS, 3.4, 0.8, 16
                           ).move_to(P(X, 1.95))
        self.c_em = Box("EmailCreator", C_CON, 1.65, 0.7, 14
                        ).move_to(P(X - 0.85, 0.55))
        self.c_sms = Box("SMSCreator", C_CON, 1.65, 0.7, 14
                         ).move_to(P(X + 0.85, 0.55))
        self.p_em = Box("Email\nNotification", C_CON, 1.65, 0.9, 14
                        ).move_to(P(X - 0.85, -1.0))
        self.p_sms = Box("SMS\nNotification", C_CON, 1.65, 0.9, 14
                         ).move_to(P(X + 0.85, -1.0))
        self.prod = Box("Notification", C_ABS, 3.4, 0.7, 16
                        ).move_to(P(X, -2.45))
        self.a_cl = arr(self.client.get_bottom(), self.creator.get_top(), C_TXT)
        self.i_c = VGroup(
            arr(self.c_em.get_top(), self.creator.get_bottom(), C_DIM),
            arr(self.c_sms.get_top(), self.creator.get_bottom(), C_DIM))
        self.i_p = VGroup(
            arr(self.p_em.get_bottom(), self.prod.get_top(), C_DIM),
            arr(self.p_sms.get_bottom(), self.prod.get_top(), C_DIM))
        self.cr = VGroup(
            arr(self.c_em.get_bottom(), self.p_em.get_top(), C_CON, True),
            arr(self.c_sms.get_bottom(), self.p_sms.get_top(), C_CON, True))


class EpisodeScene(VoiceoverScene):
    def begin(self):
        self.camera.background_color = C_BG
        self.set_speech_service(
            EdgeTTSService(voice="en-US-GuyNeural", rate="+5%", volume="+0%"))

    def head(self, s, corner=False):
        h = txt(s, 30, C_FOC, weight=BOLD)
        if corner:
            h.to_corner(UL, buff=0.4)
        else:
            h.to_edge(UP, buff=0.35)
        return h

    def finish(self):
        self.play(FadeOut(*self.mobjects), run_time=0.8)

    def show(self, *mobs, rt=0.7):
        self.play(*[FadeIn(m) for m in mobs], run_time=rt)

    def fly(self, arch, which, label, rt=3.0):
        """Send a yellow call dot through the architecture column and bring
        the created product circle back to the client."""
        cx = arch.c_em if which == "email" else arch.c_sms
        px = arch.p_em if which == "email" else arch.p_sms
        dot = Dot(arch.client.get_bottom(), radius=0.12, color=C_FOC)
        self.add(dot)
        self.play(go(dot, [arch.client.get_bottom(), arch.creator.get_center(),
                           cx.get_top()]), Indicate(arch.creator, color=C_FOC),
                  run_time=rt * 0.3)
        spot = P(px.get_center()[0], -0.4)
        self.play(go(dot, [cx.get_top(), cx.get_center(), spot]),
                  Indicate(cx, color=C_FOC), run_time=rt * 0.25)
        circ = obj(label, C_CON, 0.3, 11).move_to(spot)
        self.play(ReplacementTransform(dot, circ), Indicate(px, color=C_OK),
                  run_time=rt * 0.15)
        self.play(go(circ, [spot, P(2.6, -0.4), P(2.6, 3.1),
                            arch.client.get_left()]), run_time=rt * 0.3)
        self.play(Indicate(arch.client, color=C_OK), run_time=0.5)
        return circ


# ---------------------------------------------------------------- code text
PY_PRODUCT = [
    "from abc import ABC, abstractmethod",
    "",
    "class Notification(ABC):",
    "    @abstractmethod",
    "    def send(self, message: str) -> None:",
    "        pass",
]
PY_CONCRETE = [
    "class EmailNotification(Notification):",
    "    def send(self, message: str) -> None:",
    '        print(f"Email: {message}")',
    "",
    "class SMSNotification(Notification):",
    "    def send(self, message: str) -> None:",
    '        print(f"SMS: {message}")',
]
PY_CREATOR = [
    "class NotificationCreator(ABC):",
    "    @abstractmethod",
    "    def create_notification(self) -> Notification:",
    "        pass",
    "",
    "    def notify(self, message: str) -> None:",
    "        notification = self.create_notification()",
    "        notification.send(message)",
]
PY_CREATORS = [
    "class EmailCreator(NotificationCreator):",
    "    def create_notification(self) -> Notification:",
    "        return EmailNotification()",
    "",
    "class SMSCreator(NotificationCreator):",
    "    def create_notification(self) -> Notification:",
    "        return SMSNotification()",
]
PY_USAGE = [
    "creator = EmailCreator()",
    'creator.notify("Your order has shipped!")',
    "",
    "creator = SMSCreator()",
    'creator.notify("Your verification code is 1234.")',
]
OUTPUT = [
    "Email: Your order has shipped!",
    "SMS: Your verification code is 1234.",
]
JV_PRODUCT = [
    "interface Notification {",
    "    void send(String message);",
    "}",
]
JV_CONCRETE = [
    "class EmailNotification implements Notification {",
    "    public void send(String message) {",
    '        System.out.println("Email: " + message);',
    "    }",
    "}",
    "",
    "class SMSNotification implements Notification {",
    "    public void send(String message) {",
    '        System.out.println("SMS: " + message);',
    "    }",
    "}",
]
JV_CREATOR = [
    "abstract class NotificationCreator {",
    "    public abstract Notification createNotification();",
    "",
    "    public void notifyUser(String message) {",
    "        Notification notification = createNotification();",
    "        notification.send(message);",
    "    }",
    "}",
]
JV_CREATORS = [
    "class EmailCreator extends NotificationCreator {",
    "    @Override",
    "    public Notification createNotification() {",
    "        return new EmailNotification();",
    "    }",
    "}",
    "",
    "class SMSCreator extends NotificationCreator {",
    "    @Override",
    "    public Notification createNotification() {",
    "        return new SMSNotification();",
    "    }",
    "}",
]
JV_MAIN = [
    "public class Main {",
    "    public static void main(String[] args) {",
    "        NotificationCreator creator = new EmailCreator();",
    '        creator.notifyUser("Your order has shipped!");',
    "",
    "        creator = new SMSCreator();",
    '        creator.notifyUser("Your verification code is 1234.");',
    "    }",
    "}",
]


# ================================================================ SCENE 1
class Scene01Hook(EpisodeScene):
    def construct(self):
        self.begin()
        svc = Box("NotificationService", C_APP, 3.8, 1.2, 22).move_to(P(-3.3, 0))
        em = obj("Email", C_CON, 0.62, 16).move_to(P(3.6, 2.1))
        sms = obj("SMS", C_CON, 0.62, 16).move_to(P(3.6, 0.5))
        push = obj("Push", C_CON, 0.62, 16).move_to(P(3.6, -1.1))
        a_em = arr(svc.get_right(), em.get_left())
        a_sms = arr(svc.get_right(), sms.get_left())
        a_push = arr(svc.get_right(), push.get_left())

        with self.voiceover(
            text="Imagine building an application that sends notifications. "
                 "Email works perfectly."
        ) as t:
            self.play(FadeIn(svc, shift=UP * 0.3), run_time=T(t, 0.3))
            self.play(GrowFromCenter(em), Create(a_em), run_time=T(t, 0.3))
            ok = txt("works!", 22, C_OK).next_to(em, RIGHT, buff=0.25)
            self.play(FadeIn(ok))

        t1 = tag("if email")
        t1.move_to(P(-4.9, 1.25))
        with self.voiceover(
            text="Then your manager asks for SMS. No problem. Just one more "
                 "branch."
        ) as t:
            self.play(GrowFromCenter(sms), Create(a_sms), run_time=T(t, 0.4))
            self.play(FadeIn(t1, shift=DOWN * 0.2), run_time=T(t, 0.3))

        tags = [tag("elif sms"), tag("elif push"), tag("elif ..."),
                tag("else", C_BAD), tag("elif ...")]
        spots = [P(-3.3, 1.5), P(-1.7, 1.25), P(-4.9, -1.25),
                 P(-3.3, -1.55), P(-1.7, -1.25)]
        for tg, sp in zip(tags, spots):
            tg.move_to(sp)
        mess = txt("Too many branches!", 26, C_BAD).move_to(P(-3.3, -2.7))
        with self.voiceover(
            text="Then push notifications. Suddenly, your simple code is "
                 "turning into a jungle of conditions."
        ) as t:
            self.play(GrowFromCenter(push), Create(a_push), run_time=T(t, 0.25))
            self.play(LaggedStart(*[FadeIn(g, shift=DOWN * 0.2) for g in tags],
                                  lag_ratio=0.3, run_time=T(t, 0.4)))
            self.play(svc.rect.animate.set_stroke(C_BAD).set_fill(C_BAD, 0.25),
                      Wiggle(svc), FadeIn(mess), run_time=T(t, 0.3))

        slack = obj("Slack?", C_FOC, 0.55, 14).move_to(P(3.6, -2.7))
        a_slack = arr(svc.get_right(), slack.get_left(), C_BAD)
        mess2 = txt("Edit the old code again?", 26, C_BAD).move_to(P(-3.3, -2.7))
        with self.voiceover(
            text="What if adding a new notification type keeps forcing you to "
                 "rewrite existing code? Today, we are going to discover a "
                 "better way to structure that software."
        ) as t:
            self.play(GrowFromCenter(slack), Create(a_slack),
                      run_time=T(t, 0.3))
            self.play(Transform(mess, mess2), Wiggle(svc), run_time=T(t, 0.3))
            self.wait(0.3)

        self.play(FadeOut(*self.mobjects), run_time=0.8)
        title = txt("DESIGN PATTERNS", 72, C_TXT, weight=BOLD).move_to(P(0, 0.7))
        under = Line(title.get_left() + DOWN * 0.6, title.get_right() + DOWN * 0.6,
                     color=C_ABS, stroke_width=6)
        ep = txt("Episode 1: Factory Method", 42, C_CON).move_to(P(0, -0.7))
        sub = txt("Design Patterns Explained: Build Better Software with "
                  "Python and Java", 22, C_DIM).move_to(P(0, -1.8))
        with self.voiceover(
            text="Welcome to The Art of Writing Better Code, Design Patterns "
                 "from Zero. This is Episode 1, and our topic is the Factory "
                 "Method pattern."
        ) as t:
            self.play(Write(title), run_time=T(t, 0.3))
            self.play(Create(under), run_time=0.6)
            self.play(FadeIn(ep, shift=UP * 0.3), run_time=0.8)
            self.play(FadeIn(sub), run_time=0.8)
        self.finish()


# ================================================================ SCENE 2
class Scene02WhatArePatterns(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("What are design patterns?")
        xs = [-4.6, 0, 4.6]
        devs = [Box("Developer " + c, C_APP, 2.8, 0.8, 20).move_to(P(x, 2.3))
                for c, x in zip("ABC", xs)]
        sols = [Box("Tangled solution", C_BAD, 3.4, 1.2, 18,
                    sub="different every time").move_to(P(x, 0.5)) for x in xs]
        a_ds = [arr(d.get_bottom(), s.get_top()) for d, s in zip(devs, sols)]

        with self.voiceover(
            text="Let us start with the big question. What is a design "
                 "pattern? Picture three developers, each facing the same "
                 "recurring problem."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.2) for d in devs],
                                  lag_ratio=0.3, run_time=T(t, 0.5)))

        with self.voiceover(
            text="Each one invents a different, tangled solution. It works, "
                 "but nobody can reuse the thinking behind it."
        ) as t:
            self.play(*[Create(a) for a in a_ds], run_time=T(t, 0.3))
            self.play(LaggedStart(*[FadeIn(s) for s in sols], lag_ratio=0.3,
                                  run_time=T(t, 0.4)))

        bp = Box("Design Pattern", C_ABS, 4.6, 1.2, 24,
                 sub="reusable blueprint").move_to(P(0, -2.3))
        dashed = [arr(bp.get_top(), s.get_bottom(), C_ABS, True) for s in sols]
        clean = [Box("Adapted solution", C_OK, 3.4, 1.2, 18,
                     sub="same idea, own project").move_to(s.get_center())
                 for s in sols]
        note = txt("An approach to reuse, not code to copy and paste", 22,
                   C_FOC).move_to(P(0, -3.55))
        with self.voiceover(
            text="A design pattern is a shared blueprint. It is a reusable "
                 "approach to a recurring design problem. It is not a "
                 "finished program, and it is not code you must copy word "
                 "for word. Each developer adapts the blueprint to their "
                 "own project."
        ) as t:
            self.play(GrowFromCenter(bp), run_time=T(t, 0.2))
            self.play(*[Create(d) for d in dashed], run_time=T(t, 0.2))
            self.play(*[ReplacementTransform(s, c) for s, c in zip(sols, clean)],
                      run_time=T(t, 0.3))
            self.play(FadeIn(note))

        self.play(FadeOut(*[m for m in self.mobjects if m is not head]),
                  run_time=0.7)
        c1 = card("Algorithm", "A procedure for\naccomplishing a task.\n\n"
                  "Example: sorting a list", C_APP).move_to(P(-4.6, 0.1))
        c2 = card("Design Pattern", "A reusable approach to\norganizing "
                  "responsibilities\nand interactions.\n\nAn idea, not code",
                  C_ABS).move_to(P(0, 0.1))
        c3 = card("Framework", "Reusable code and\ninfrastructure that\n"
                  "supports an application.\n\nReal code you build on",
                  C_CON).move_to(P(4.6, 0.1))
        with self.voiceover(
            text="It helps to separate three ideas. An algorithm is a "
                 "procedure for accomplishing a task, like sorting a list."
        ) as t:
            self.play(FadeIn(c1, shift=UP * 0.3), run_time=T(t, 0.4))
        with self.voiceover(
            text="A design pattern is a reusable approach to organizing "
                 "responsibilities and interactions in software."
        ) as t:
            self.play(FadeIn(c2, shift=UP * 0.3), run_time=T(t, 0.4))
        with self.voiceover(
            text="And a framework is reusable code and infrastructure that "
                 "can support an application. In short, patterns are ideas, "
                 "and frameworks are code."
        ) as t:
            self.play(FadeIn(c3, shift=UP * 0.3), run_time=T(t, 0.4))
            self.play(Indicate(c2, color=C_FOC))
        self.finish()


# ================================================================ SCENE 3
class Scene03Categories(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("The three pattern categories")
        xs = [-4.6, 0, 4.6]
        specs = [("Creational", C_CON, "Factory Method\nBuilder\nSingleton"),
                 ("Structural", C_APP, "Adapter\nDecorator\nFacade"),
                 ("Behavioral", C_ABS, "Strategy\nObserver\nState")]
        boxes, titles, exs = [], [], []
        for (name, col, ex), x in zip(specs, xs):
            r = RoundedRectangle(corner_radius=0.2, width=4.1, height=4.9,
                                 stroke_color=col, stroke_width=3,
                                 fill_color=col, fill_opacity=0.08
                                 ).move_to(P(x, -0.15))
            tt = txt(name, 28, col, weight=BOLD).move_to(P(x, 1.85))
            e = txt(ex, 20, C_DIM).move_to(P(x, -1.65))
            boxes.append(r); titles.append(tt); exs.append(e)

        with self.voiceover(
            text="Design patterns are usually grouped into three big "
                 "categories: creational, structural, and behavioral."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.3,
                                  run_time=T(t, 0.4)))
            self.play(*[FadeIn(x) for x in titles])

        circles = VGroup(*[obj("obj", C_CON, 0.36, 12).move_to(P(xs[0] + dx, 0.4))
                           for dx in (-1.1, 0, 1.1)])
        with self.voiceover(
            text="Creational patterns are about creating objects. Factory "
                 "Method, Builder, and Singleton live here."
        ) as t:
            self.play(LaggedStart(*[GrowFromCenter(c) for c in circles],
                                  lag_ratio=0.4, run_time=T(t, 0.4)))
            self.play(FadeIn(exs[0]))

        sq = [Square(0.7, color=C_APP, fill_color=C_APP, fill_opacity=0.3
                     ).move_to(P(xs[1] + dx, y))
              for dx, y in ((-1.1, 0.2), (0, 0.9), (1.1, 0.2))]
        links = [Line(sq[0].get_top(), sq[1].get_left(), color=C_APP),
                 Line(sq[1].get_right(), sq[2].get_top(), color=C_APP),
                 Line(sq[0].get_right(), sq[2].get_left(), color=C_APP)]
        with self.voiceover(
            text="Structural patterns are about composing objects into "
                 "larger structures. Think Adapter, Decorator, and Facade."
        ) as t:
            self.play(LaggedStart(*[GrowFromCenter(s) for s in sq],
                                  lag_ratio=0.3, run_time=T(t, 0.3)))
            self.play(*[Create(l) for l in links], run_time=T(t, 0.3))
            self.play(FadeIn(exs[1]))

        b1 = obj("A", C_ABS, 0.36, 16).move_to(P(xs[2] - 1.1, 0.5))
        b2 = obj("B", C_ABS, 0.36, 16).move_to(P(xs[2] + 1.1, 0.5))
        m1 = arr(b1.get_right() + UP * 0.12, b2.get_left() + UP * 0.12, C_TXT)
        m2 = arr(b2.get_left() + DOWN * 0.12, b1.get_right() + DOWN * 0.12,
                 C_TXT)
        ev = Dot(b1.get_right(), radius=0.1, color=C_FOC)
        with self.voiceover(
            text="Behavioral patterns describe how objects communicate and "
                 "respond to events. Strategy, Observer, and State belong "
                 "to this group."
        ) as t:
            self.play(GrowFromCenter(b1), GrowFromCenter(b2),
                      run_time=T(t, 0.2))
            self.play(Create(m1), Create(m2), run_time=T(t, 0.2))
            self.add(ev)
            self.play(ev.animate.move_to(b2.get_left()), run_time=T(t, 0.2))
            self.play(ev.animate.move_to(b1.get_right()), run_time=T(t, 0.2))
            self.play(FadeIn(exs[2]))

        keep_items = [boxes[0], titles[0], exs[0]] + list(circles)
        keep = VGroup(*keep_items)
        others = [m for m in self.mobjects
                  if m is not head and not any(m is k for k in keep_items)]
        badge = Box("Factory Method", C_FOC, 4.2, 1.0, 26).move_to(P(3.6, 0.6))
        note = txt("One question: who creates the object?", 22, C_TXT
                   ).move_to(P(3.6, -0.6))
        with self.voiceover(
            text="Today we zoom into the creational category. Factory Method "
                 "belongs here because it is all about one question: who "
                 "creates the object?"
        ) as t:
            self.play(FadeOut(*others), run_time=T(t, 0.2))
            self.play(keep.animate.scale(1.12).move_to(P(-3.3, -0.1)),
                      run_time=T(t, 0.3))
            a = arr(P(-0.8, 0.6), badge.get_left())
            self.play(Create(a), GrowFromCenter(badge), run_time=T(t, 0.2))
            self.play(FadeIn(note))
        self.finish()


# ================================================================ SCENE 4
class Scene04Problem(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("The problem with direct object creation")
        panel = CodePanel([
            "class NotificationService:",
            "    def send(self, notification_type, message):",
            '        if notification_type == "email":',
            "            notification = EmailNotification()",
            '        elif notification_type == "sms":',
            "            notification = SMSNotification()",
            '        elif notification_type == "push":',
            "            notification = PushNotification()",
            "",
            "        notification.send(message)",
        ], fs=20, title="notification_service.py (first draft)", max_w=8.6)
        panel.move_to(P(0, -0.2))

        with self.voiceover(
            text="Back to our notification app. Here is a first draft. Treat "
                 "it as an illustration, not production code. A real version "
                 "would also validate its input and handle errors. The send "
                 "method looks at a string, picks a class with if and elif, "
                 "builds the object, and sends the message."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(*panel.open(), run_time=0.6)
            self.play(panel.reveal(0, 9, T(t, 0.4, hi=5)))
            h = panel.hl(2, 7)
            self.play(FadeIn(h))

        client = Box("NotificationService", C_APP, 2.9, 0.9, 16).move_to(P(0.0, 0.3))
        names = ["EmailNotification", "SMSNotification", "PushNotification",
                 "SlackNotification"]
        ys = [2.2, 0.8, -0.6, -2.0]
        prods = [Box(n, C_CON, 3.0, 0.7, 16).move_to(P(4.9, y))
                 for n, y in zip(names, ys)]
        arrows = [arr(client.get_right(), p.get_left(), C_BAD) for p in prods]
        with self.voiceover(
            text="Look at the diagram. The service is directly connected to "
                 "every concrete class. It knows about EmailNotification, "
                 "SMSNotification, and PushNotification."
        ) as t:
            self.play(FadeOut(h), panel.animate.scale(0.62).move_to(P(-4.4, 1.35)),
                      run_time=T(t, 0.3))
            self.play(FadeIn(client))
            for p, a in zip(prods[:3], arrows[:3]):
                self.play(FadeIn(p), Create(a), run_time=T(t, 0.15))

        extra = txt("+ another branch", 20, C_BAD).next_to(client, DOWN, buff=0.3)
        with self.voiceover(
            text="Now a new requirement arrives: Slack. We must add another "
                 "branch and another dependency. And then again for the next "
                 "channel."
        ) as t:
            self.play(FadeIn(prods[3]), Create(arrows[3]), FadeIn(extra),
                      Wiggle(client), run_time=T(t, 0.4))

        bullets = VGroup(*[
            VGroup(Dot(radius=0.07, color=C_BAD), txt(s, 19)).arrange(RIGHT, buff=0.2)
            for s in ["Client knows concrete classes",
                      "New types can force edits to old code",
                      "Harder to test and extend",
                      "Tightly coupled design"]
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(P(-4.2, -1.6))
        with self.voiceover(
            text="This has consequences. The client knows too much about "
                 "concrete classes. Adding a new type can mean editing "
                 "existing logic. Testing and extending get harder. The "
                 "design is becoming tightly coupled."
        ) as t:
            self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in bullets],
                                  lag_ratio=0.6, run_time=T(t, 0.8)))

        note = txt("The issue is responsibility and dependencies, not the "
                   "word if.", 20, C_FOC).move_to(P(0, -3.4))
        with self.voiceover(
            text="To be clear, conditional statements are not evil. The issue "
                 "is the responsibility and dependency structure, not the "
                 "mere existence of an if statement."
        ) as t:
            self.play(FadeIn(note, shift=UP * 0.2), run_time=T(t, 0.4))

        self.play(FadeOut(*[m for m in self.mobjects if m is not head]),
                  run_time=0.8)
        q = fit(txt("Who should decide which object gets created?", 38, C_FOC,
                    weight=BOLD), 12).move_to(ORIGIN)
        with self.voiceover(text="So here is the central question.") as t:
            self.wait(0.3)
        with self.voiceover(
            text="Who should decide which object gets created?"
        ) as t:
            self.play(Write(q), run_time=T(t, 0.6))
        self.wait(1.2)
        self.finish()


# ================================================================ SCENE 5
class Scene05FactoryMethod(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("Introducing Factory Method")
        xs = [-1.9, 1.0, 3.9]
        creator = Box("NotificationCreator", C_ABS, 3.8, 1.2, 20,
                      sub="create_notification()").move_to(P(1.0, 2.45))
        cn = ["EmailNotificationCreator", "SMSNotificationCreator",
              "PushNotificationCreator"]
        pn = ["EmailNotification", "SMSNotification", "PushNotification"]
        ccs = [Box(n, C_CON, 2.75, 0.8, 15).move_to(P(x, 0.7))
               for n, x in zip(cn, xs)]
        prod = Box("Notification", C_ABS, 3.0, 0.7, 18).move_to(P(1.0, -3.2))
        pps = [Box(n, C_CON, 2.5, 0.8, 15).move_to(P(x, -1.8))
               for n, x in zip(pn, xs)]
        client = Box("Client", C_APP, 2.0, 0.8, 20).move_to(P(-5.8, 2.45))
        inh_c = [arr(c.get_top(), creator.get_bottom(), C_DIM) for c in ccs]
        inh_p = [arr(p.get_bottom(), prod.get_top(), C_DIM) for p in pps]
        creates = [arr(c.get_bottom(), p.get_top(), C_CON, True)
                   for c, p in zip(ccs, pps)]

        circ = obj("obj", C_CON, 0.45, 14).move_to(P(4.9, 2.45))
        ret = arr(creator.get_right(), circ.get_left(), C_FOC)
        ret_lbl = txt("returns", 18, C_FOC).next_to(ret, UP, buff=0.05)
        with self.voiceover(
            text="So what is the cleaner design? Let us rebuild the diagram "
                 "from scratch. At the top, an abstract creator, "
                 "NotificationCreator. Purple means abstract. Inside it lives "
                 "a method, create notification, and its job is to return a "
                 "product object."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(FadeIn(creator, shift=DOWN * 0.3), run_time=T(t, 0.3))
            self.play(Create(ret), FadeIn(ret_lbl), run_time=T(t, 0.2))
            self.play(GrowFromCenter(circ), run_time=T(t, 0.2))

        with self.voiceover(
            text="That factory method promises a product, but it does not "
                 "decide which one. Concrete creators, one for email, one for "
                 "SMS, and one for push, fill in that decision."
        ) as t:
            self.play(FadeOut(ret, ret_lbl, circ), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in ccs],
                                  lag_ratio=0.3, run_time=T(t, 0.4)))
            self.play(*[Create(a) for a in inh_c], run_time=T(t, 0.2))

        with self.voiceover(
            text="Now the product side. Notification is a common interface, "
                 "and EmailNotification, SMSNotification, and "
                 "PushNotification all implement it."
        ) as t:
            self.play(FadeIn(prod, shift=UP * 0.2), run_time=T(t, 0.2))
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in pps],
                                  lag_ratio=0.3, run_time=T(t, 0.4)))
            self.play(*[Create(a) for a in inh_p], run_time=T(t, 0.2))

        lbl = txt("creates", 18, C_CON).move_to(P(1.55, -0.55))
        with self.voiceover(
            text="Each concrete creator produces its matching product. The "
                 "creator defines a factory method, and the concrete creator "
                 "subclasses override that method to return the right "
                 "product."
        ) as t:
            self.play(*[Create(a) for a in creates], FadeIn(lbl),
                      run_time=T(t, 0.4))
            self.play(*[Indicate(c, color=C_FOC) for c in ccs], run_time=1.2)

        a_cl = arr(client.get_right(), creator.get_left(), C_TXT)
        with self.voiceover(
            text="The client does not choose and construct every concrete "
                 "product itself. It simply uses the creator's workflow."
        ) as t:
            self.play(FadeIn(client, shift=RIGHT * 0.3), Create(a_cl),
                      run_time=T(t, 0.4))

        dot = Dot(client.get_right(), radius=0.14, color=C_FOC)
        self.add(dot)
        with self.voiceover(
            text="Follow the flow. The client calls the creator. The creator "
                 "calls its factory method. The factory method returns a "
                 "concrete product. And that object travels back to the "
                 "client."
        ) as t:
            self.play(go(dot, [client.get_right(), creator.get_left()]),
                      Indicate(creator, color=C_FOC), run_time=T(t, 0.15))
            self.play(go(dot, [creator.get_left(), ccs[0].get_top(),
                               ccs[0].get_center()]),
                      Indicate(ccs[0], color=C_FOC), run_time=T(t, 0.2))
            spot = P(xs[0], -1.2)
            c2 = obj("obj", C_CON, 0.3, 11).move_to(spot)
            self.play(go(dot, [ccs[0].get_center(), spot]), run_time=T(t, 0.15))
            self.play(ReplacementTransform(dot, c2), Indicate(pps[0], color=C_OK),
                      run_time=T(t, 0.1))
            self.play(go(c2, [spot, P(-3.75, -1.2), P(-3.75, 2.45),
                              client.get_right()]), run_time=T(t, 0.3))
            self.play(Indicate(client, color=C_OK))
            self.play(FadeOut(c2))

        newhead = self.head("Key idea: separate WHO decides from WHO uses")
        with self.voiceover(
            text="That is the key idea. We separate the decision about which "
                 "concrete product to create from the code that uses that "
                 "product. And notice, this is not the same as a function "
                 "full of if statements. We will compare the two shortly."
        ) as t:
            self.play(Transform(head, newhead), run_time=T(t, 0.2))
            self.play(Circumscribe(creator, color=C_FOC),
                      Circumscribe(client, color=C_FOC), run_time=T(t, 0.3))
        self.finish()


# ================================================================ SCENE 6
class Scene06Python(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("Python implementation", corner=True)
        A = Arch()
        L = P(-2.9, 0.2)

        # ---- product interface
        p = CodePanel(PY_PRODUCT, 20, "notification.py", 7.4).move_to(L)
        with self.voiceover(
            text="Let us build it in Python, starting with the product "
                 "interface. We import ABC and abstractmethod from the abc "
                 "module. ABC lets us define an abstract base class, a class "
                 "that exists to be extended."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(*p.open(), run_time=0.6)
            self.play(p.reveal(0, 2, T(t, 0.3)))
            h = p.hl(0)
            self.play(FadeIn(h))
            self.play(Transform(h, p.hl(2)))
        with self.voiceover(
            text="The abstractmethod decorator says every concrete subclass "
                 "must implement send. That gives the client one reliable "
                 "contract, so it can rely on the interface instead of "
                 "concrete implementation details."
        ) as t:
            self.play(p.reveal(3, 5, T(t, 0.3)))
            self.play(Transform(h, p.hl(3, 4)), FadeIn(A.prod),
                      run_time=T(t, 0.3))
        self.play(FadeOut(h, p), run_time=0.5)

        # ---- concrete products
        p = CodePanel(PY_CONCRETE, 20, "products.py", 7.4).move_to(L)
        with self.voiceover(
            text="Now the concrete products. Each class implements the same "
                 "contract, but delivers the notification differently. Email "
                 "prints one thing, SMS prints another. And both can be "
                 "treated as a Notification."
        ) as t:
            self.play(*p.open(), run_time=0.5)
            self.play(p.reveal(0, 2, T(t, 0.25)))
            self.play(FadeIn(A.p_em), Create(A.i_p[0]), run_time=T(t, 0.15))
            self.play(p.reveal(4, 6, T(t, 0.25)))
            self.play(FadeIn(A.p_sms), Create(A.i_p[1]), run_time=T(t, 0.15))
        self.play(FadeOut(p), run_time=0.5)

        # ---- creator
        p = CodePanel(PY_CREATOR, 20, "creator.py", 7.4).move_to(L)
        with self.voiceover(
            text="Next, the heart of the pattern: the creator. The method "
                 "create notification is the factory method. It is abstract, "
                 "so the base class promises a product without choosing one."
        ) as t:
            self.play(*p.open(), run_time=0.5)
            self.play(p.reveal(0, 3, T(t, 0.3)))
            h = p.hl(1, 3)
            self.play(FadeIn(h), FadeIn(A.creator), run_time=T(t, 0.2))
        with self.voiceover(
            text="Then notify holds the reusable workflow. It has three "
                 "steps. The first step is to call the factory method."
        ) as t:
            self.play(p.reveal(5, 6, T(t, 0.3)))
            self.play(Transform(h, p.hl(6)), run_time=0.5)
        with self.voiceover(
            text="That hands back a product, some object that follows the "
                 "Notification contract."
        ) as t:
            self.play(Indicate(A.prod, color=C_FOC), run_time=T(t, 0.4))
        with self.voiceover(
            text="And the last step is simply to call send on it. Notice that "
                 "this workflow never mentions Email or SMS."
        ) as t:
            self.play(p.reveal(7, 7, 0.5))
            self.play(Transform(h, p.hl(7)), run_time=0.5)
        self.play(FadeOut(h, p), run_time=0.5)

        # ---- concrete creators
        p = CodePanel(PY_CREATORS, 20, "creators.py", 7.4).move_to(L)
        with self.voiceover(
            text="Now the concrete creators. Each one overrides the factory "
                 "method and returns the product it is responsible for. "
                 "EmailCreator returns an EmailNotification, and SMSCreator "
                 "returns an SMSNotification."
        ) as t:
            self.play(*p.open(), run_time=0.5)
            self.play(p.reveal(0, 2, T(t, 0.25)))
            self.play(FadeIn(A.c_em), Create(A.i_c[0]), Create(A.cr[0]),
                      run_time=T(t, 0.15))
            self.play(p.reveal(4, 6, T(t, 0.25)))
            self.play(FadeIn(A.c_sms), Create(A.i_c[1]), Create(A.cr[1]),
                      run_time=T(t, 0.15))
        self.play(FadeOut(p), run_time=0.5)

        # ---- usage
        u = CodePanel(PY_USAGE, 20, "main.py", 7.4).move_to(P(-2.9, 0.8))
        o = CodePanel(OUTPUT, 20, "output", 7.4).move_to(P(-2.9, -2.4))
        with self.voiceover(
            text="Time to use it. The application chooses an EmailCreator and "
                 "calls notify. Watch the object travel. The factory method "
                 "creates an email notification, it comes back, and send "
                 "prints the message."
        ) as t:
            self.play(*u.open(), *o.open(), run_time=0.5)
            self.play(FadeIn(A.client), Create(A.a_cl), run_time=0.6)
            self.play(u.reveal(0, 1, 0.8))
            h = u.hl(0, 1)
            self.play(FadeIn(h))
            c = self.fly(A, "email", "email", rt=T(t, 0.5, hi=5))
            self.play(o.reveal(0, 0, 0.6), FadeOut(c))
        with self.voiceover(
            text="Now the same code path with an SMSCreator. Same workflow, "
                 "different product, and the output changes accordingly."
        ) as t:
            self.play(u.reveal(3, 4, 0.8))
            self.play(Transform(h, u.hl(3, 4)))
            c = self.fly(A, "sms", "sms", rt=T(t, 0.5, hi=5))
            self.play(o.reveal(1, 1, 0.6), FadeOut(c))
        note = txt("Add Push: one new product + one new creator", 20, C_FOC
                   ).move_to(P(-2.9, -3.7))
        with self.voiceover(
            text="Notice that the application still chooses which creator to "
                 "use. Factory Method does not erase that decision. It moves "
                 "the product decision out of the workflow. And adding push "
                 "notifications just means implementing the same product and "
                 "creator contracts."
        ) as t:
            self.play(Indicate(u, color=C_FOC), run_time=T(t, 0.3))
            self.play(FadeIn(note, shift=UP * 0.2))
        self.finish()


# ================================================================ SCENE 7
class Scene07Java(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("Java implementation", corner=True)
        A = Arch()
        L = P(-2.9, 0.2)

        p = CodePanel(JV_PRODUCT, 19, "Notification.java", 7.4).move_to(L)
        with self.voiceover(
            text="Now the same idea in Java. Java expresses it with "
                 "interfaces, classes, inheritance, and method overriding. "
                 "The product interface is tiny: one method, send, that takes "
                 "a String and returns nothing."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(*p.open(), run_time=0.5)
            self.play(p.reveal(0, 2, T(t, 0.4)))
            h = p.hl(1)
            self.play(FadeIn(h), FadeIn(A.prod))
        self.play(FadeOut(h, p), run_time=0.5)

        p = CodePanel(JV_CONCRETE, 19, "Products.java", 7.4).move_to(L)
        with self.voiceover(
            text="The concrete products use the implements keyword. That is a "
                 "promise to provide every method in the interface. Because "
                 "both classes implement Notification, we can treat either "
                 "one as a Notification object."
        ) as t:
            self.play(*p.open(), run_time=0.5)
            self.play(p.reveal(0, 4, T(t, 0.25)))
            h = p.hl(0)
            self.play(FadeIn(h), FadeIn(A.p_em), Create(A.i_p[0]),
                      run_time=T(t, 0.15))
            self.play(p.reveal(6, 10, T(t, 0.25)))
            self.play(Transform(h, p.hl(6)), FadeIn(A.p_sms),
                      Create(A.i_p[1]), run_time=T(t, 0.15))
        self.play(FadeOut(h, p), run_time=0.5)

        p = CodePanel(JV_CREATOR, 19, "NotificationCreator.java", 7.4).move_to(L)
        with self.voiceover(
            text="The abstract creator has two members. The method "
                 "createNotification is abstract, so it is the factory method "
                 "with no body."
        ) as t:
            self.play(*p.open(), run_time=0.5)
            self.play(p.reveal(0, 1, T(t, 0.3)))
            h = p.hl(1)
            self.play(FadeIn(h), FadeIn(A.creator), run_time=T(t, 0.2))
        with self.voiceover(
            text="And notifyUser is the reusable workflow. It creates the "
                 "product by calling the factory method, then calls send on "
                 "it."
        ) as t:
            self.play(p.reveal(3, 7, T(t, 0.4)))
            self.play(Transform(h, p.hl(3, 6)), run_time=0.5)
        self.play(FadeOut(h, p), run_time=0.5)

        p = CodePanel(JV_CREATORS, 19, "Creators.java", 7.4).move_to(L)
        with self.voiceover(
            text="The concrete creators extend the abstract class. The "
                 "extends keyword sets up the inheritance relationship. The "
                 "Override annotation tells the compiler we are implementing "
                 "the inherited factory method, and each creator returns its "
                 "own product with the new keyword."
        ) as t:
            self.play(*p.open(), run_time=0.5)
            self.play(p.reveal(0, 5, T(t, 0.3)))
            h = p.hl(0)
            self.play(FadeIn(h), FadeIn(A.c_em), Create(A.i_c[0]),
                      Create(A.cr[0]), run_time=T(t, 0.15))
            self.play(Transform(h, p.hl(1)), run_time=T(t, 0.1))
            self.play(p.reveal(7, 12, T(t, 0.3)))
            self.play(Transform(h, p.hl(7)), FadeIn(A.c_sms),
                      Create(A.i_c[1]), Create(A.cr[1]), run_time=T(t, 0.15))
        self.play(FadeOut(*[m for m in self.mobjects if m is not head]),
                  run_time=0.7)

        m = CodePanel(JV_MAIN, 20, "Main.java", 11).move_to(P(0, 1.2))
        b1 = Box("creator", C_ABS, 3.6, 1.2, 18,
                 sub="declared type: NotificationCreator").move_to(P(-4.4, -2.5))
        b2 = Box("EmailCreator object", C_CON, 3.6, 1.2, 18,
                 sub="actual type at runtime").move_to(P(0, -2.5))
        b3 = Box("createNotification()", C_FOC, 3.6, 1.2, 18,
                 sub="the override runs").move_to(P(4.4, -2.5))
        a1 = arr(b1.get_right(), b2.get_left(), C_TXT)
        a2 = arr(b2.get_right(), b3.get_left(), C_TXT)
        with self.voiceover(
            text="Here is a valid entry point. The variable's type is "
                 "NotificationCreator, the abstraction. First it holds an "
                 "EmailCreator, then it holds an SMSCreator."
        ) as t:
            self.play(*m.open(), run_time=0.5)
            self.play(m.reveal(0, 8, T(t, 0.5, hi=5)))
            h = m.hl(2, 3)
            self.play(FadeIn(h))
            self.play(Transform(h, m.hl(5, 6)), run_time=0.8)
        with self.voiceover(
            text="At runtime, Java uses dynamic dispatch. It runs the "
                 "overridden createNotification of whichever object the "
                 "variable refers to. So the concrete creator determines the "
                 "product type, while the client code stays the same."
        ) as t:
            self.play(Transform(h, m.hl(2, 3)), FadeIn(b1), run_time=T(t, 0.2))
            self.play(Create(a1), FadeIn(b2), run_time=T(t, 0.2))
            self.play(Create(a2), FadeIn(b3), run_time=T(t, 0.2))
        o = CodePanel(OUTPUT, 20, "output", 7.4).move_to(P(0, -2.3))
        with self.voiceover(
            text="Run it, and you get the same two lines of output as the "
                 "Python version."
        ) as t:
            self.play(FadeOut(b1, b2, b3, a1, a2, h), run_time=0.5)
            self.play(*o.open(), run_time=0.4)
            self.play(o.reveal(0, 1, T(t, 0.4)))
        with self.voiceover(
            text="Keep in mind that these are two separate, self-contained "
                 "implementations. Same design idea, different syntax."
        ) as t:
            self.play(Indicate(o, color=C_OK), run_time=T(t, 0.4))
        self.finish()


# ================================================================ SCENE 8
class Scene08Compare(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("Python versus Java")
        hp = txt("Python", 30, C_CON, weight=BOLD).move_to(P(-4.6, 2.55))
        hj = txt("Java", 30, C_ABS, weight=BOLD).move_to(P(4.6, 2.55))
        rows = [
            ("Shared product\ncontract", "class Notification(ABC):",
             "interface Notification {"),
            ("Concrete\nproducts", "class EmailNotification(\n    Notification):",
             "class EmailNotification\nimplements Notification {"),
            ("Creator\nabstraction", "class NotificationCreator(ABC):",
             "abstract class\nNotificationCreator {"),
            ("Factory method\noverride",
             "def create_notification(self)\n-> Notification:",
             "@Override\npublic Notification createNotification()"),
            ("Object returned\nto the client", "return EmailNotification()",
             "return new EmailNotification();"),
        ]
        ys = [1.5, 0.4, -0.7, -1.8, -2.9]
        groups = []
        for (lab, py, jv), y in zip(rows, ys):
            mid = fit(txt(lab, 18, C_FOC), 2.4).move_to(P(0, y))
            cells = VGroup()
            for s, x, col in ((py, -4.6, C_CON), (jv, 4.6, C_ABS)):
                r = RoundedRectangle(corner_radius=0.1, width=4.5, height=0.95,
                                     stroke_color=col, stroke_width=2,
                                     fill_color=col, fill_opacity=0.08
                                     ).move_to(P(x, y))
                c = fit(Text(s, font=MONO, font_size=16, color=C_TXT,
                             disable_ligatures=True), 4.2, 0.8).move_to(r)
                cells.add(VGroup(r, c))
            groups.append((mid, cells))

        with self.voiceover(
            text="Let us compare the two. On the left, Python. On the right, "
                 "Java. We will walk through five parts of the pattern."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(FadeIn(hp), FadeIn(hj), run_time=0.8)

        lines = [
            "First, the shared product contract. Python uses an abstract base "
            "class, while Java uses an interface.",
            "Second, the concrete products. Python subclasses the base class, "
            "and Java implements the interface.",
            "Third, the creator abstraction. It is an abstract base class in "
            "Python, and an abstract class in Java.",
            "Fourth, the factory method override. Both languages let the "
            "subclass replace the creation step. Java marks it with Override.",
            "Fifth, the object returned to the client. In both cases, the "
            "client receives a product that follows the shared contract.",
        ]
        for (mid, cells), line in zip(groups, lines):
            with self.voiceover(text=line) as t:
                self.play(FadeIn(mid), FadeIn(cells[0]), FadeIn(cells[1]),
                          run_time=T(t, 0.4))
        with self.voiceover(
            text="The syntax changes, but the design principle does not. And "
                 "neither language is universally better for this pattern."
        ) as t:
            self.play(*[Indicate(g[1], color=C_FOC, scale_factor=1.03)
                        for g in groups], run_time=T(t, 0.6))
        self.finish()


# ================================================================ SCENE 9
class Scene09SimpleVsFactory(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("Simple factory versus Factory Method")
        div = DashedLine(P(0, 3.0), P(0, -3.8), color=C_DIM, stroke_width=2)
        panel = CodePanel([
            "def create_notification(kind: str) -> Notification:",
            '    if kind == "email":',
            "        return EmailNotification()",
            '    if kind == "sms":',
            "        return SMSNotification()",
            '    raise ValueError("Unsupported notification type")',
        ], fs=18, title="Simple factory function", max_w=6.3).move_to(P(-3.55, 1.3))

        with self.voiceover(
            text="Now for a distinction that confuses many beginners. Here "
                 "is a simple factory: one function takes a string and "
                 "returns the matching object. The function both selects the "
                 "product and creates it."
        ) as t:
            self.play(Write(head), Create(div), run_time=1)
            self.play(*panel.open(), run_time=0.5)
            self.play(panel.reveal(0, 5, T(t, 0.5, hi=5)))

        fbox = Box("one function decides", C_FOC, 3.6, 0.8, 18
                   ).move_to(P(-3.55, -1.0))
        prods = [obj(n, C_CON, 0.5, 12).move_to(P(x, -2.7))
                 for n, x in (("Email", -5.5), ("SMS", -3.55), ("Push", -1.6))]
        arrs = [arr(fbox.get_bottom(), p.get_top(), C_CON) for p in prods]
        cap1 = txt("Selection by if / elif", 20, C_DIM).move_to(P(-3.55, -3.6))
        with self.voiceover(
            text="For small programs, this is often the simplest and best "
                 "choice. There is nothing wrong with it."
        ) as t:
            self.play(FadeIn(fbox), run_time=0.5)
            self.play(*[Create(a) for a in arrs],
                      *[GrowFromCenter(p) for p in prods], run_time=T(t, 0.5))
            self.play(FadeIn(cap1))

        r_head = txt("Factory Method", 24, C_ABS, weight=BOLD).move_to(P(3.55, 2.6))
        ab = Box("NotificationCreator", C_ABS, 3.8, 0.8, 18).move_to(P(3.55, 1.5))
        ce = Box("EmailCreator", C_CON, 2.5, 0.8, 16).move_to(P(2.1, -0.1))
        cs = Box("SMSCreator", C_CON, 2.5, 0.8, 16).move_to(P(5.0, -0.1))
        pe = obj("Email", C_CON, 0.5, 12).move_to(P(2.1, -2.0))
        ps = obj("SMS", C_CON, 0.5, 12).move_to(P(5.0, -2.0))
        ia = [arr(c.get_top(), ab.get_bottom(), C_DIM) for c in (ce, cs)]
        ca = [arr(c.get_bottom(), p.get_top(), C_CON, True)
              for c, p in ((ce, pe), (cs, ps))]
        lab = [txt("overrides", 16, C_FOC).move_to(P(x, -1.0)) for x in (2.1, 5.0)]
        cap2 = txt("Selection by polymorphism", 20, C_DIM).move_to(P(3.55, -3.1))
        with self.voiceover(
            text="Factory Method works differently. Instead of one function "
                 "with a conditional, we have a creator class with a factory "
                 "method, and subclasses override that method. The choice is "
                 "made by polymorphism: which subclass you hold decides which "
                 "product you get."
        ) as t:
            self.play(FadeIn(r_head), FadeIn(ab), run_time=T(t, 0.15))
            self.play(FadeIn(ce), FadeIn(cs), *[Create(a) for a in ia],
                      run_time=T(t, 0.2))
            self.play(*[Create(a) for a in ca], GrowFromCenter(pe),
                      GrowFromCenter(ps), *[FadeIn(l) for l in lab],
                      run_time=T(t, 0.2))
            self.play(FadeIn(cap2))

        with self.voiceover(
            text="This is useful when the creator also has a workflow, like "
                 "notify, that should be reused and extended through "
                 "subclassing."
        ) as t:
            self.play(Indicate(ab, color=C_FOC), run_time=T(t, 0.5))
        with self.voiceover(
            text="So a simple factory is not a bad design. It is a simpler "
                 "one. Factory Method pays for extra structure with extra "
                 "flexibility, and you should only buy that flexibility when "
                 "you need it."
        ) as t:
            self.play(Indicate(fbox, color=C_OK), Indicate(ab, color=C_OK),
                      run_time=T(t, 0.5))
        self.finish()


# ================================================================ SCENE 10
class Scene10RealWorld(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("Where does Factory Method show up?")
        items = ["Notification providers", "Document exporters",
                 "Report generators", "Plugin systems",
                 "Application-specific\nintegrations",
                 "Frameworks that let\nsubclasses customize creation"]
        cols = [C_CON, C_APP, C_ABS, C_CON, C_APP, C_ABS]
        pos = [P(-4.4, 1.2), P(0, 1.2), P(4.4, 1.2),
               P(-4.4, -0.7), P(0, -0.7), P(4.4, -0.7)]
        cards = []
        for s, c, p_ in zip(items, cols, pos):
            r = RoundedRectangle(corner_radius=0.15, width=4.0, height=1.3,
                                 stroke_color=c, stroke_width=3, fill_color=c,
                                 fill_opacity=0.12).move_to(p_)
            tx = fit(txt(s, 20, C_TXT), 3.7, 1.0).move_to(r)
            cards.append(VGroup(r, tx))
        with self.voiceover(
            text="Where does Factory Method show up in the real world? "
                 "Notification providers, document exporters, report "
                 "generators, plugin systems, application-specific "
                 "integrations, and frameworks that let subclasses customize "
                 "which objects they create."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards],
                                  lag_ratio=0.5, run_time=T(t, 0.8, hi=7)))

        self.play(FadeOut(*cards), run_time=0.6)
        ab = Box("ReportGenerator", C_ABS, 3.8, 0.9, 20).move_to(P(0, 2.2))
        pg = Box("PdfReportGenerator", C_CON, 3.8, 0.9, 18).move_to(P(-3.3, 0.4))
        cg = Box("CsvReportGenerator", C_CON, 3.8, 0.9, 18).move_to(P(3.3, 0.4))
        pe = obj("PDF", C_CON, 0.6, 18).move_to(P(-3.3, -1.7))
        ce = obj("CSV", C_CON, 0.6, 18).move_to(P(3.3, -1.7))
        ia = [arr(c.get_top(), ab.get_bottom(), C_DIM) for c in (pg, cg)]
        ca = [arr(c.get_bottom(), p.get_top(), C_CON, True)
              for c, p in ((pg, pe), (cg, ce))]
        cap = txt("Same structure as the notification example", 22, C_DIM
                  ).move_to(P(0, -3.2))
        with self.voiceover(
            text="Here is a report generator. A PDF generator creates a PDF "
                 "exporter, a CSV generator creates a CSV exporter, and the "
                 "surrounding workflow stays the same. It is exactly the "
                 "notification structure in a new costume."
        ) as t:
            self.play(FadeIn(ab), run_time=T(t, 0.15))
            self.play(FadeIn(pg), FadeIn(cg), *[Create(a) for a in ia],
                      run_time=T(t, 0.2))
            self.play(*[Create(a) for a in ca], GrowFromCenter(pe),
                      GrowFromCenter(ce), run_time=T(t, 0.2))
            self.play(FadeIn(cap))

        self.play(FadeOut(*[m for m in self.mobjects if m is not head]),
                  run_time=0.6)

        def panel_(title, col, x, lines_):
            r = RoundedRectangle(corner_radius=0.18, width=6.2, height=4.0,
                                 stroke_color=col, stroke_width=3,
                                 fill_color=col, fill_opacity=0.08
                                 ).move_to(P(x, 0.7))
            tt = txt(title, 28, col, weight=BOLD).move_to(P(x, 2.2))
            ls = VGroup(*[VGroup(Dot(radius=0.07, color=col), txt(s, 20))
                          .arrange(RIGHT, buff=0.2) for s in lines_]
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3
                                  ).move_to(P(x, 0.4))
            return r, tt, ls

        br, bt, bl = panel_("Benefits", C_OK, -3.5, [
            "Less coupling to concrete products",
            "Easy extension with new creators",
            "Reusable creator workflows",
            "Clear separation of responsibilities"])
        cr, ct, cl = panel_("Costs", C_BAD, 3.5, [
            "More classes and abstractions",
            "More code for a simple problem",
            "Possibly needless inheritance",
            "You still must pick a creator"])
        with self.voiceover(
            text="The benefits are real. Less coupling between clients and "
                 "concrete products. Easier extension by adding new "
                 "creators. Reusable workflows. And cleaner responsibilities."
        ) as t:
            self.play(FadeIn(br), FadeIn(bt))
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in bl],
                                  lag_ratio=0.6, run_time=T(t, 0.8)))
        with self.voiceover(
            text="But so are the costs. More classes and abstractions. More "
                 "code for a problem that may be simple. An inheritance "
                 "hierarchy you might not need. And you still have to decide "
                 "which concrete creator to instantiate."
        ) as t:
            self.play(FadeIn(cr), FadeIn(ct))
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in cl],
                                  lag_ratio=0.6, run_time=T(t, 0.8)))
        rule = VGroup(
            fit(txt("Use the pattern when object creation needs to vary and "
                    "the abstraction earns its keep.", 22, C_FOC), 12.4),
            fit(txt("Do not add a factory hierarchy just to make a small "
                    "function look sophisticated.", 22, C_TXT), 12.4),
        ).arrange(DOWN, buff=0.2).move_to(P(0, -2.8))
        with self.voiceover(
            text="So remember this rule. Use the pattern when object "
                 "creation needs to vary and the abstraction earns its keep. "
                 "Do not add a factory hierarchy just to make a small "
                 "function look sophisticated."
        ) as t:
            self.play(FadeIn(rule[0], shift=UP * 0.2), run_time=T(t, 0.3))
            self.play(FadeIn(rule[1], shift=UP * 0.2), run_time=T(t, 0.3))
        self.finish()


# ================================================================ SCENE 11
class Scene11Recap(EpisodeScene):
    def construct(self):
        self.begin()
        head = self.head("Recap")
        xs = [-4.95, -1.65, 1.65, 4.95]
        cl = Box("Client", C_APP, 2.6, 0.9, 20).move_to(P(xs[0], 2.3))
        cr = Box("Creator", C_ABS, 2.6, 0.9, 20).move_to(P(xs[1], 2.3))
        fm = Box("Factory Method", C_FOC, 2.6, 0.9, 18).move_to(P(xs[2], 2.3))
        cp = Box("Concrete Product", C_CON, 2.6, 0.9, 18).move_to(P(xs[3], 2.3))
        chain = [cl, cr, fm, cp]
        links = [arr(a.get_right(), b.get_left(), C_TXT)
                 for a, b in zip(chain[:-1], chain[1:])]
        with self.voiceover(
            text="Let us put the whole picture back together. The client "
                 "uses a creator. The creator defines a factory method. And "
                 "the factory method produces a concrete product."
        ) as t:
            self.play(Write(head), run_time=1)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in chain],
                                  lag_ratio=0.3, run_time=T(t, 0.4)))
            self.play(*[Create(l) for l in links], run_time=T(t, 0.3))

        items = ["Design patterns address recurring design problems.",
                 "Factory Method is a creational design pattern.",
                 "The creator defines a method that produces a product.",
                 "Concrete creators override that method.",
                 "The client depends on abstractions, not every concrete "
                 "product.",
                 "Python and Java express the same design idea."]
        rows = [txt("%d. %s" % (i + 1, s), 22).move_to(P(-6.3, 1.0 - i * 0.58),
                                                      aligned_edge=LEFT)
                for i, s in enumerate(items)]
        speech = [
            "Recap. One: design patterns address recurring design problems.",
            "Two: Factory Method is a creational design pattern.",
            "Three: the creator defines a method for producing a product.",
            "Four: concrete creators override that method.",
            "Five: the client depends on abstractions, rather than directly "
            "constructing every concrete product.",
            "And six: Python and Java can both implement the same design "
            "idea.",
        ]
        focus = [None, None, [cr, fm], [fm], [cl, cr], None]
        for r_, s, f in zip(rows, speech, focus):
            with self.voiceover(text=s) as t:
                self.play(FadeIn(r_, shift=RIGHT * 0.3), run_time=T(t, 0.3))
                if f:
                    self.play(*[Indicate(x, color=C_FOC) for x in f],
                              run_time=0.9)

        self.play(FadeOut(*rows), run_time=0.6)
        ghost_c = DashedVMobject(RoundedRectangle(
            corner_radius=0.12, width=3.0, height=0.9, color=C_FOC), num_dashes=40
        ).move_to(P(-0.8, -0.8))
        ghost_t = txt("PushCreator", 20, C_FOC).move_to(ghost_c)
        ghost_p = DashedVMobject(Circle(radius=0.8, color=C_FOC), num_dashes=30
                                 ).move_to(P(4.4, -0.8))
        ghost_pt = txt("Push?", 22, C_FOC).move_to(ghost_p)
        ga = arr(ghost_c.get_right(), ghost_p.get_left(), C_FOC, True)
        title = txt("Your challenge", 40, C_FOC, weight=BOLD).move_to(P(0, 0.9))
        low = fit(txt("Extend the system without modifying EmailNotification "
                      "or SMSNotification.", 24), 12.4).move_to(P(0, -2.6))
        with self.voiceover(
            text="Your next task: add a PushNotification product and a "
                 "PushCreator to both implementations. Can you extend the "
                 "system without modifying the existing email and SMS "
                 "product classes?"
        ) as t:
            self.play(Write(title), run_time=T(t, 0.2))
            self.play(Create(ghost_c), FadeIn(ghost_t), Create(ghost_p),
                      FadeIn(ghost_pt), Create(ga), run_time=T(t, 0.3))
            self.play(FadeIn(low))

        self.play(FadeOut(*self.mobjects), run_time=0.8)
        e1 = txt("The Art of Writing Better Code", 46, C_TXT, weight=BOLD
                 ).move_to(P(0, 1.6))
        e2 = txt("Design Patterns from Zero", 32, C_CON).move_to(P(0, 0.6))
        e3 = txt("Next episode: Singleton and Builder", 30, C_FOC
                 ).move_to(P(0, -1.0))
        e4 = txt("Subscribe to keep building your software engineering "
                 "toolkit", 22, C_DIM).move_to(P(0, -2.2))
        with self.voiceover(
            text="That is the power of design patterns: not more code, but "
                 "better-structured code. Subscribe for the next episode, "
                 "where we continue building our software engineering "
                 "toolkit."
        ) as t:
            self.play(FadeIn(e1, shift=UP * 0.2), run_time=T(t, 0.15))
            self.play(FadeIn(e2), run_time=0.8)
            self.play(FadeIn(e3, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(e4), run_time=0.8)
        self.wait(1.5)
