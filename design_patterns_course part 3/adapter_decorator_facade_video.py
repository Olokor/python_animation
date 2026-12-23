"""
Episode 3 - Adapter, Decorator and Facade (Python + Java)
Playlist: The Art of Writing Better Code: Design Patterns from Zero

Manim Community Edition v0.22.0 + manim-voiceover + custom EdgeTTSService.

Scenes (render in this order):
    Ep3_Intro, Ep3_Adapter, Ep3_Decorator, Ep3_Facade,
    Ep3_Comparison, Ep3_Challenge, Ep3_Closing

Print the full narration script:
    python adapter_decorator_facade_video.py --narration
"""

import re
import sys

from manim import *  # noqa: F401,F403
from manim_voiceover import VoiceoverScene

from edge_tts_service import EdgeTTSService

# ----------------------------------------------------------------------
# Visual identity
# ----------------------------------------------------------------------
C_NAVY = "#0B1026"
C_PANEL = "#141B3A"
C_BLUE = "#4C9AFF"
C_GREEN = "#3DDC84"
C_ORANGE = "#FF9F43"
C_RED = "#FF5C5C"
C_PURPLE = "#B06CFF"
C_WHITE = "#FFFFFF"
C_GREY = "#8892B0"
MONO = "Consolas"

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"

# ----------------------------------------------------------------------
# Narration (one entry per beat, shown in the order of the video)
# ----------------------------------------------------------------------
NARR = {
    # ---- Intro ----
    "hook": (
        "Have you ever tried to connect two things that were never designed "
        "to work together? Or wished you could add a new feature without "
        "rewriting the code you already have? Today, we are going to solve "
        "three common software problems using three powerful design patterns."
    ),
    "intro_plug": (
        "First, a charger plug that does not fit the wall socket. "
        "Two things, built separately, that simply cannot connect."
    ),
    "intro_burger": (
        "Second, a plain burger. Cheese, then lettuce, then tomato. "
        "Each topping is added one at a time, and nobody rebuilds the burger."
    ),
    "intro_hotel": (
        "Third, a hotel guest who needs a room, a payment, and a key card. "
        "Instead of visiting every department, the guest talks to one receptionist."
    ),
    "intro_software": (
        "In software, these become three problems. Incompatible interfaces. "
        "Adding features without modifying existing classes. "
        "And complicated systems that are hard to use."
    ),
    "intro_names": (
        "The solutions have names. The Adapter. The Decorator. And the Facade."
    ),
    "intro_recap": (
        "If you watched the earlier episodes, we already covered Factory Method, "
        "Singleton, and Builder. This episode introduces three more ways to make "
        "software easier to extend, connect, and use. Let's begin."
    ),
    # ---- Adapter ----
    "ad_title": "Pattern one. The Adapter.",
    "ad_analogy": (
        "Imagine travelling to another country. Your charger works perfectly, "
        "but its plug does not fit the wall socket."
    ),
    "ad_fail": (
        "You could try to force it, but they were built to work differently. "
        "The connection fails."
    ),
    "ad_fix": (
        "You do not redesign your charger, and you do not rip out the wall socket. "
        "You use a travel adapter that sits in the middle and translates one "
        "connection into the other."
    ),
    "ad_idea": (
        "That is the Adapter pattern. It allows incompatible interfaces to work "
        "together by translating one interface into another."
    ),
    "ad_software": (
        "In code, incompatible usually means two classes expose different method "
        "names, or expect different data formats. Here, our checkout expects "
        "a method called pay. But the old payment gateway only offers "
        "make payment."
    ),
    "ad_py_1a": (
        "Let's see it in Python. The old gateway has a make payment method. "
        "It prints that it paid using the old gateway."
    ),
    "ad_py_1b": (
        "The Checkout class receives a gateway, and its complete payment method "
        "calls gateway dot pay. Checkout expects a pay method."
    ),
    "ad_py_1c": (
        "But the old gateway has no pay method. This is a genuine mismatch."
    ),
    "ad_py_2a": (
        "So we write a PaymentAdapter. It holds the old gateway."
    ),
    "ad_py_2b": (
        "And it exposes the pay method that Checkout expects. Inside, it simply "
        "delegates to make payment on the existing gateway."
    ),
    "ad_py_2c": (
        "Now we create the gateway, wrap it in the adapter, hand the adapter to "
        "Checkout, and complete a payment of fifty."
    ),
    "ad_py_flow1": (
        "Watch the call travel. Checkout calls pay on the adapter. The adapter "
        "translates it into make payment, and passes it to the old gateway."
    ),
    "ad_py_flow2": (
        "The output is: Paid fifty dollars using the old gateway. Neither Checkout "
        "nor the old gateway had to change. One note: this is a simplified "
        "teaching example, not production payment code."
    ),
    "ad_java_1a": (
        "Now Java. Java likes explicit contracts, so we start with an interface "
        "called PaymentGateway, with a pay method. This is what our checkout expects."
    ),
    "ad_java_1b": (
        "The old gateway is a separate class with a make payment method. "
        "It does not implement our interface."
    ),
    "ad_java_2a": (
        "The PaymentAdapter implements PaymentGateway, so it promises a pay method. "
        "It also holds an old gateway."
    ),
    "ad_java_2b": (
        "Inside pay, it calls make payment on the old gateway. "
        "Same idea as Python, with the contract written down."
    ),
    "ad_java_3a": (
        "Checkout depends only on the PaymentGateway interface. "
        "It has no idea an old gateway exists."
    ),
    "ad_java_3b": (
        "To use it, we create a Checkout with a PaymentAdapter that wraps an "
        "OldPaymentGateway, and complete a payment of fifty."
    ),
    "ad_java_flow": (
        "The object connections match the Python version. And because Java's "
        "double type prints with a decimal point, the output reads: Paid fifty "
        "point zero dollars using the old gateway."
    ),
    "ad_when": (
        "When should you use an Adapter? When connecting a legacy system to a new "
        "application. When integrating a third party library with a different "
        "interface. And when converting data from one format into the format "
        "another component expects."
    ),
    "ad_when2": (
        "Use it when you need compatibility without changing existing classes. "
        "If both interfaces already work together, you do not need one."
    ),
    # ---- Decorator ----
    "de_title": "Pattern two. The Decorator.",
    "de_analogy": (
        "Think of customizing a burger. You start with a plain burger. "
        "The customer adds cheese, lettuce, tomatoes, and sauce. Each addition "
        "improves the burger, but the original burger is never rewritten for "
        "every possible combination."
    ),
    "de_idea": (
        "The Decorator pattern adds behavior or responsibilities to an object by "
        "wrapping it, without modifying the original object. Decorators can add "
        "behavior dynamically, and several of them can be combined."
    ),
    "de_burger1": "We start with a basic burger. It costs five dollars.",
    "de_burger2": (
        "Wrap it in a cheese decorator. The price becomes six dollars."
    ),
    "de_burger3": (
        "Add a sauce decorator. Now it costs six dollars fifty."
    ),
    "de_burger4": (
        "And a bacon decorator. Eight dollars fifty. Notice the original burger "
        "is still sitting unchanged in the middle, wrapped by everything else."
    ),
    "de_py_1a": (
        "Now the code. For a compact example, we will use coffee. "
        "Coffee is the original object. Its cost method returns three dollars."
    ),
    "de_py_1b": (
        "CoffeeDecorator holds another coffee object, and its cost method "
        "simply delegates to it."
    ),
    "de_py_2a": (
        "MilkDecorator adds fifty cents on top of whatever it wraps."
    ),
    "de_py_2b": (
        "CaramelDecorator adds seventy five cents."
    ),
    "de_py_2c": (
        "We start with plain coffee, wrap it in milk, then wrap that in caramel, "
        "and print the cost."
    ),
    "de_py_flow1": (
        "Watch the calls flow through the wrappers. Caramel asks milk, milk asks "
        "the coffee. The coffee answers three dollars."
    ),
    "de_py_flow2": (
        "Milk adds fifty cents, giving three fifty. Caramel adds seventy five "
        "cents. The final result is four point two five. The wrappers keep the "
        "cost interface, while adding their own behavior."
    ),
    "de_java_1a": (
        "In Java, Coffee is an interface with a cost method, and SimpleCoffee "
        "is the original object."
    ),
    "de_java_1b": (
        "CoffeeDecorator is an abstract class. It implements Coffee, so a "
        "decorator can be used anywhere a coffee is expected, and it holds "
        "the coffee it wraps."
    ),
    "de_java_2a": (
        "MilkDecorator calls the wrapped coffee's cost and adds fifty cents."
    ),
    "de_java_2b": (
        "CaramelDecorator does the same with seventy five cents."
    ),
    "de_java_3": (
        "We wrap the coffee in milk, then in caramel, and print the cost. "
        "The result is four point two five, exactly like Python."
    ),
    "de_inherit1": (
        "Why not just use inheritance? Imagine one subclass for every combination "
        "of toppings. Milk coffee. Caramel coffee. Milk and caramel coffee. "
        "Then vanilla, then whipped cream."
    ),
    "de_inherit2": (
        "With four optional extras there are sixteen combinations, and the "
        "number doubles with every new extra. That is unnecessary complexity."
    ),
    "de_inherit3": (
        "With decorators, you write four small wrappers and combine them at "
        "runtime, in whatever order you need."
    ),
    "de_caution": (
        "Decorators are not always better, though. Too many nested wrappers can "
        "make debugging harder, because a call travels through many layers."
    ),
    "de_real": (
        "In the real world, you see this idea when adding logging or timing around "
        "a function, adding features to a stream, applying middleware layers to a "
        "request, or extending an object with optional behavior."
    ),
    "de_python_syntax": (
        "One clarification. Python's at decorator syntax is a related idea, "
        "but it is not automatically the same thing as the classic object "
        "oriented Decorator pattern."
    ),
    # ---- Facade ----
    "fa_title": "Pattern three. The Facade.",
    "fa_analogy": (
        "Imagine checking into a hotel. You should not have to personally "
        "coordinate room allocation, payment, housekeeping, and key card "
        "activation. You speak to the receptionist, who coordinates the "
        "departments for you."
    ),
    "fa_idea": (
        "The Facade pattern provides a simple interface to a complicated subsystem."
    ),
    "fa_problem": (
        "Here is the complexity. A guest tries to contact the room service, "
        "payment, key card, and booking systems independently. Too many steps."
    ),
    "fa_fix": (
        "Now we add a hotel facade. The guest talks only to the facade, "
        "and the facade talks to the subsystems."
    ),
    "fa_flow": (
        "One request, check in, goes to the facade. The facade coordinates the "
        "booking, payment, and key card systems behind the scenes."
    ),
    "fa_clarify": (
        "The facade coordinates the subsystem. It does not magically remove "
        "the complexity, and the subsystems are still there."
    ),
    "fa_py_1": (
        "In Python, we have three small subsystems. Booking reserves a room. "
        "Payment processes a payment. And the key card system activates a key."
    ),
    "fa_py_2a": (
        "The HotelFacade creates the subsystem objects it needs."
    ),
    "fa_py_2b": (
        "Its check in method coordinates all three, in the right order, "
        "behind one convenient method."
    ),
    "fa_py_2c": (
        "The client just creates a hotel and calls check in."
    ),
    "fa_py_out": (
        "The output appears in sequence. Room reserved. Payment processed. "
        "Key card activated."
    ),
    "fa_java_1": (
        "The Java subsystems are the same three classes, each with one method "
        "that prints its message."
    ),
    "fa_java_2a": (
        "The HotelFacade holds a booking system, a payment system, and a key "
        "card system as private fields."
    ),
    "fa_java_2b": (
        "Its check in method calls them in order."
    ),
    "fa_java_3": (
        "The client interacts with HotelFacade, rather than coordinating every "
        "subsystem itself. Same three lines of output."
    ),
    "fa_when": (
        "Use a facade to simplify a complicated API, to provide a convenient "
        "entry point into a legacy subsystem, or to coordinate several "
        "components for a common task."
    ),
    "fa_when2": (
        "A good facade simplifies the common workflow, without preventing "
        "advanced users from reaching the subsystem directly when they need to."
    ),
    # ---- Comparison ----
    "cmp_title": "Let's put all three side by side.",
    "cmp_adapter": (
        "The Adapter solves the problem of interfaces that do not match. "
        "It translates one interface into another."
    ),
    "cmp_decorator": (
        "The Decorator solves the need for extra behavior without changing the "
        "original class. It wraps an object to add behavior."
    ),
    "cmp_facade": (
        "The Facade solves a subsystem that is complicated to use. "
        "It provides a simpler entry point."
    ),
    "cmp_memory": (
        "A quick memory aid. Adapter: make incompatible things work together. "
        "Decorator: add features by wrapping. Facade: make complicated things "
        "easier to use."
    ),
    "cmp_series": (
        "Remember the earlier episodes. Factory Method creates objects without "
        "tightly coupling code to concrete classes. Singleton controls access to "
        "a single shared instance. Builder constructs complex objects step by step. "
        "And today, Adapter connects incompatible interfaces, Decorator extends "
        "behavior through composition, and Facade simplifies interaction with a "
        "subsystem."
    ),
    "cmp_tools": (
        "One important point. Not every project needs these patterns. "
        "Patterns are tools for specific problems, not rules that must be "
        "followed everywhere."
    ),
    # ---- Challenge ----
    "ch_intro": "Quick challenge. Three scenarios. Pause and think before each answer.",
    "ch_1": (
        "Scenario one. Your application must use a third party library whose "
        "method names differ from the interface your code expects. Which pattern?"
    ),
    "ch_1a": "The Adapter. It translates the library's interface into the one you expect.",
    "ch_2": (
        "Scenario two. You want to add logging to an object without modifying its "
        "original class. Which pattern might fit?"
    ),
    "ch_2a": "The Decorator. Wrap the object, and add logging around its methods.",
    "ch_3": (
        "Scenario three. Your application needs to coordinate five complicated "
        "services through one simple operation. Which pattern?"
    ),
    "ch_3a": "The Facade. One simple entry point in front of the five services.",
    # ---- Closing ----
    "cl_recap": (
        "Software design patterns are not magic tricks. They are reusable ways "
        "of solving common design problems. Adapter helps incompatible interfaces "
        "work together. Decorator lets you add behavior without changing the "
        "original object. And Facade gives you a simpler way to use complicated "
        "systems."
    ),
    "cl_comment": (
        "Tell me in the comments: which pattern did you find the easiest to "
        "understand?"
    ),
    "cl_next": (
        "In Episode four, we will look at Observer, Strategy, and Command. "
        "Patterns for responding to changes, choosing behavior, and representing "
        "actions as objects."
    ),
    "cl_end": (
        "This was The Art of Writing Better Code. If this helped, subscribe, "
        "so you do not miss the next episode. See you there."
    ),
}


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
def T(tracker, frac, lo=0.4):
    """Animation run time as a fraction of the real voiceover duration."""
    return max(lo, tracker.duration * frac)


def class_box(name, color, width=3.2, height=1.0, size=24, font=MONO):
    rect = RoundedRectangle(
        corner_radius=0.15, width=width, height=height, color=color,
        fill_color=color, fill_opacity=0.18, stroke_width=3,
    )
    if font:
        txt = Text(name, font=font, font_size=size, color=C_WHITE)
    else:
        txt = Text(name, font_size=size, color=C_WHITE)
    if txt.width > width - 0.3:
        txt.scale_to_fit_width(width - 0.3)
    txt.move_to(rect)
    return VGroup(rect, txt)


def small_label(text, color=C_WHITE, size=22, font=None):
    if font:
        return Text(text, font=font, font_size=size, color=color)
    return Text(text, font_size=size, color=color)


def section_title(text, color):
    t = Text(text, font_size=38, color=color, weight=BOLD)
    t.to_edge(UP, buff=0.35)
    line = Line(LEFT * 2.2, RIGHT * 2.2, color=color, stroke_width=3)
    line.next_to(t, DOWN, buff=0.12)
    return VGroup(t, line)


def red_x(scale=0.35):
    return VGroup(
        Line(UL * scale, DR * scale, color=C_RED, stroke_width=9),
        Line(UR * scale, DL * scale, color=C_RED, stroke_width=9),
    )


def green_check(scale=0.4):
    m = VMobject(color=C_GREEN, stroke_width=9)
    m.set_points_as_corners([
        LEFT * 0.5 * scale + UP * 0.0,
        LEFT * 0.15 * scale + DOWN * 0.5 * scale,
        RIGHT * 0.7 * scale + UP * 0.6 * scale,
    ])
    return m


def arrow(a, b, color=C_GREEN, start_edge=RIGHT, end_edge=LEFT):
    return Arrow(
        a.get_edge_center(start_edge), b.get_edge_center(end_edge),
        buff=0.1, color=color, stroke_width=6,
        max_tip_length_to_length_ratio=0.3,
    )


# ---- Code panel -------------------------------------------------------
PY_KW = ["def", "class", "self", "return", "print"]
JAVA_KW = [
    "interface", "class", "void", "double", "implements", "extends",
    "abstract", "private", "protected", "final", "new", "return",
    "public", "super", "this",
]


def _code_colors(line, language):
    kws = PY_KW if language == "python" else JAVA_KW
    pattern = (
        r'(?P<str>f?"[^"]*")'
        r"|(?P<ann>@Override)"
        r"|(?P<kw>\b(?:" + "|".join(kws) + r")\b)"
        r"|(?P<num>\b\d+(?:\.\d+)?\b)"
    )
    colors = {}
    for m in re.finditer(pattern, line):
        key = "[%d:%d]" % (m.start(), m.end())
        if m.lastgroup == "str":
            colors[key] = C_GREEN
        elif m.lastgroup == "kw":
            colors[key] = C_PURPLE
        elif m.lastgroup == "ann":
            colors[key] = C_GREY
        else:
            colors[key] = C_ORANGE
    return colors


class CodePanel(VGroup):
    """Monospace code block built line by line (robust across Manim versions)."""

    def __init__(self, lines, language="python", font_size=22,
                 max_w=12.4, max_h=5.6, **kwargs):
        super().__init__(**kwargs)
        cw = Text("0" * 20, font=MONO, font_size=font_size).width / 20.0
        pitch = 0.42 * font_size / 22.0
        body = VGroup()
        self.anchors = []
        for i, raw in enumerate(lines):
            y = -i * pitch
            anchor = Dot(point=[0, y, 0], radius=0.001,
                         fill_opacity=0, stroke_opacity=0)
            body.add(anchor)
            self.anchors.append(anchor)
            if raw.strip() == "":
                continue
            indent = len(raw) - len(raw.lstrip(" "))
            s = raw.strip()
            t = Text(s, font=MONO, font_size=font_size, color=C_WHITE,
                     t2c=_code_colors(s, language))
            t.move_to([indent * cw + t.width / 2.0, y, 0])
            body.add(t)
        self.bg = RoundedRectangle(
            corner_radius=0.2, width=body.width + 0.7, height=body.height + 0.55,
            fill_color=C_PANEL, fill_opacity=1, stroke_color=C_GREY,
            stroke_width=2,
        ).move_to(body)
        self.add(self.bg, body)
        if self.width > max_w:
            self.scale_to_fit_width(max_w)
        if self.height > max_h:
            self.scale_to_fit_height(max_h)

    def highlight(self, a, b=None, color=C_ORANGE):
        b = a if b is None else b
        ya = self.anchors[a].get_center()[1]
        yb = self.anchors[b].get_center()[1]
        p = abs(self.anchors[0].get_center()[1] - self.anchors[1].get_center()[1])
        left = self.bg.get_left()[0] + 0.1
        right = self.bg.get_right()[0] - 0.1
        rect = Rectangle(
            width=right - left, height=(ya - yb) + p, stroke_color=color,
            stroke_width=3, fill_color=color, fill_opacity=0.15,
        )
        rect.move_to([(left + right) / 2.0, (ya + yb) / 2.0, 0])
        return rect


class EpisodeScene(VoiceoverScene):
    def setup(self):
        super().setup()
        self.camera.background_color = C_NAVY
        self.set_speech_service(
            EdgeTTSService(voice=VOICE, rate=RATE, volume=VOLUME),
            create_subcaption=False,
        )

    def say(self, key):
        return self.voiceover(text=NARR[key])

    def code_walk(self, lines, steps, language="python", font_size=22,
                  tag=None, tag_color=C_GREY):
        """
        Show a code panel and highlight line ranges while narrating.
        steps = [(first_row, last_row, narration_key), ...]
        """
        panel = CodePanel(lines, language, font_size).move_to(DOWN * 0.45)
        extras = VGroup()
        if tag:
            badge = Text(tag, font_size=26, color=tag_color, weight=BOLD)
            badge.to_corner(UR, buff=0.4)
            extras.add(badge)
        hl = None
        for idx, (a, b, key) in enumerate(steps):
            with self.say(key) as tr:
                new = panel.highlight(a, b)
                if idx == 0:
                    self.play(FadeIn(panel), FadeIn(new), FadeIn(extras),
                              run_time=T(tr, 0.2))
                    hl = new
                else:
                    self.play(Transform(hl, new), run_time=T(tr, 0.2))
        self.play(FadeOut(panel), FadeOut(hl), FadeOut(extras), run_time=0.5)

    def title_in(self, text, color, key):
        t = section_title(text, color)
        with self.say(key) as tr:
            self.play(Write(t[0]), Create(t[1]), run_time=T(tr, 0.7))
        return t


# ======================================================================
# Scene 1 - Intro
# ======================================================================
class Ep3_Intro(EpisodeScene):
    def construct(self):
        # --- Title card + hook ---
        ep = Text("EPISODE 3", font_size=30, color=C_GREY)
        ttl = Text("Adapter, Decorator & Facade", font_size=50, color=C_WHITE,
                   weight=BOLD)
        sub = Text("Design Patterns from Zero", font_size=30, color=C_ORANGE)
        card = VGroup(ep, ttl, sub).arrange(DOWN, buff=0.35)
        q1 = Text("Two things that do not fit?", font_size=40, color=C_RED)
        q2 = Text("New features without rewriting?", font_size=40,
                  color=C_ORANGE)
        q3 = Text("Three problems. Three patterns.", font_size=40,
                  color=C_GREEN)
        with self.say("hook") as tr:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=T(tr, 0.1))
            self.play(card.animate.scale(0.6).to_edge(UP, buff=0.4),
                      run_time=T(tr, 0.08))
            for q in (q1, q2, q3):
                self.play(FadeIn(q, shift=UP * 0.2), run_time=T(tr, 0.1))
                self.wait(T(tr, 0.12))
                self.play(FadeOut(q), run_time=T(tr, 0.05, 0.2))
        self.play(FadeOut(card), run_time=0.4)

        # --- Scenario 1: plug and socket ---
        c1, c2, c3 = LEFT * 4.6, ORIGIN, RIGHT * 4.6
        plug_body = RoundedRectangle(corner_radius=0.1, width=1.3, height=0.9,
                                     color=C_BLUE, fill_color=C_BLUE,
                                     fill_opacity=0.25)
        prongs = VGroup(*[
            Rectangle(width=0.45, height=0.1, color=C_BLUE, fill_opacity=1)
            for _ in range(2)
        ]).arrange(DOWN, buff=0.3).next_to(plug_body, RIGHT, buff=0)
        plug = VGroup(plug_body, prongs)
        plate = RoundedRectangle(corner_radius=0.1, width=1.2, height=1.5,
                                 color=C_GREY, fill_color=C_GREY,
                                 fill_opacity=0.25)
        holes = VGroup(*[
            Circle(radius=0.13, color=C_GREY, fill_color=C_NAVY,
                   fill_opacity=1)
            for _ in range(2)
        ]).arrange(DOWN, buff=0.35).move_to(plate)
        socket = VGroup(plate, holes)
        scene1 = VGroup(plug, socket).arrange(RIGHT, buff=0.35)
        scene1.move_to(c1 + UP * 0.6)
        cap1 = small_label("Plug does not fit", C_RED, 24).next_to(scene1, DOWN, buff=0.6)

        with self.say("intro_plug") as tr:
            self.play(FadeIn(scene1), run_time=T(tr, 0.2))
            self.play(plug.animate.shift(RIGHT * 0.35), run_time=T(tr, 0.2))
            x = red_x().move_to(scene1.get_top() + UP * 0.5)
            self.play(plug.animate.shift(LEFT * 0.35), FadeIn(x),
                      FadeIn(cap1), run_time=T(tr, 0.2))

        # --- Scenario 2: burger ---
        layers = [
            ("#E0A458", C_ORANGE), ("#8B5A2B", "#8B5A2B"),
            ("#FFD54F", "#FFD54F"), ("#6BCB77", C_GREEN),
            ("#E4572E", C_RED), ("#E0A458", C_ORANGE),
        ]
        stack = VGroup()
        for fillc, strokec in layers:
            stack.add(RoundedRectangle(corner_radius=0.1, width=1.9,
                                       height=0.24, color=strokec,
                                       fill_color=fillc, fill_opacity=0.9))
        stack.arrange(UP, buff=0.04).move_to(c2 + UP * 0.6)
        cap2 = small_label("Add toppings one by one", C_GREEN, 24).next_to(
            stack, DOWN, buff=0.6).set_y(cap1.get_y())
        with self.say("intro_burger") as tr:
            for i, layer in enumerate(stack):
                self.play(FadeIn(layer, shift=DOWN * 0.3),
                          run_time=T(tr, 0.1))
            self.play(FadeIn(cap2), run_time=T(tr, 0.1))

        # --- Scenario 3: hotel ---
        guest = VGroup(
            Circle(radius=0.32, color=C_BLUE, fill_color=C_BLUE,
                   fill_opacity=0.3),
            small_label("Guest", C_WHITE, 16),
        )
        guest[1].next_to(guest[0], DOWN, buff=0.1)
        recep = class_box("Desk", C_PURPLE, 1.2, 0.8, 18, font=None)
        subs = VGroup(*[class_box(n, C_BLUE, 1.0, 0.5, 14, font=None)
                        for n in ("Room", "Pay", "Key")]).arrange(DOWN, buff=0.2)
        scene3 = VGroup(guest, recep, subs).arrange(RIGHT, buff=0.55)
        scene3.move_to(c3 + UP * 0.6)
        l0 = Arrow(guest.get_right(), recep.get_left(), buff=0.05,
                   color=C_GREEN, stroke_width=4)
        l1 = VGroup(*[Line(recep.get_right(), s.get_left(), color=C_PURPLE,
                           stroke_width=3) for s in subs])
        cap3 = small_label("One receptionist", C_PURPLE, 24).set_x(c3[0]).set_y(
            cap1.get_y())
        with self.say("intro_hotel") as tr:
            self.play(FadeIn(scene3), run_time=T(tr, 0.25))
            self.play(Create(l0), run_time=T(tr, 0.15))
            self.play(Create(l1), FadeIn(cap3), run_time=T(tr, 0.2))

        # --- Software problems ---
        p1 = small_label("Incompatible interfaces", C_RED, 22).set_x(c1[0])
        p2 = small_label("Add features safely", C_ORANGE, 22).set_x(c2[0])
        p3 = small_label("Too many steps", C_PURPLE, 22).set_x(c3[0])
        for p in (p1, p2, p3):
            p.set_y(-2.7)
        with self.say("intro_software") as tr:
            for p in (p1, p2, p3):
                self.play(FadeIn(p, shift=UP * 0.2), run_time=T(tr, 0.15))

        # --- Pattern names ---
        everything = VGroup(scene1, x, cap1, stack, cap2, scene3, l0, l1,
                            cap3, p1, p2, p3)
        names = VGroup(
            class_box("Adapter", C_ORANGE, 3.6, 1.2, 34, font=None),
            class_box("Decorator", C_ORANGE, 3.6, 1.2, 34, font=None),
            class_box("Facade", C_PURPLE, 3.6, 1.2, 34, font=None),
        )
        for n, cx in zip(names, (c1[0], c2[0], c3[0])):
            n.move_to([cx, 0, 0])
        with self.say("intro_names") as tr:
            self.play(FadeOut(everything), run_time=T(tr, 0.2))
            for n in names:
                self.play(FadeIn(n, scale=0.8), run_time=T(tr, 0.2))

        # --- Series recap ---
        prev = small_label("Before: Factory Method, Singleton, Builder",
                           C_GREY, 26).move_to(DOWN * 2.0)
        now = small_label("Now: easier to extend, connect and use",
                          C_GREEN, 26).next_to(prev, DOWN, buff=0.35)
        with self.say("intro_recap") as tr:
            self.play(FadeIn(prev), run_time=T(tr, 0.2))
            self.play(FadeIn(now), run_time=T(tr, 0.2))
        self.play(FadeOut(names), FadeOut(prev), FadeOut(now), run_time=0.6)


# ======================================================================
# Scene 2 - Adapter
# ======================================================================
PY_ADAPTER_1 = [
    "class OldPaymentGateway:",
    "    def make_payment(self, value):",
    '        print(f"Paid ${value} using the old gateway")',
    "",
    "class Checkout:",
    "    def __init__(self, gateway):",
    "        self.gateway = gateway",
    "",
    "    def complete_payment(self, amount):",
    "        self.gateway.pay(amount)",
]
PY_ADAPTER_2 = [
    "class PaymentAdapter:",
    "    def __init__(self, old_gateway):",
    "        self.old_gateway = old_gateway",
    "",
    "    def pay(self, amount):",
    "        self.old_gateway.make_payment(amount)",
    "",
    "gateway = OldPaymentGateway()",
    "adapter = PaymentAdapter(gateway)",
    "",
    "checkout = Checkout(adapter)",
    "checkout.complete_payment(50)",
]
JAVA_ADAPTER_1 = [
    "interface PaymentGateway {",
    "    void pay(double amount);",
    "}",
    "",
    "class OldPaymentGateway {",
    "    void makePayment(double value) {",
    "        System.out.println(",
    '            "Paid $" + value + " using the old gateway"',
    "        );",
    "    }",
    "}",
]
JAVA_ADAPTER_2 = [
    "class PaymentAdapter implements PaymentGateway {",
    "    private final OldPaymentGateway gateway;",
    "",
    "    PaymentAdapter(OldPaymentGateway gateway) {",
    "        this.gateway = gateway;",
    "    }",
    "",
    "    @Override",
    "    public void pay(double amount) {",
    "        gateway.makePayment(amount);",
    "    }",
    "}",
]
JAVA_ADAPTER_3 = [
    "class Checkout {",
    "    private final PaymentGateway gateway;",
    "",
    "    Checkout(PaymentGateway gateway) {",
    "        this.gateway = gateway;",
    "    }",
    "",
    "    void completePayment(double amount) {",
    "        gateway.pay(amount);",
    "    }",
    "}",
]
JAVA_ADAPTER_USE = [
    "Checkout checkout = new Checkout(",
    "    new PaymentAdapter(new OldPaymentGateway())",
    ");",
    "",
    "checkout.completePayment(50);",
]


class Ep3_Adapter(EpisodeScene):
    def construct(self):
        title = self.title_in("Adapter", C_ORANGE, "ad_title")

        # ---- Scene A: the problem ----
        charger = VGroup(class_box("PhoneCharger", C_BLUE, 2.9, 1.1, 22))
        c_prong = Rectangle(width=0.5, height=0.28, color=C_BLUE,
                            fill_opacity=1).next_to(charger[0], RIGHT, buff=0)
        charger.add(c_prong)
        socket = VGroup(class_box("WallSocket", C_GREY, 2.9, 1.1, 22))
        s_hole = Circle(radius=0.2, color=C_GREY, fill_color=C_NAVY,
                        fill_opacity=1).next_to(socket[0], LEFT, buff=-0.2)
        socket.add(s_hole)
        charger.move_to(LEFT * 4.6 + UP * 0.3)
        socket.move_to(RIGHT * 4.6 + UP * 0.3)

        with self.say("ad_analogy") as tr:
            self.play(FadeIn(charger, shift=RIGHT * 0.3),
                      FadeIn(socket, shift=LEFT * 0.3), run_time=T(tr, 0.3))

        note = small_label("They work differently.", C_RED, 30).move_to(DOWN * 2.2)
        x = red_x(0.45).move_to(UP * 0.3)
        with self.say("ad_fail") as tr:
            self.play(charger.animate.shift(RIGHT * 2.4), run_time=T(tr, 0.3))
            self.play(charger.animate.shift(LEFT * 0.3), run_time=T(tr, 0.05, 0.15))
            self.play(FadeIn(x, scale=1.5), FadeIn(note), run_time=T(tr, 0.2))
            self.play(charger.animate.shift(LEFT * 2.1), run_time=T(tr, 0.2))

        # ---- Scene B: introduce the adapter ----
        adapter = class_box("PlugAdapter", C_ORANGE, 2.9, 1.1, 22)
        adapter.move_to(UP * 0.3)
        a1 = arrow(charger[0], adapter, C_GREEN)
        a2 = arrow(adapter, socket[0], C_GREEN)
        ok = small_label("No need to rewrite either side!", C_GREEN, 30)
        ok.move_to(DOWN * 2.2)
        with self.say("ad_fix") as tr:
            self.play(FadeOut(x), FadeOut(note), FadeIn(adapter, shift=DOWN * 0.4),
                      run_time=T(tr, 0.3))
            self.play(Create(a1), Create(a2), run_time=T(tr, 0.25))
            self.play(FadeIn(ok), Indicate(adapter, color=C_ORANGE),
                      run_time=T(tr, 0.2))
        idea = Text("Translate one interface into another", font_size=28,
                    color=C_WHITE).move_to(DOWN * 3.0)
        with self.say("ad_idea") as tr:
            self.play(FadeIn(idea), run_time=T(tr, 0.3))
        self.play(*[FadeOut(m) for m in (charger, socket, adapter, a1, a2, ok, idea)],
                  run_time=0.5)

        # ---- Scene C: translate to software ----
        client = class_box("Checkout", C_BLUE, 3.4, 1.0, 24).move_to(LEFT * 4.2 + UP * 1.0)
        gw = class_box("OldPaymentGateway", C_BLUE, 3.8, 1.0, 22).move_to(RIGHT * 4.2 + UP * 1.0)
        expects = small_label("expects: pay(amount)", C_ORANGE, 24, MONO).next_to(client, DOWN, buff=0.4)
        offers = small_label("offers: make_payment(value)", C_ORANGE, 22, MONO).next_to(gw, DOWN, buff=0.4)
        offers.set_x(RIGHT[0] * 4.2 - 0.0)
        if offers.get_right()[0] > 6.9:
            offers.shift(LEFT * (offers.get_right()[0] - 6.9))
        gap_x = red_x(0.4).move_to(UP * 1.0)
        with self.say("ad_software") as tr:
            self.play(FadeIn(client), FadeIn(gw), run_time=T(tr, 0.15))
            self.play(FadeIn(expects), run_time=T(tr, 0.2))
            self.play(FadeIn(offers), run_time=T(tr, 0.2))
            self.play(FadeIn(gap_x, scale=1.5), run_time=T(tr, 0.1))
        self.play(*[FadeOut(m) for m in (client, gw, expects, offers, gap_x)], run_time=0.4)

        # ---- Python code ----
        self.code_walk(PY_ADAPTER_1, [
            (0, 2, "ad_py_1a"), (4, 9, "ad_py_1b"), (9, 9, "ad_py_1c"),
        ], "python", 22, "Python", C_BLUE)
        self.code_walk(PY_ADAPTER_2, [
            (0, 2, "ad_py_2a"), (4, 5, "ad_py_2b"), (7, 11, "ad_py_2c"),
        ], "python", 22, "Python", C_BLUE)
        self.adapter_flow(
            "Python", "Checkout", "PaymentAdapter", "OldPaymentGateway",
            "pay(50)", "make_payment(50)",
            "Paid $50 using the old gateway", ("ad_py_flow1", "ad_py_flow2"),
        )

        # ---- Java code ----
        self.code_walk(JAVA_ADAPTER_1, [
            (0, 2, "ad_java_1a"), (4, 10, "ad_java_1b"),
        ], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_ADAPTER_2, [
            (0, 4, "ad_java_2a"), (7, 11, "ad_java_2b"),
        ], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_ADAPTER_3, [(0, 10, "ad_java_3a")],
                       "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_ADAPTER_USE, [(0, 4, "ad_java_3b")],
                       "java", 26, "Java usage", C_ORANGE)
        self.adapter_flow(
            "Java", "Checkout", "PaymentAdapter", "OldPaymentGateway",
            "pay(50)", "makePayment(50)",
            "Paid $50.0 using the old gateway", ("ad_java_flow", None),
        )

        # ---- When to use ----
        items = VGroup(
            class_box("Legacy system + new app", C_ORANGE, 8.0, 0.9, 26, font=None),
            class_box("Third-party library, different interface", C_ORANGE, 8.0, 0.9, 26, font=None),
            class_box("Convert data to the expected format", C_ORANGE, 8.0, 0.9, 26, font=None),
        ).arrange(DOWN, buff=0.35).move_to(DOWN * 0.2)
        with self.say("ad_when") as tr:
            for it in items:
                self.play(FadeIn(it, shift=UP * 0.2), run_time=T(tr, 0.2))
        tip = small_label("Compatibility without changing existing classes", C_GREEN, 28)
        tip.next_to(items, DOWN, buff=0.4)
        with self.say("ad_when2") as tr:
            self.play(FadeIn(tip), run_time=T(tr, 0.3))
        self.play(FadeOut(items), FadeOut(tip), FadeOut(title), run_time=0.6)

    def adapter_flow(self, tag, client_n, adapter_n, gateway_n,
                     call1, call2, out_text, keys):
        badge = Text(tag, font_size=26, color=C_GREY, weight=BOLD).to_corner(UR, buff=0.4)
        a = class_box(client_n, C_BLUE, 3.6, 1.0, 22).move_to(LEFT * 4.7 + UP * 0.8)
        b = class_box(adapter_n, C_ORANGE, 3.6, 1.0, 22).move_to(UP * 0.8)
        c = class_box(gateway_n, C_BLUE, 3.6, 1.0, 20).move_to(RIGHT * 4.7 + UP * 0.8)
        ar1 = arrow(a, b, C_GREEN)
        ar2 = arrow(b, c, C_GREEN)
        l1 = small_label(call1, C_GREEN, 20, MONO).move_to(LEFT * 2.35 + DOWN * 0.1)
        l2 = small_label(call2, C_GREEN, 20, MONO).move_to(RIGHT * 2.35 + DOWN * 0.1)
        dot = Dot(a.get_center(), color=C_GREEN, radius=0.16)
        out = VGroup(
            small_label(out_text, C_GREEN, 28, MONO),
        )
        out_box = SurroundingRectangle(out, color=C_GREEN, buff=0.25, corner_radius=0.12)
        out_all = VGroup(out_box, out).move_to(DOWN * 2.2)

        with self.say(keys[0]) as tr:
            self.play(FadeIn(a), FadeIn(b), FadeIn(c), FadeIn(badge),
                      run_time=T(tr, 0.15))
            self.play(Create(ar1), Create(ar2), run_time=T(tr, 0.1))
            self.play(FadeIn(dot), run_time=T(tr, 0.05, 0.2))
            self.play(dot.animate.move_to(b.get_center()), FadeIn(l1),
                      run_time=T(tr, 0.2))
            self.play(Indicate(b, color=C_ORANGE), run_time=T(tr, 0.1))
            self.play(dot.animate.move_to(c.get_center()), FadeIn(l2),
                      run_time=T(tr, 0.2))
            if keys[1] is None:
                self.play(FadeIn(out_all, shift=UP * 0.2), run_time=T(tr, 0.15))
        if keys[1]:
            with self.say(keys[1]) as tr:
                self.play(FadeIn(out_all, shift=UP * 0.2), run_time=T(tr, 0.2))
        self.wait(1.0)
        self.play(*[FadeOut(m) for m in (a, b, c, ar1, ar2, l1, l2, dot,
                                         out_all, badge)], run_time=0.5)


# ======================================================================
# Scene 3 - Decorator
# ======================================================================
PY_DECO_1 = [
    "class Coffee:",
    "    def cost(self):",
    "        return 3.00",
    "",
    "class CoffeeDecorator:",
    "    def __init__(self, coffee):",
    "        self.coffee = coffee",
    "",
    "    def cost(self):",
    "        return self.coffee.cost()",
]
PY_DECO_2 = [
    "class MilkDecorator(CoffeeDecorator):",
    "    def cost(self):",
    "        return self.coffee.cost() + 0.50",
    "",
    "class CaramelDecorator(CoffeeDecorator):",
    "    def cost(self):",
    "        return self.coffee.cost() + 0.75",
    "",
    "coffee = Coffee()",
    "coffee = MilkDecorator(coffee)",
    "coffee = CaramelDecorator(coffee)",
    "",
    "print(coffee.cost())",
]
JAVA_DECO_1 = [
    "interface Coffee {",
    "    double cost();",
    "}",
    "",
    "class SimpleCoffee implements Coffee {",
    "    public double cost() {",
    "        return 3.00;",
    "    }",
    "}",
]
JAVA_DECO_2 = [
    "abstract class CoffeeDecorator implements Coffee {",
    "    protected final Coffee coffee;",
    "",
    "    CoffeeDecorator(Coffee coffee) {",
    "        this.coffee = coffee;",
    "    }",
    "}",
]
JAVA_DECO_3 = [
    "class MilkDecorator extends CoffeeDecorator {",
    "    MilkDecorator(Coffee coffee) {",
    "        super(coffee);",
    "    }",
    "",
    "    public double cost() {",
    "        return coffee.cost() + 0.50;",
    "    }",
    "}",
]
JAVA_DECO_4 = [
    "class CaramelDecorator extends CoffeeDecorator {",
    "    CaramelDecorator(Coffee coffee) {",
    "        super(coffee);",
    "    }",
    "",
    "    public double cost() {",
    "        return coffee.cost() + 0.75;",
    "    }",
    "}",
]
JAVA_DECO_USE = [
    "Coffee coffee = new SimpleCoffee();",
    "coffee = new MilkDecorator(coffee);",
    "coffee = new CaramelDecorator(coffee);",
    "",
    "System.out.println(coffee.cost());",
]


class Ep3_Decorator(EpisodeScene):
    def construct(self):
        title = self.title_in("Decorator", C_ORANGE, "de_title")

        # ---- Burger analogy ----
        with self.say("de_analogy") as tr:
            icons = VGroup(*[
                class_box(n, C_ORANGE, 2.2, 0.8, 22, font=None)
                for n in ("Cheese", "Lettuce", "Tomato", "Sauce")
            ]).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.2)
            burger0 = class_box("Plain burger", C_BLUE, 3.0, 0.9, 24, font=None)
            burger0.next_to(icons, UP, buff=0.7)
            self.play(FadeIn(burger0), run_time=T(tr, 0.2))
            for ic in icons:
                self.play(FadeIn(ic, shift=UP * 0.2), run_time=T(tr, 0.12))
        idea = Text("Wrap it. Do not rewrite it.", font_size=32,
                    color=C_GREEN).move_to(DOWN * 2.6)
        with self.say("de_idea") as tr:
            self.play(FadeIn(idea), run_time=T(tr, 0.2))
        self.play(FadeOut(icons), FadeOut(burger0), FadeOut(idea), run_time=0.5)

        # ---- Nested burger wrappers ----
        cx = -2.2
        basic = class_box("BasicBurger", C_BLUE, 2.8, 0.9, 22).move_to([cx, -0.2, 0])
        cheese = RoundedRectangle(corner_radius=0.2, width=4.0, height=1.7,
                                  color=C_ORANGE, fill_opacity=0.08).move_to(basic)
        sauce = RoundedRectangle(corner_radius=0.2, width=5.2, height=2.5,
                                 color=C_ORANGE, fill_opacity=0.08).move_to(basic)
        bacon = RoundedRectangle(corner_radius=0.2, width=6.4, height=3.3,
                                 color=C_ORANGE, fill_opacity=0.08).move_to(basic)
        lab_c = small_label("CheeseDecorator", C_ORANGE, 17, MONO)
        lab_s = small_label("SauceDecorator", C_ORANGE, 17, MONO)
        lab_b = small_label("BaconDecorator", C_ORANGE, 17, MONO)
        for ring, lab in ((cheese, lab_c), (sauce, lab_s), (bacon, lab_b)):
            lab.move_to(ring.get_top() + DOWN * 0.2)
        price = Text("$5", font_size=64, color=C_GREEN, weight=BOLD).move_to(RIGHT * 4.6 + UP * 0.6)
        price_tag = small_label("price", C_GREY, 24).next_to(price, UP, buff=0.2)

        with self.say("de_burger1") as tr:
            self.play(FadeIn(basic), FadeIn(price), FadeIn(price_tag),
                      run_time=T(tr, 0.4))

        def new_price(txt):
            return Text(txt, font_size=64, color=C_GREEN, weight=BOLD).move_to(price)

        with self.say("de_burger2") as tr:
            self.play(Create(cheese), FadeIn(lab_c),
                      Transform(price, new_price("$6")), run_time=T(tr, 0.5))
        with self.say("de_burger3") as tr:
            self.play(Create(sauce), FadeIn(lab_s),
                      Transform(price, new_price("$6.50")), run_time=T(tr, 0.5))
        with self.say("de_burger4") as tr:
            self.play(Create(bacon), FadeIn(lab_b),
                      Transform(price, new_price("$8.50")), run_time=T(tr, 0.3))
            self.play(Indicate(basic, color=C_BLUE, scale_factor=1.15),
                      run_time=T(tr, 0.3))
        self.play(*[FadeOut(m) for m in (basic, cheese, sauce, bacon, lab_c,
                                         lab_s, lab_b, price, price_tag)],
                  run_time=0.5)

        # ---- Python code ----
        self.code_walk(PY_DECO_1, [
            (0, 2, "de_py_1a"), (4, 9, "de_py_1b"),
        ], "python", 22, "Python", C_BLUE)
        self.code_walk(PY_DECO_2, [
            (0, 2, "de_py_2a"), (4, 6, "de_py_2b"), (8, 12, "de_py_2c"),
        ], "python", 22, "Python", C_BLUE)
        self.coffee_flow("Python", ("de_py_flow1", "de_py_flow2"))

        # ---- Java code ----
        self.code_walk(JAVA_DECO_1, [(0, 8, "de_java_1a")], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_DECO_2, [(0, 6, "de_java_1b")], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_DECO_3, [(0, 8, "de_java_2a")], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_DECO_4, [(0, 8, "de_java_2b")], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_DECO_USE, [(0, 4, "de_java_3")], "java", 26, "Java usage", C_ORANGE)
        self.coffee_flow("Java", None)

        # ---- Decorator versus inheritance ----
        left_t = small_label("Inheritance", C_RED, 30).move_to(LEFT * 3.6 + UP * 2.4)
        right_t = small_label("Decorator", C_GREEN, 30).move_to(RIGHT * 3.6 + UP * 2.4)
        divider = Line(UP * 2.8, DOWN * 3.0, color=C_GREY, stroke_width=2)
        subs = VGroup(*[
            class_box(n, C_RED, 3.4, 0.55, 17, font=None)
            for n in ("MilkCoffee", "CaramelCoffee", "MilkCaramelCoffee",
                      "MilkVanillaCoffee", "MilkCaramelVanillaCoffee")
        ]).arrange(DOWN, buff=0.15).move_to(LEFT * 3.6 + DOWN * 0.2)
        more = small_label("...and 11 more combinations", C_RED, 20).next_to(subs, DOWN, buff=0.25)
        with self.say("de_inherit1") as tr:
            self.play(FadeIn(left_t), FadeIn(divider), FadeIn(right_t),
                      run_time=T(tr, 0.1))
            for s in subs:
                self.play(FadeIn(s, shift=RIGHT * 0.2), run_time=T(tr, 0.14))
        count = Text("4 extras = 16 combinations", font_size=26, color=C_RED).move_to(LEFT * 3.6 + DOWN * 3.3)
        with self.say("de_inherit2") as tr:
            self.play(FadeIn(more), FadeIn(count), run_time=T(tr, 0.3))
        wraps = VGroup(*[
            class_box(n, C_ORANGE, 3.2, 0.6, 18, font=None)
            for n in ("MilkDecorator", "CaramelDecorator",
                      "VanillaDecorator", "WhippedCreamDecorator")
        ]).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.6 + UP * 0.9)
        order = small_label("Stack in any order at runtime", C_GREEN, 22).move_to(RIGHT * 3.6 + DOWN * 1.7)
        order2 = small_label("4 small classes, not 16", C_GREEN, 26).move_to(RIGHT * 3.6 + DOWN * 3.3)
        with self.say("de_inherit3") as tr:
            for w in wraps:
                self.play(FadeIn(w, shift=LEFT * 0.2), run_time=T(tr, 0.12))
            self.play(FadeIn(order), FadeIn(order2), run_time=T(tr, 0.2))
        self.play(*[FadeOut(m) for m in (left_t, right_t, divider, subs, more,
                                         count, wraps, order, order2)],
                  run_time=0.5)

        # ---- Caution + real world ----
        warn = class_box("Too many wrappers = harder debugging", C_RED, 9.0, 1.0, 28, font=None)
        warn.move_to(UP * 0.5)
        with self.say("de_caution") as tr:
            self.play(FadeIn(warn, scale=0.9), run_time=T(tr, 0.3))
        self.play(FadeOut(warn), run_time=0.4)

        real = VGroup(*[
            class_box(n, C_ORANGE, 7.6, 0.8, 26, font=None)
            for n in ("Logging or timing around a function",
                      "Features added to a stream",
                      "Middleware layers for requests",
                      "Optional behavior on an object")
        ]).arrange(DOWN, buff=0.25).move_to(DOWN * 0.2)
        with self.say("de_real") as tr:
            for r in real:
                self.play(FadeIn(r, shift=UP * 0.2), run_time=T(tr, 0.15))
        self.play(FadeOut(real), run_time=0.4)
        note_a = small_label("@decorator syntax", C_ORANGE, 34, MONO).move_to(LEFT * 3.2 + UP * 0.4)
        note_b = small_label("Decorator pattern", C_ORANGE, 34).move_to(RIGHT * 3.2 + UP * 0.4)
        rel = Text("related idea", font_size=26, color=C_GREY).move_to(UP * 0.4)
        not_same = Text("not automatically the same implementation",
                        font_size=28, color=C_WHITE).move_to(DOWN * 1.0)
        with self.say("de_python_syntax") as tr:
            self.play(FadeIn(note_a), FadeIn(note_b), FadeIn(rel),
                      run_time=T(tr, 0.3))
            self.play(FadeIn(not_same), run_time=T(tr, 0.3))
        self.play(*[FadeOut(m) for m in (note_a, note_b, rel, not_same, title)],
                  run_time=0.6)

    def coffee_flow(self, tag, keys):
        badge = Text(tag, font_size=26, color=C_GREY, weight=BOLD).to_corner(UR, buff=0.4)
        coffee = class_box("Coffee", C_BLUE, 2.2, 0.8, 22).move_to(LEFT * 3.4 + DOWN * 0.2)
        milk = RoundedRectangle(corner_radius=0.2, width=3.6, height=1.7,
                                color=C_ORANGE, fill_opacity=0.08).move_to(coffee)
        caramel = RoundedRectangle(corner_radius=0.2, width=5.0, height=2.6,
                                   color=C_ORANGE, fill_opacity=0.08).move_to(coffee)
        lab_m = small_label("MilkDecorator", C_ORANGE, 17, MONO).move_to(milk.get_top() + DOWN * 0.2)
        lab_c = small_label("CaramelDecorator", C_ORANGE, 17, MONO).move_to(caramel.get_top() + DOWN * 0.22)
        results = VGroup(
            small_label("Coffee:   3.00", C_BLUE, 26, MONO),
            small_label("+ Milk:   3.50", C_ORANGE, 26, MONO),
            small_label("+ Caramel 4.25", C_GREEN, 26, MONO),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 0.2)
        call = small_label("cost()", C_GREEN, 26, MONO).move_to(RIGHT * 3.6 + UP * 1.8)

        key1 = keys[0] if keys else None
        if key1:
            with self.say(key1) as tr:
                self.play(FadeIn(badge), FadeIn(coffee), Create(milk), Create(caramel),
                          FadeIn(lab_m), FadeIn(lab_c), run_time=T(tr, 0.3))
                self.play(FadeIn(call), Indicate(caramel, color=C_ORANGE),
                          run_time=T(tr, 0.2))
                self.play(Indicate(milk, color=C_ORANGE), run_time=T(tr, 0.15))
                self.play(Indicate(coffee, color=C_BLUE), FadeIn(results[0]),
                          run_time=T(tr, 0.15))
            with self.say(keys[1]) as tr:
                self.play(Indicate(milk, color=C_ORANGE), FadeIn(results[1]),
                          run_time=T(tr, 0.3))
                self.play(Indicate(caramel, color=C_ORANGE), FadeIn(results[2]),
                          run_time=T(tr, 0.3))
        else:
            self.play(FadeIn(badge), FadeIn(coffee), Create(milk), Create(caramel),
                      FadeIn(lab_m), FadeIn(lab_c), FadeIn(call), run_time=1.0)
            self.play(Indicate(caramel, color=C_ORANGE), Indicate(milk, color=C_ORANGE),
                      Indicate(coffee, color=C_BLUE), run_time=1.0)
            self.play(FadeIn(results, lag_ratio=0.4), run_time=1.2)
        self.wait(1.2)
        self.play(*[FadeOut(m) for m in (badge, coffee, milk, caramel, lab_m,
                                         lab_c, results, call)], run_time=0.5)


# ======================================================================
# Scene 4 - Facade
# ======================================================================
PY_FACADE_1 = [
    "class BookingSystem:",
    "    def reserve_room(self):",
    '        print("Room reserved")',
    "",
    "class PaymentSystem:",
    "    def process_payment(self):",
    '        print("Payment processed")',
    "",
    "class KeyCardSystem:",
    "    def activate_key(self):",
    '        print("Key card activated")',
]
PY_FACADE_2 = [
    "class HotelFacade:",
    "    def __init__(self):",
    "        self.booking = BookingSystem()",
    "        self.payment = PaymentSystem()",
    "        self.key_card = KeyCardSystem()",
    "",
    "    def check_in(self):",
    "        self.booking.reserve_room()",
    "        self.payment.process_payment()",
    "        self.key_card.activate_key()",
    "",
    "hotel = HotelFacade()",
    "hotel.check_in()",
]
JAVA_FACADE_1 = [
    "class BookingSystem {",
    "    void reserveRoom() {",
    '        System.out.println("Room reserved");',
    "    }",
    "}",
    "",
    "class PaymentSystem {",
    "    void processPayment() {",
    '        System.out.println("Payment processed");',
    "    }",
    "}",
    "",
    "class KeyCardSystem {",
    "    void activateKey() {",
    '        System.out.println("Key card activated");',
    "    }",
    "}",
]
JAVA_FACADE_2 = [
    "class HotelFacade {",
    "    private final BookingSystem booking =",
    "        new BookingSystem();",
    "",
    "    private final PaymentSystem payment =",
    "        new PaymentSystem();",
    "",
    "    private final KeyCardSystem keyCard =",
    "        new KeyCardSystem();",
    "",
    "    void checkIn() {",
    "        booking.reserveRoom();",
    "        payment.processPayment();",
    "        keyCard.activateKey();",
    "    }",
    "}",
]
JAVA_FACADE_USE = [
    "HotelFacade hotel = new HotelFacade();",
    "hotel.checkIn();",
]


class Ep3_Facade(EpisodeScene):
    def construct(self):
        title = self.title_in("Facade", C_PURPLE, "fa_title")

        # ---- Analogy ----
        guest = VGroup(
            Circle(radius=0.4, color=C_BLUE, fill_color=C_BLUE, fill_opacity=0.3),
            small_label("Guest", C_WHITE, 22),
        )
        guest[1].next_to(guest[0], DOWN, buff=0.15)
        guest.move_to(LEFT * 5.3 + DOWN * 0.2)
        reception = class_box("Receptionist", C_PURPLE, 3.4, 1.2, 26, font=None).move_to(DOWN * 0.2)
        depts = VGroup(*[
            class_box(n, C_BLUE, 2.4, 0.7, 20, font=None)
            for n in ("Rooms", "Payment", "Housekeeping", "Key cards")
        ]).arrange(DOWN, buff=0.25).move_to(RIGHT * 5.0 + DOWN * 0.2)
        g_r = Arrow(guest[0].get_right(), reception.get_left(), buff=0.1,
                    color=C_GREEN, stroke_width=5)
        r_d = VGroup(*[Arrow(reception.get_right(), d.get_left(), buff=0.1,
                             color=C_PURPLE, stroke_width=3) for d in depts])
        with self.say("fa_analogy") as tr:
            self.play(FadeIn(guest), FadeIn(depts), run_time=T(tr, 0.2))
            self.play(FadeIn(reception), Create(g_r), run_time=T(tr, 0.2))
            self.play(Create(r_d), run_time=T(tr, 0.2))
        idea = Text("A simple interface to a complicated subsystem",
                    font_size=30, color=C_WHITE).move_to(DOWN * 3.0)
        with self.say("fa_idea") as tr:
            self.play(FadeIn(idea), run_time=T(tr, 0.3))
        self.play(*[FadeOut(m) for m in (guest, reception, depts, g_r, r_d, idea)],
                  run_time=0.5)

        # ---- Scene A: the complexity ----
        guest = VGroup(
            Circle(radius=0.4, color=C_BLUE, fill_color=C_BLUE, fill_opacity=0.3),
            small_label("Guest", C_WHITE, 22),
        )
        guest[1].next_to(guest[0], DOWN, buff=0.15)
        guest.move_to(LEFT * 5.0 + DOWN * 0.2)
        names = ("BookingSystem", "PaymentSystem", "KeyCardSystem", "RoomService")
        subs = VGroup(*[
            class_box(n, C_BLUE, 3.4, 0.8, 20) for n in names
        ]).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.3 + DOWN * 0.2)
        tangles = VGroup(*[
            CurvedArrow(guest[0].get_right(), s.get_left() + LEFT * 0.05,
                        angle=ang, color=C_RED, stroke_width=4)
            for s, ang in zip(subs, (-0.9, -0.4, 0.4, 0.9))
        ])
        too_many = small_label("Too many steps!", C_RED, 32).move_to(LEFT * 3.0 + DOWN * 3.2)
        with self.say("fa_problem") as tr:
            self.play(FadeIn(guest), FadeIn(subs), run_time=T(tr, 0.25))
            self.play(Create(tangles, lag_ratio=0.3), run_time=T(tr, 0.35))
            self.play(FadeIn(too_many, scale=1.2), run_time=T(tr, 0.15))

        # ---- Scene B: the facade ----
        facade = class_box("HotelFacade", C_PURPLE, 3.2, 1.2, 24).move_to(LEFT * 0.4 + DOWN * 0.2)
        g_f = Arrow(guest[0].get_right(), facade.get_left(), buff=0.1,
                    color=C_GREEN, stroke_width=6)
        f_s = VGroup(*[Arrow(facade.get_right(), s.get_left(), buff=0.1,
                             color=C_PURPLE, stroke_width=4) for s in subs])
        simple = small_label("One simple interface. Several operations behind the scenes.",
                             C_PURPLE, 26).move_to(DOWN * 3.3)
        with self.say("fa_fix") as tr:
            self.play(FadeOut(tangles), FadeOut(too_many), run_time=T(tr, 0.2))
            self.play(FadeIn(facade, shift=RIGHT * 0.3), run_time=T(tr, 0.2))
            self.play(Create(g_f), Create(f_s), run_time=T(tr, 0.3))
            self.play(FadeIn(simple), run_time=T(tr, 0.15))

        req = small_label("check_in()", C_GREEN, 26, MONO).next_to(g_f, UP, buff=0.15)
        msgs = VGroup(
            small_label("Room reserved", C_GREEN, 22, MONO),
            small_label("Payment processed", C_GREEN, 22, MONO),
            small_label("Key card activated", C_GREEN, 22, MONO),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(LEFT * 0.4 + UP * 2.0)
        dot = Dot(guest[0].get_center(), color=C_GREEN, radius=0.16)
        with self.say("fa_flow") as tr:
            self.play(FadeIn(req), FadeIn(dot), run_time=T(tr, 0.1))
            self.play(dot.animate.move_to(facade.get_center()), run_time=T(tr, 0.15))
            for i in range(3):
                self.play(Indicate(subs[i], color=C_GREEN),
                          FadeIn(msgs[i], shift=UP * 0.1), run_time=T(tr, 0.18))
        with self.say("fa_clarify") as tr:
            self.play(Indicate(subs[3], color=C_BLUE), run_time=T(tr, 0.4))
        self.play(*[FadeOut(m) for m in (guest, subs, facade, g_f, f_s, simple,
                                         req, msgs, dot)], run_time=0.5)

        # ---- Python code ----
        self.code_walk(PY_FACADE_1, [(0, 10, "fa_py_1")], "python", 22, "Python", C_BLUE)
        self.code_walk(PY_FACADE_2, [
            (0, 4, "fa_py_2a"), (6, 9, "fa_py_2b"), (11, 12, "fa_py_2c"),
        ], "python", 22, "Python", C_BLUE)
        self.output_lines("Python", "fa_py_out")

        # ---- Java code ----
        self.code_walk(JAVA_FACADE_1, [(0, 16, "fa_java_1")], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_FACADE_2, [
            (0, 8, "fa_java_2a"), (10, 14, "fa_java_2b"),
        ], "java", 22, "Java", C_ORANGE)
        self.code_walk(JAVA_FACADE_USE, [(0, 1, "fa_java_3")], "java", 28, "Java usage", C_ORANGE)

        # ---- When to use ----
        items = VGroup(*[
            class_box(n, C_PURPLE, 8.0, 0.9, 26, font=None)
            for n in ("Simplify a complicated API",
                      "Entry point into a legacy subsystem",
                      "Coordinate several components for one task")
        ]).arrange(DOWN, buff=0.35).move_to(DOWN * 0.2)
        with self.say("fa_when") as tr:
            for it in items:
                self.play(FadeIn(it, shift=UP * 0.2), run_time=T(tr, 0.2))
        tip = small_label("Simple for common tasks. Subsystem still reachable.",
                          C_GREEN, 28).next_to(items, DOWN, buff=0.4)
        with self.say("fa_when2") as tr:
            self.play(FadeIn(tip), run_time=T(tr, 0.3))
        self.play(FadeOut(items), FadeOut(tip), FadeOut(title), run_time=0.6)

    def output_lines(self, tag, key):
        badge = Text(tag, font_size=26, color=C_GREY, weight=BOLD).to_corner(UR, buff=0.4)
        call = small_label("hotel.check_in()", C_PURPLE, 32, MONO).move_to(UP * 1.8)
        lines = VGroup(
            small_label("Room reserved", C_GREEN, 32, MONO),
            small_label("Payment processed", C_GREEN, 32, MONO),
            small_label("Key card activated", C_GREEN, 32, MONO),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(DOWN * 0.4)
        box = SurroundingRectangle(lines, color=C_GREEN, buff=0.4, corner_radius=0.15)
        with self.say(key) as tr:
            self.play(FadeIn(badge), FadeIn(call), Create(box), run_time=T(tr, 0.15))
            for ln in lines:
                self.play(FadeIn(ln, shift=RIGHT * 0.2), run_time=T(tr, 0.2))
        self.wait(1.0)
        self.play(*[FadeOut(m) for m in (badge, call, lines, box)], run_time=0.5)


# ======================================================================
# Scene 5 - Comparison
# ======================================================================
class Ep3_Comparison(EpisodeScene):
    def construct(self):
        title = self.title_in("Side by Side", C_WHITE, "cmp_title")

        def card(name, color, problem, solution, x):
            head = class_box(name, color, 3.9, 0.9, 30, font=None)
            p_lab = small_label("Problem", C_RED, 20)
            p_txt = small_label(problem, C_WHITE, 20)
            s_lab = small_label("Solution", C_GREEN, 20)
            s_txt = small_label(solution, C_WHITE, 20)
            for t in (p_txt, s_txt):
                if t.width > 3.8:
                    t.scale_to_fit_width(3.8)
            body = VGroup(p_lab, p_txt, s_lab, s_txt).arrange(DOWN, buff=0.15)
            diagram = VGroup()
            g = VGroup(head, body).arrange(DOWN, buff=0.3)
            g.move_to([x, 0.6, 0])
            return g

        ad = card("Adapter", C_ORANGE, "Interfaces do not match",
                  "Translates one into another", -4.6)
        de = card("Decorator", C_ORANGE, "Need extra behavior",
                  "Wraps an object to add it", 0.0)
        fa = card("Facade", C_PURPLE, "Subsystem is complicated",
                  "Provides a simpler entry point", 4.6)

        # mini diagrams
        def mini_adapter():
            a = Square(0.5, color=C_BLUE, fill_opacity=0.3)
            b = Circle(0.3, color=C_ORANGE, fill_opacity=0.4)
            c = Square(0.5, color=C_BLUE, fill_opacity=0.3)
            return VGroup(a, b, c).arrange(RIGHT, buff=0.35)

        def mini_decorator():
            return VGroup(
                RoundedRectangle(corner_radius=0.1, width=1.8, height=1.1, color=C_ORANGE),
                RoundedRectangle(corner_radius=0.1, width=1.2, height=0.7, color=C_ORANGE),
                Square(0.3, color=C_BLUE, fill_opacity=0.4),
            )

        def mini_facade():
            f = Square(0.5, color=C_PURPLE, fill_opacity=0.4)
            subs = VGroup(*[Square(0.25, color=C_BLUE, fill_opacity=0.4) for _ in range(3)]).arrange(DOWN, buff=0.12)
            subs.next_to(f, RIGHT, buff=0.7)
            lines = VGroup(*[Line(f.get_right(), s.get_left(), color=C_PURPLE) for s in subs])
            return VGroup(f, subs, lines)

        minis = [mini_adapter(), mini_decorator(), mini_facade()]
        for m, g in zip(minis, (ad, de, fa)):
            m.next_to(g, DOWN, buff=0.4)

        with self.say("cmp_adapter") as tr:
            self.play(FadeIn(ad), FadeIn(minis[0]), run_time=T(tr, 0.4))
        with self.say("cmp_decorator") as tr:
            self.play(FadeIn(de), FadeIn(minis[1]), run_time=T(tr, 0.4))
        with self.say("cmp_facade") as tr:
            self.play(FadeIn(fa), FadeIn(minis[2]), run_time=T(tr, 0.4))

        aids = VGroup(
            small_label("Adapter: make incompatible things work together", C_ORANGE, 24),
            small_label("Decorator: add features by wrapping", C_ORANGE, 24),
            small_label("Facade: make complicated things easier to use", C_PURPLE, 24),
        ).arrange(DOWN, buff=0.25).move_to(DOWN * 0.2)
        with self.say("cmp_memory") as tr:
            self.play(FadeOut(VGroup(ad, de, fa, *minis)), run_time=T(tr, 0.1))
            for a in aids:
                self.play(FadeIn(a, shift=UP * 0.2), run_time=T(tr, 0.2))
        self.play(FadeOut(aids), run_time=0.4)

        series = VGroup(
            small_label("Factory Method: create without tight coupling", C_BLUE, 22),
            small_label("Singleton: one shared instance", C_BLUE, 22),
            small_label("Builder: complex objects, step by step", C_BLUE, 22),
            small_label("Adapter: connect incompatible interfaces", C_ORANGE, 22),
            small_label("Decorator: extend behavior by composition", C_ORANGE, 22),
            small_label("Facade: simplify a subsystem", C_PURPLE, 22),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(DOWN * 0.2)
        with self.say("cmp_series") as tr:
            for s in series:
                self.play(FadeIn(s, shift=RIGHT * 0.2), run_time=T(tr, 0.1))
        self.play(FadeOut(series), run_time=0.4)

        tools = Text("Patterns are tools, not rules.", font_size=42, color=C_GREEN)
        sub = Text("Use them for specific problems.", font_size=30, color=C_WHITE)
        VGroup(tools, sub).arrange(DOWN, buff=0.4).move_to(DOWN * 0.2)
        with self.say("cmp_tools") as tr:
            self.play(FadeIn(tools), run_time=T(tr, 0.3))
            self.play(FadeIn(sub), run_time=T(tr, 0.3))
        self.play(FadeOut(tools), FadeOut(sub), FadeOut(title), run_time=0.5)


# ======================================================================
# Scene 6 - Challenge
# ======================================================================
class Ep3_Challenge(EpisodeScene):
    def construct(self):
        head = section_title("Quick Challenge", C_GREEN)
        with self.say("ch_intro") as tr:
            self.play(Write(head[0]), Create(head[1]), run_time=T(tr, 0.6))

        rounds = [
            ("ch_1", "ch_1a", "Third-party library,\ndifferent method names", "Adapter", C_ORANGE),
            ("ch_2", "ch_2a", "Add logging without\nmodifying the class", "Decorator", C_ORANGE),
            ("ch_3", "ch_3a", "Five complicated services,\none simple operation", "Facade", C_PURPLE),
        ]
        for n, (qk, ak, scenario, answer, color) in enumerate(rounds, start=1):
            num = Text("Scenario %d" % n, font_size=32, color=C_GREY).move_to(UP * 1.8)
            body = Text(scenario, font_size=40, color=C_WHITE, line_spacing=0.9).move_to(UP * 0.2)
            q = Text("Which pattern?", font_size=36, color=C_GREEN).move_to(DOWN * 1.4)
            with self.say(qk) as tr:
                self.play(FadeIn(num), FadeIn(body), run_time=T(tr, 0.3))
                self.play(FadeIn(q), run_time=T(tr, 0.15))
            # thinking time for the viewer (intentional fixed pause)
            for sec in ("3", "2", "1"):
                t = Text(sec, font_size=60, color=C_ORANGE).move_to(DOWN * 2.7)
                self.play(FadeIn(t, scale=1.4), run_time=0.4)
                self.wait(0.5)
                self.play(FadeOut(t), run_time=0.1)
            ans = class_box(answer, color, 4.2, 1.1, 36, font=None).move_to(DOWN * 2.7)
            with self.say(ak) as tr:
                self.play(FadeIn(ans, scale=0.8), run_time=T(tr, 0.3))
            self.wait(0.8)
            self.play(FadeOut(num), FadeOut(body), FadeOut(q), FadeOut(ans), run_time=0.4)
        self.play(FadeOut(head), run_time=0.4)


# ======================================================================
# Scene 7 - Closing
# ======================================================================
class Ep3_Closing(EpisodeScene):
    def construct(self):
        r1 = class_box("Adapter: incompatible interfaces work together", C_ORANGE, 11.0, 0.9, 26, font=None)
        r2 = class_box("Decorator: add behavior without changing the original", C_ORANGE, 11.0, 0.9, 26, font=None)
        r3 = class_box("Facade: a simpler way to use complicated systems", C_PURPLE, 11.0, 0.9, 26, font=None)
        recap = VGroup(r1, r2, r3).arrange(DOWN, buff=0.35).move_to(UP * 0.2)
        with self.say("cl_recap") as tr:
            self.play(FadeIn(r1, shift=UP * 0.2), run_time=T(tr, 0.2))
            self.play(FadeIn(r2, shift=UP * 0.2), run_time=T(tr, 0.2))
            self.play(FadeIn(r3, shift=UP * 0.2), run_time=T(tr, 0.2))
        self.play(FadeOut(recap), run_time=0.4)

        ask = Text("Which pattern was easiest to understand?", font_size=38, color=C_WHITE)
        cm = Text("Tell me in the comments", font_size=30, color=C_GREEN)
        VGroup(ask, cm).arrange(DOWN, buff=0.4).move_to(UP * 0.2)
        with self.say("cl_comment") as tr:
            self.play(FadeIn(ask), run_time=T(tr, 0.3))
            self.play(FadeIn(cm), run_time=T(tr, 0.3))
        self.play(FadeOut(ask), FadeOut(cm), run_time=0.4)

        nxt = Text("NEXT: EPISODE 4", font_size=30, color=C_GREY).move_to(UP * 2.6)
        boxes = VGroup(
            class_box("Observer", C_BLUE, 3.4, 1.1, 30, font=None),
            class_box("Strategy", C_ORANGE, 3.4, 1.1, 30, font=None),
            class_box("Command", C_PURPLE, 3.4, 1.1, 30, font=None),
        ).arrange(RIGHT, buff=0.5).move_to(UP * 0.8)
        caps = VGroup(
            small_label("respond to changes", C_WHITE, 22),
            small_label("choose behavior", C_WHITE, 22),
            small_label("actions as objects", C_WHITE, 22),
        )
        for c, b in zip(caps, boxes):
            c.next_to(b, DOWN, buff=0.3)
        with self.say("cl_next") as tr:
            self.play(FadeIn(nxt), run_time=T(tr, 0.1))
            for b, c in zip(boxes, caps):
                self.play(FadeIn(b, scale=0.8), FadeIn(c), run_time=T(tr, 0.2))
        self.play(FadeOut(nxt), FadeOut(boxes), FadeOut(caps), run_time=0.4)

        pl = Text("The Art of Writing Better Code", font_size=44, color=C_WHITE, weight=BOLD)
        pl2 = Text("Design Patterns from Zero", font_size=32, color=C_ORANGE)
        VGroup(pl, pl2).arrange(DOWN, buff=0.3).move_to(UP * 1.2)
        btn = RoundedRectangle(corner_radius=0.2, width=4.2, height=1.0,
                               color=C_RED, fill_color=C_RED, fill_opacity=0.9)
        btn_t = Text("SUBSCRIBE", font_size=34, color=C_WHITE, weight=BOLD).move_to(btn)
        sub = VGroup(btn, btn_t).move_to(DOWN * 1.5)
        with self.say("cl_end") as tr:
            self.play(Write(pl), run_time=T(tr, 0.3))
            self.play(FadeIn(pl2), run_time=T(tr, 0.15))
            self.play(FadeIn(sub, scale=0.8), run_time=T(tr, 0.15))
            self.play(Indicate(sub, color=C_WHITE), run_time=T(tr, 0.15))
        self.wait(1.0)
        self.play(FadeOut(pl), FadeOut(pl2), FadeOut(sub), run_time=0.6)


if __name__ == "__main__" and "--narration" in sys.argv:
    for k, v in NARR.items():
        print("[%s]\n%s\n" % (k, v))