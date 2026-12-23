"""
Generate every image asset the video needs, fully offline.

Run once before rendering:
    python assets/generate_assets.py

What you get
  * Illustrated stand-ins for the five required photo types (person outdoors,
    dog on a chair, red shirt, empty hand, multi-object landscape) plus the
    kitchen, boy-with-ball, receipt and room scenes.
  * Before/after edit results drawn from the SAME character definition, so
    identity, pose and background stay consistent across every comparison.
  * Segmentation masks (person, clothing) and diffusion noise frames.
  * meta.json with normalized coordinates (0..1, origin top-left) for
    bounding boxes, hands and faces. Scenes read this to place overlays.

Swapping in real photographs
  Keep the same filenames and 4:3 framing, then update meta.json boxes
  (or run tools/make_masks.py to rebuild person masks with rembg).
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

OUT = Path(__file__).resolve().parent
W, H = 1200, 900
SS = 2  # supersampling for anti-aliased edges
random.seed(7)
np.random.seed(7)

SKIN = (198, 140, 104)
SKIN_SHADE = (170, 112, 80)
HAIR = (38, 28, 24)
DENIM = (44, 62, 96)
SHOE = (30, 30, 34)
BLUE_SHIRT = (52, 110, 200)
RED_SHIRT = (200, 42, 46)
SUIT = (24, 26, 32)


# ---------------------------------------------------------------------- #
# Low-level canvas helpers
# ---------------------------------------------------------------------- #
def S(v):
    return int(round(v * SS))


def canvas(color=(0, 0, 0)):
    img = Image.new("RGB", (W * SS, H * SS), color)
    return img, ImageDraw.Draw(img)


def finish(img):
    return img.resize((W, H), Image.LANCZOS)


def vgradient(top, bottom, y0=0, y1=H):
    img, d = canvas()
    for y in range(S(y0), S(y1)):
        t = (y - S(y0)) / max(1, S(y1) - S(y0))
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W * SS, y)], fill=c)
    return img, d


def draw_shape(d, kind, pts, fill, width=0):
    if kind == "ellipse":
        x0, y0, x1, y1 = pts
        d.ellipse([S(x0), S(y0), S(x1), S(y1)], fill=fill)
    elif kind == "rrect":
        x0, y0, x1, y1, r = pts
        d.rounded_rectangle([S(x0), S(y0), S(x1), S(y1)], radius=S(r), fill=fill)
    elif kind == "rect":
        x0, y0, x1, y1 = pts
        d.rectangle([S(x0), S(y0), S(x1), S(y1)], fill=fill)
    elif kind == "poly":
        d.polygon([(S(x), S(y)) for x, y in pts], fill=fill)
    elif kind == "line":
        d.line([(S(x), S(y)) for x, y in pts], fill=fill, width=S(width), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = width / 2
            d.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=fill)


def render_shapes(img, shapes, mask_cats=None):
    """Draw shapes onto img. If mask_cats is given, return an L mask too."""
    d = ImageDraw.Draw(img)
    for cat, kind, pts, color, width in shapes:
        draw_shape(d, kind, pts, color, width)
    if mask_cats is None:
        return None
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    for cat, kind, pts, color, width in shapes:
        if mask_cats == "all" or cat in mask_cats:
            draw_shape(md, kind, pts, 255, width)
        elif cat == "occlude":
            draw_shape(md, kind, pts, 0, width)
    return mask


# ---------------------------------------------------------------------- #
# The character. One definition drives every before/after image.
# ---------------------------------------------------------------------- #
def person(cx, feet_y, h=640, outfit="tshirt", shirt=BLUE_SHIRT, arm="down",
           holding=None, kid=False):
    """Return (shapes, anchors). anchors holds hand/face points in px."""
    u = h / 640.0
    sh = []

    def add(cat, kind, pts, color, width=0):
        sh.append((cat, kind, pts, color, width))

    head_r = 52 * u * (1.12 if kid else 1)
    hip_y = feet_y - 300 * u
    shoulder_y = feet_y - 520 * u
    torso_w = 150 * u
    neck_y = shoulder_y - 14 * u
    head_cy = neck_y - head_r * 0.95

    # legs + shoes
    for side in (-1, 1):
        lx = cx + side * 36 * u
        add("body", "line", [(lx, hip_y), (lx + side * 6 * u, feet_y - 22 * u)], DENIM, 58 * u)
        add("body", "ellipse", [lx + side * 6 * u - 38 * u, feet_y - 34 * u,
                                lx + side * 6 * u + 42 * u, feet_y + 2 * u], SHOE)

    # arms (drawn before torso so sleeves sit on top)
    sleeve = SUIT if outfit == "suit" else shirt
    hand_pt = None
    left_shoulder = (cx - torso_w / 2 + 8 * u, shoulder_y + 26 * u)
    right_shoulder = (cx + torso_w / 2 - 8 * u, shoulder_y + 26 * u)

    # left arm always down
    l_elbow = (left_shoulder[0] - 22 * u, shoulder_y + 150 * u)
    l_hand = (left_shoulder[0] - 18 * u, shoulder_y + 270 * u)
    if outfit == "suit":
        add("sleeve", "line", [left_shoulder, l_elbow, (l_hand[0], l_hand[1] - 24 * u)], sleeve, 46 * u)
    else:
        add("sleeve", "line", [left_shoulder, (left_shoulder[0] - 14 * u, shoulder_y + 92 * u)], sleeve, 52 * u)
        add("body", "line", [(left_shoulder[0] - 14 * u, shoulder_y + 92 * u), l_elbow, l_hand], SKIN, 34 * u)
    add("body", "ellipse", [l_hand[0] - 20 * u, l_hand[1] - 18 * u, l_hand[0] + 20 * u, l_hand[1] + 22 * u], SKIN)

    if arm == "down":
        r_elbow = (right_shoulder[0] + 22 * u, shoulder_y + 150 * u)
        r_hand = (right_shoulder[0] + 18 * u, shoulder_y + 270 * u)
        if outfit == "suit":
            add("sleeve", "line", [right_shoulder, r_elbow, (r_hand[0], r_hand[1] - 24 * u)], sleeve, 46 * u)
        else:
            add("sleeve", "line", [right_shoulder, (right_shoulder[0] + 14 * u, shoulder_y + 92 * u)], sleeve, 52 * u)
            add("body", "line", [(right_shoulder[0] + 14 * u, shoulder_y + 92 * u), r_elbow, r_hand], SKIN, 34 * u)
        add("body", "ellipse", [r_hand[0] - 20 * u, r_hand[1] - 18 * u, r_hand[0] + 20 * u, r_hand[1] + 22 * u], SKIN)
        hand_pt = r_hand
    else:  # forward: arm extends out to the right, palm up
        r_elbow = (right_shoulder[0] + 110 * u, shoulder_y + 70 * u)
        r_hand = (right_shoulder[0] + 225 * u, shoulder_y + 58 * u)
        if outfit == "suit":
            add("sleeve", "line", [right_shoulder, r_elbow, (r_hand[0] - 30 * u, r_hand[1] + 2 * u)], sleeve, 46 * u)
        else:
            add("sleeve", "line", [right_shoulder, (right_shoulder[0] + 62 * u, shoulder_y + 52 * u)], sleeve, 52 * u)
            add("body", "line", [(right_shoulder[0] + 62 * u, shoulder_y + 52 * u), r_elbow, r_hand], SKIN, 34 * u)
        # open palm + fingers
        add("body", "ellipse", [r_hand[0] - 26 * u, r_hand[1] - 16 * u, r_hand[0] + 26 * u, r_hand[1] + 18 * u], SKIN)
        for k in range(4):
            fx = r_hand[0] + (12 + k * 3) * u
            fy = r_hand[1] - (10 - k * 7) * u
            add("body", "line", [(fx, fy), (fx + 30 * u, fy - 6 * u)], SKIN, 10 * u)
        add("body", "line", [(r_hand[0] - 8 * u, r_hand[1] - 12 * u), (r_hand[0] + 4 * u, r_hand[1] - 36 * u)], SKIN, 11 * u)
        hand_pt = (r_hand[0] + 18 * u, r_hand[1] - 6 * u)

    # torso
    torso = [(cx - torso_w / 2, shoulder_y + 12 * u), (cx + torso_w / 2, shoulder_y + 12 * u),
             (cx + torso_w / 2 - 10 * u, hip_y + 18 * u), (cx - torso_w / 2 + 10 * u, hip_y + 18 * u)]
    if outfit == "suit":
        add("shirt", "poly", torso, SUIT)
        add("shirt", "poly", [(cx - 30 * u, shoulder_y + 10 * u), (cx + 30 * u, shoulder_y + 10 * u),
                              (cx, shoulder_y + 130 * u)], (236, 238, 242))
        add("shirt", "poly", [(cx - 8 * u, shoulder_y + 22 * u), (cx + 8 * u, shoulder_y + 22 * u),
                              (cx + 11 * u, shoulder_y + 120 * u), (cx, shoulder_y + 134 * u),
                              (cx - 11 * u, shoulder_y + 120 * u)], (120, 20, 30))
        for side in (-1, 1):  # lapels
            add("shirt", "poly", [(cx + side * 30 * u, shoulder_y + 10 * u),
                                  (cx + side * 52 * u, shoulder_y + 70 * u),
                                  (cx + side * 4 * u, shoulder_y + 150 * u)], (40, 43, 52))
        for k in range(2):
            add("shirt", "ellipse", [cx + 8 * u, shoulder_y + (165 + k * 40) * u,
                                     cx + 16 * u, shoulder_y + (173 + k * 40) * u], (90, 90, 100))
    else:
        add("shirt", "poly", torso, shirt)
        shade = tuple(max(0, c - 34) for c in shirt)
        add("shirt", "poly", [(cx - torso_w / 2 + 10 * u, hip_y - 10 * u), (cx + torso_w / 2 - 10 * u, hip_y - 10 * u),
                              (cx + torso_w / 2 - 10 * u, hip_y + 18 * u), (cx - torso_w / 2 + 10 * u, hip_y + 18 * u)], shade)
        add("body", "ellipse", [cx - 26 * u, shoulder_y + 2 * u, cx + 26 * u, shoulder_y + 34 * u], SKIN_SHADE)

    # neck + head + hair + face
    add("body", "rect", [cx - 18 * u, neck_y - 10 * u, cx + 18 * u, shoulder_y + 16 * u], SKIN_SHADE)
    add("body", "ellipse", [cx - head_r * 0.86, head_cy - head_r, cx + head_r * 0.86, head_cy + head_r], SKIN)
    add("body", "ellipse", [cx - head_r * 0.92, head_cy - head_r * 1.08, cx + head_r * 0.92, head_cy - head_r * 0.15], HAIR)
    for side in (-1, 1):
        add("body", "ellipse", [cx + side * 18 * u - 5 * u, head_cy + 2 * u, cx + side * 18 * u + 5 * u, head_cy + 12 * u], (35, 25, 22))
    add("body", "line", [(cx - 14 * u, head_cy + 34 * u), (cx, head_cy + 40 * u), (cx + 14 * u, head_cy + 34 * u)], (120, 60, 50), 5 * u)

    # held objects
    if holding == "phone":
        px, py = hand_pt
        add("held", "rrect", [px - 22 * u, py - 64 * u, px + 22 * u, py + 18 * u, 8 * u], (20, 22, 28))
        add("held", "rrect", [px - 18 * u, py - 58 * u, px + 18 * u, py + 12 * u, 5 * u], (90, 170, 255))
        add("body", "line", [(px - 34 * u, py - 2 * u), (px - 6 * u, py - 22 * u)], SKIN, 12 * u)  # thumb over phone
    elif holding == "flowers":
        px, py = hand_pt
        for k, ang in enumerate(range(-50, 60, 20)):
            a = math.radians(ang - 90)
            tip = (px + math.cos(a) * 120 * u, py + math.sin(a) * 120 * u)
            add("held", "line", [(px, py), tip], (46, 130, 60), 6 * u)
            col = [(236, 72, 153), (250, 204, 21), (244, 63, 94), (255, 255, 255), (168, 85, 247), (251, 146, 60)][k % 6]
            add("held", "ellipse", [tip[0] - 22 * u, tip[1] - 22 * u, tip[0] + 22 * u, tip[1] + 22 * u], col)
            add("held", "ellipse", [tip[0] - 7 * u, tip[1] - 7 * u, tip[0] + 7 * u, tip[1] + 7 * u], (250, 220, 90))
        add("body", "line", [(px - 34 * u, py + 6 * u), (px + 6 * u, py - 8 * u)], SKIN, 14 * u)
    elif holding == "cup":
        px, py = hand_pt
        add("held", "rrect", [px - 22 * u, py - 46 * u, px + 22 * u, py + 6 * u, 6 * u], (245, 245, 245))
        add("held", "rect", [px - 18 * u, py - 42 * u, px + 18 * u, py - 34 * u], (110, 70, 40))
        add("body", "line", [(px - 34 * u, py - 4 * u), (px - 2 * u, py - 18 * u)], SKIN, 12 * u)
    elif holding == "ball":
        px, py = hand_pt
        add("held", "ellipse", [px - 46 * u, py - 92 * u, px + 46 * u, py], (220, 38, 38))
        add("held", "ellipse", [px - 26 * u, py - 80 * u, px - 6 * u, py - 62 * u], (255, 140, 140))

    anchors = {
        "hand": hand_pt,
        "face": (cx - head_r, head_cy - head_r * 1.1, cx + head_r, head_cy + head_r),
        "torso": (cx - torso_w / 2 - 30 * u, shoulder_y, cx + torso_w / 2 + 30 * u, hip_y + 20 * u),
        "head_cy": head_cy,
    }
    return sh, anchors


# ---------------------------------------------------------------------- #
# Backgrounds
# ---------------------------------------------------------------------- #
def bg_park():
    img, d = vgradient((120, 180, 235), (205, 228, 245), 0, 560)
    rnd = random.Random(3)
    for i in range(14):  # distant buildings
        x = i * 95 - 20
        bh = rnd.randint(120, 260)
        c = (150 + rnd.randint(-15, 15), 165 + rnd.randint(-15, 15), 190)
        draw_shape(d, "rect", [x, 560 - bh, x + 80, 560], c)
        for wy in range(560 - bh + 15, 545, 28):
            for wx in range(x + 10, x + 70, 20):
                draw_shape(d, "rect", [wx, wy, wx + 9, wy + 14], (190, 205, 225))
    g, gd = vgradient((96, 160, 78), (62, 120, 52), 540, 900)
    img.paste(g.crop((0, S(540), W * SS, H * SS)), (0, S(540)))
    d = ImageDraw.Draw(img)
    draw_shape(d, "poly", [(470, 900), (730, 900), (640, 545), (560, 545)], (196, 182, 150))
    for tx, ts in [(90, 1.2), (250, 0.9), (960, 1.1), (1110, 0.8), (380, 0.7), (820, 0.75)]:
        base = 600 + ts * 40
        draw_shape(d, "rect", [tx - 12 * ts, base - 180 * ts, tx + 12 * ts, base], (94, 64, 40))
        for ox, oy, r in [(0, -230, 85), (-55, -190, 65), (55, -190, 65), (0, -170, 70)]:
            col = (46 + rnd.randint(0, 20), 110 + rnd.randint(0, 30), 50)
            draw_shape(d, "ellipse", [tx + (ox - r) * ts, base + (oy - r) * ts, tx + (ox + r) * ts, base + (oy + r) * ts], col)
    # bench
    draw_shape(d, "rect", [860, 700, 1080, 716], (120, 80, 50))
    draw_shape(d, "rect", [860, 660, 1080, 676], (120, 80, 50))
    for bx in (875, 1060):
        draw_shape(d, "rect", [bx, 700, bx + 10, 760], (60, 60, 60))
    # lamp post
    draw_shape(d, "rect", [168, 380, 178, 760], (50, 50, 55))
    draw_shape(d, "ellipse", [153, 360, 193, 395], (250, 240, 200))
    return img


def bg_plain(color):
    img, _ = canvas(color)
    return img


def bg_studio():
    img, d = canvas()
    cx, cy = W * SS / 2, H * SS * 0.42
    arr = np.zeros((H * SS, W * SS, 3), np.float32)
    yy, xx = np.mgrid[0:H * SS, 0:W * SS]
    r = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / (W * SS * 0.7)
    inner, outer = np.array([70, 130, 220]), np.array([12, 30, 80])
    t = np.clip(r, 0, 1)[..., None]
    arr = inner * (1 - t) + outer * t
    return Image.fromarray(arr.astype(np.uint8))


def bg_beach():
    img, d = vgradient((90, 170, 240), (200, 230, 250), 0, 470)
    draw_shape(d, "ellipse", [930, 70, 1050, 190], (255, 236, 160))
    sea, _ = vgradient((20, 120, 180), (60, 170, 200), 470, 640)
    img.paste(sea.crop((0, S(470), W * SS, S(640))), (0, S(470)))
    sand, _ = vgradient((236, 214, 168), (222, 192, 140), 620, 900)
    img.paste(sand.crop((0, S(620), W * SS, H * SS)), (0, S(620)))
    d = ImageDraw.Draw(img)
    for k in range(6):
        y = 500 + k * 22
        draw_shape(d, "line", [(40 + k * 70, y), (180 + k * 70, y)], (200, 235, 245), 3)
    # palm tree
    draw_shape(d, "line", [(150, 820), (175, 600), (215, 400)], (110, 78, 50), 26)
    for ang in range(0, 360, 50):
        a = math.radians(ang)
        draw_shape(d, "line", [(215, 400), (215 + math.cos(a) * 130, 400 + math.sin(a) * 60 + 30)], (40, 140, 70), 18)
    return img


def bg_night():
    img, d = vgradient((6, 10, 32), (30, 40, 80), 0, 560)
    rnd = random.Random(11)
    for _ in range(140):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, 520), rnd.uniform(0.8, 2.2)
        draw_shape(d, "ellipse", [x - r, y - r, x + r, y + r], (230, 235, 255))
    draw_shape(d, "ellipse", [930, 70, 1030, 170], (240, 240, 220))
    draw_shape(d, "ellipse", [955, 60, 1050, 155], (12, 18, 46))
    for i in range(14):
        x = i * 95 - 20
        bh = random.Random(i).randint(120, 260)
        draw_shape(d, "rect", [x, 560 - bh, x + 80, 560], (20, 26, 50))
        for wy in range(560 - bh + 15, 545, 28):
            for wx in range(x + 10, x + 70, 20):
                if random.Random(wx * wy).random() < 0.45:
                    draw_shape(d, "rect", [wx, wy, wx + 9, wy + 14], (250, 210, 120))
    g, _ = vgradient((22, 46, 30), (10, 26, 18), 540, 900)
    img.paste(g.crop((0, S(540), W * SS, H * SS)), (0, S(540)))
    d = ImageDraw.Draw(img)
    draw_shape(d, "rect", [168, 380, 178, 760], (30, 30, 35))
    draw_shape(d, "ellipse", [140, 350, 206, 405], (255, 230, 150))
    return img


def checkerboard(sq=24):
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    for y in range(0, H, sq):
        for x in range(0, W, sq):
            if (x // sq + y // sq) % 2:
                d.rectangle([x, y, x + sq - 1, y + sq - 1], fill=(205, 205, 210))
    return img


# ---------------------------------------------------------------------- #
# Composition helpers
# ---------------------------------------------------------------------- #
def compose(bg, shapes, mask_cats=None):
    img = bg.copy()
    mask = render_shapes(img, shapes, mask_cats)
    img = finish(img)
    if mask is not None:
        mask = mask.resize((W, H), Image.LANCZOS)
    return img, mask


def norm_box(box):
    x0, y0, x1, y1 = box
    return [round(x0 / W, 4), round(y0 / H, 4), round(x1 / W, 4), round(y1 / H, 4)]


def norm_pt(p):
    return [round(p[0] / W, 4), round(p[1] / H, 4)]


def bbox_of(mask):
    b = mask.point(lambda v: 255 if v > 40 else 0).getbbox()
    return norm_box(b)


def save(img, name, quality=92):
    path = OUT / name
    if name.endswith(".jpg"):
        img.convert("RGB").save(path, quality=quality)
    else:
        img.save(path)
    print("  wrote", name)


def font(size):
    for f in ["DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "Arial.ttf", "arial.ttf"]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


# ---------------------------------------------------------------------- #
# Scenes
# ---------------------------------------------------------------------- #
def main():
    meta = {}
    park = bg_park()

    # 1. person.jpg: outdoors, blue shirt, holding a smartphone
    sh, an = person(600, 840, outfit="tshirt", shirt=BLUE_SHIRT, arm="forward", holding="phone")
    img, m = compose(park, sh, "all")
    save(img, "person.jpg")
    meta["person"] = {"person": bbox_of(m), "face": norm_box(an["face"]),
                      "hand": norm_pt(an["hand"]), "torso": norm_box(an["torso"])}

    # 2. person_background.jpg + mask + background swaps
    sh, an = person(600, 840, outfit="tshirt", shirt=BLUE_SHIRT, arm="down")
    img, m = compose(park, sh, "all")
    save(img, "person_background.jpg")
    save(m, "person_background_mask.png")
    meta["person_background"] = {"person": bbox_of(m), "face": norm_box(an["face"]),
                                 "torso": norm_box(an["torso"])}
    cut = img.convert("RGBA")
    cut.putalpha(m)
    save(cut, "person_cutout.png")
    for name, bg in [("person_on_white.jpg", bg_plain((248, 248, 250))),
                     ("person_on_studio.jpg", bg_studio()),
                     ("person_on_beach.jpg", bg_beach()),
                     ("person_night.jpg", bg_night())]:
        save(compose(bg, sh)[0], name)
    chk = checkerboard()
    chk.paste(img, (0, 0), m)
    save(chk, "person_transparent.jpg")
    # background-only layer (person removed, region filled with blurred bg)
    bg_only = finish(park.copy())
    save(bg_only, "park_background.jpg")

    # cartoon variant: posterize + ink edges
    poster = ImageOps.posterize(img, 3).filter(ImageFilter.SMOOTH_MORE)
    edges = img.convert("L").filter(ImageFilter.FIND_EDGES).point(lambda v: 0 if v > 40 else 255)
    cartoon = ImageChops.multiply(poster, edges.convert("RGB"))
    save(cartoon, "person_cartoon.jpg")

    # 3. red shirt -> suit
    sh_red, an = person(600, 840, outfit="tshirt", shirt=RED_SHIRT, arm="down")
    img_red, cloth = compose(park, sh_red, {"shirt", "sleeve"})
    save(img_red, "person_red_shirt.jpg")
    cloth = cloth.filter(ImageFilter.MaxFilter(9))  # dilate: give the editor room
    save(cloth, "person_red_shirt_cloth_mask.png")
    masked = img_red.copy()
    grey = Image.new("RGB", (W, H), (128, 128, 128))
    noise = Image.fromarray((np.random.rand(H, W, 3) * 255).astype(np.uint8))
    masked.paste(Image.blend(grey, noise, 0.35), (0, 0), cloth)
    save(masked, "person_red_shirt_masked.jpg")
    sh_suit, _ = person(600, 840, outfit="suit", arm="down")
    img_suit, _ = compose(park, sh_suit)
    save(img_suit, "person_suit.jpg")
    meta["person_red_shirt"] = {"cloth": bbox_of(cloth), "face": norm_box(an["face"]),
                                "torso": norm_box(an["torso"])}

    # diffusion frames: x_t = sqrt(a) x0 + sqrt(1-a) eps
    x0 = np.asarray(img_suit).astype(np.float32) / 255.0
    eps = np.random.randn(*x0.shape).astype(np.float32) * 0.5 + 0.5
    for i, a in enumerate([0.0, 0.08, 0.25, 0.5, 0.78, 1.0]):
        xt = np.clip(math.sqrt(a) * x0 + math.sqrt(1 - a) * eps, 0, 1)
        save(Image.fromarray((xt * 255).astype(np.uint8)), f"diffusion_{i}.jpg")

    # 4. empty hand -> phone / flowers
    sh_e, an = person(560, 840, outfit="tshirt", shirt=BLUE_SHIRT, arm="forward")
    img_e, m = compose(park, sh_e, "all")
    save(img_e, "person_empty_hand.jpg")
    hx, hy = an["hand"]
    meta["person_empty_hand"] = {"person": bbox_of(m), "hand": norm_pt(an["hand"]),
                                 "hand_box": norm_box((hx - 60, hy - 140, hx + 60, hy + 40)),
                                 "face": norm_box(an["face"])}
    sh_p, _ = person(560, 840, outfit="tshirt", shirt=BLUE_SHIRT, arm="forward", holding="phone")
    save(compose(park, sh_p)[0], "person_hand_phone.jpg")
    sh_f, _ = person(560, 840, outfit="tshirt", shirt=BLUE_SHIRT, arm="forward", holding="flowers")
    save(compose(park, sh_f)[0], "person_hand_flowers.jpg")

    # 5. dog on a chair
    img, d = vgradient((232, 222, 205), (210, 196, 176), 0, 640)
    fl, _ = vgradient((150, 110, 76), (120, 86, 58), 620, 900)
    img.paste(fl.crop((0, S(620), W * SS, H * SS)), (0, S(620)))
    d = ImageDraw.Draw(img)
    wood, dark = (140, 90, 50), (100, 62, 34)
    draw_shape(d, "rect", [430, 260, 470, 640], dark)
    draw_shape(d, "rect", [730, 260, 770, 640], dark)
    draw_shape(d, "rrect", [430, 250, 770, 300, 10], wood)
    draw_shape(d, "rrect", [400, 560, 800, 610, 8], wood)
    for lx in (420, 760):
        draw_shape(d, "rect", [lx, 600, lx + 22, 840], dark)
    fur, fur_d = (196, 146, 82), (150, 104, 52)
    draw_shape(d, "ellipse", [470, 410, 740, 590], fur)
    draw_shape(d, "line", [(720, 520), (800, 470)], fur_d, 24)
    for lx in (510, 560):
        draw_shape(d, "rrect", [lx, 520, lx + 36, 600, 14], fur)
    draw_shape(d, "ellipse", [500, 270, 660, 420], fur)
    draw_shape(d, "ellipse", [475, 270, 535, 380], fur_d)
    draw_shape(d, "ellipse", [625, 270, 685, 380], fur_d)
    draw_shape(d, "ellipse", [535, 345, 625, 425], (226, 186, 130))
    draw_shape(d, "ellipse", [565, 352, 597, 378], (30, 24, 22))
    for ex in (548, 612):
        draw_shape(d, "ellipse", [ex - 10, 320, ex + 10, 340], (30, 24, 22))
    draw_shape(d, "rect", [512, 418, 650, 432], (200, 40, 50))
    save(finish(img), "dog.jpg")
    meta["dog"] = {"dog": norm_box((465, 265, 805, 600)), "chair": norm_box((395, 245, 805, 845)),
                   "head": norm_box((475, 265, 690, 430)), "ear": norm_box((470, 265, 540, 385))}

    # 6. kitchen
    img, d = vgradient((236, 230, 218), (222, 214, 200), 0, 600)
    fl, _ = vgradient((176, 150, 120), (150, 124, 96), 600, 900)
    img.paste(fl.crop((0, S(600), W * SS, H * SS)), (0, S(600)))
    d = ImageDraw.Draw(img)
    draw_shape(d, "rect", [80, 110, 380, 400], (240, 240, 240))
    sky, _ = vgradient((130, 190, 240), (200, 228, 250), 0, 300)
    img.paste(sky.crop((0, 0, S(270), S(260))), (S(95), S(125)))
    d = ImageDraw.Draw(img)
    draw_shape(d, "rect", [225, 120, 235, 395], (240, 240, 240))
    draw_shape(d, "rect", [90, 255, 370, 265], (240, 240, 240))
    draw_shape(d, "rect", [0, 420, 1200, 450], (120, 110, 100))  # counter
    for cx_ in range(900, 1200, 110):
        draw_shape(d, "rrect", [cx_, 80, cx_ + 95, 300, 6], (170, 140, 110))
    sh_k, an_k = person(640, 870, h=560, outfit="tshirt", shirt=(40, 140, 120), arm="forward", holding="cup")
    render_shapes(img, sh_k)
    d = ImageDraw.Draw(img)
    draw_shape(d, "rrect", [200, 620, 1000, 660, 8], (124, 84, 52))  # table top
    for lx in (230, 950):
        draw_shape(d, "rect", [lx, 655, lx + 24, 880], (96, 62, 36))
    cups = []
    for cx_ in (320, 470, 860):
        draw_shape(d, "rrect", [cx_ - 30, 560, cx_ + 30, 624, 8], (250, 250, 250))
        draw_shape(d, "line", [(cx_ + 30, 578), (cx_ + 46, 590), (cx_ + 30, 606)], (250, 250, 250), 7)
        cups.append(norm_box((cx_ - 36, 552, cx_ + 52, 630)))
    draw_shape(d, "ellipse", [600, 600, 700, 626], (220, 220, 225))  # plate
    img = finish(img)
    save(img, "kitchen.jpg")
    hx, hy = an_k["hand"]
    meta["kitchen"] = {"cups_table": cups, "cup_held": norm_box((hx - 30, hy - 54, hx + 30, hy + 10)),
                       "table": norm_box((195, 615, 1005, 885)), "window": norm_box((78, 108, 382, 402)),
                       "person": norm_box((520, 260, 860, 870)), "face": norm_box(an_k["face"])}

    # 7. boy holding a red ball
    sh_b, an_b = person(520, 840, h=520, outfit="tshirt", shirt=(250, 196, 40), arm="forward", holding="ball", kid=True)
    img, m = compose(park, sh_b, "all")
    save(img, "boy_ball.jpg")
    bx, by = an_b["hand"]
    meta["boy_ball"] = {"boy": norm_box((400, 290, 650, 850)), "ball": norm_box((bx - 50, by - 96, bx + 50, by + 4)),
                        "hand": norm_pt(an_b["hand"]), "arm": norm_box((560, 360, bx + 30, 460))}

    # 8. landscape with many objects
    img, d = vgradient((110, 170, 230), (210, 230, 245), 0, 520)
    d = ImageDraw.Draw(img)
    draw_shape(d, "ellipse", [960, 80, 1060, 180], (255, 232, 150))
    for x0, h_, c in [(-100, 330, (110, 120, 150)), (250, 400, (96, 108, 140)), (650, 300, (120, 130, 160))]:
        draw_shape(d, "poly", [(x0, 540), (x0 + 300, 540 - h_), (x0 + 620, 540)], c)
        draw_shape(d, "poly", [(x0 + 245, 540 - h_ + 60), (x0 + 300, 540 - h_), (x0 + 355, 540 - h_ + 60)], (240, 244, 250))
    gr, _ = vgradient((110, 170, 80), (70, 130, 60), 520, 900)
    img.paste(gr.crop((0, S(520), W * SS, H * SS)), (0, S(520)))
    d = ImageDraw.Draw(img)
    draw_shape(d, "poly", [(0, 700), (500, 640), (1200, 690), (1200, 760), (500, 720), (0, 790)], (70, 140, 200))
    draw_shape(d, "rect", [760, 500, 940, 620], (230, 220, 200))
    draw_shape(d, "poly", [(740, 505), (850, 420), (960, 505)], (170, 60, 50))
    draw_shape(d, "rect", [830, 560, 870, 620], (110, 70, 40))
    for tx in (100, 560, 1060):
        draw_shape(d, "rect", [tx - 10, 520, tx + 10, 620], (90, 60, 40))
        draw_shape(d, "ellipse", [tx - 60, 410, tx + 60, 560], (40, 110, 50))
    for cx_, cy_ in [(260, 120), (600, 90)]:
        for ox in (0, 40, 80):
            draw_shape(d, "ellipse", [cx_ + ox - 40, cy_ - 25, cx_ + ox + 40, cy_ + 25], (250, 250, 255))
    save(finish(img), "landscape_nocar.jpg")
    draw_shape(d, "rrect", [200, 800, 380, 860, 14], (200, 40, 40))
    draw_shape(d, "rrect", [235, 765, 340, 810, 12], (180, 30, 30))
    for wx in (240, 345):
        draw_shape(d, "ellipse", [wx - 20, 840, wx + 20, 880], (30, 30, 30))
    save(finish(img), "landscape.jpg")
    meta["landscape"] = {"house": norm_box((735, 415, 965, 625)), "car": norm_box((195, 760, 385, 885)),
                         "lake": norm_box((0, 635, 1200, 795)), "tree": norm_box((495, 405, 625, 625)),
                         "mountain": norm_box((250, 140, 870, 540)), "sun": norm_box((955, 75, 1065, 185))}

    # 9. receipt (OCR scene)
    img = Image.new("RGB", (W, H), (36, 40, 52))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([380, 60, 820, 860], radius=10, fill=(250, 248, 240))
    lines = [("CORNER CAFE", 38, True), ("12 Marina Rd, Lagos", 20, False), ("", 14, False),
             ("Cappuccino        2,500", 26, False), ("Croissant         1,800", 26, False),
             ("Orange juice      1,500", 26, False), ("Water             1,0O0", 26, False),
             ("", 14, False), ("TOTAL             6,800", 30, True), ("", 14, False),
             ("Thank you!", 24, False)]
    y = 100
    boxes = []
    for text, size, bold in lines:
        f = font(size)
        if text:
            tw = d.textlength(text, font=f)
            x = 600 - tw / 2
            d.text((x, y), text, font=f, fill=(30, 30, 30))
            boxes.append({"text": text, "box": norm_box((x - 6, y - 4, x + tw + 6, y + size + 8))})
        y += size + 30
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    save(img, "receipt.jpg")
    meta["receipt"] = {"lines": boxes}

    # 10. ordinary room vs futuristic room
    img, d = vgradient((226, 214, 196), (206, 192, 172), 0, 620)
    fl, _ = vgradient((160, 126, 92), (130, 100, 70), 620, 900)
    img.paste(fl.crop((0, S(620), W * SS, H * SS)), (0, S(620)))
    d = ImageDraw.Draw(img)
    draw_shape(d, "rect", [760, 140, 1040, 420], (240, 240, 240))
    draw_shape(d, "rect", [775, 155, 1025, 405], (160, 205, 240))
    draw_shape(d, "rrect", [180, 560, 680, 720, 30], (110, 120, 150))
    draw_shape(d, "rrect", [200, 480, 660, 600, 30], (125, 135, 168))
    draw_shape(d, "rect", [860, 520, 880, 780], (60, 60, 60))
    draw_shape(d, "poly", [(820, 520), (920, 520), (890, 450), (850, 450)], (250, 230, 180))
    draw_shape(d, "rrect", [120, 700, 170, 790, 6], (170, 100, 60))
    for k in range(5):
        draw_shape(d, "ellipse", [100 + k * 12, 600 - k * 8, 150 + k * 12, 700 - k * 8], (50, 130, 60))
    save(finish(img), "room.jpg")
    img, d = vgradient((8, 10, 24), (18, 16, 44), 0, 900)
    d = ImageDraw.Draw(img)
    for k in range(10):
        y = 640 + k * 28
        draw_shape(d, "line", [(0, y), (1200, y)], (40, 60, 140), 2)
    for k in range(-6, 7):
        draw_shape(d, "line", [(600 + k * 40, 640), (600 + k * 220, 900)], (40, 60, 140), 2)
    draw_shape(d, "rrect", [760, 140, 1040, 420, 20], (20, 30, 70))
    draw_shape(d, "rrect", [775, 155, 1025, 405, 16], (60, 220, 255))
    draw_shape(d, "rrect", [180, 560, 680, 720, 50], (60, 30, 110))
    draw_shape(d, "rrect", [200, 480, 660, 600, 50], (80, 40, 150))
    draw_shape(d, "line", [(200, 718), (660, 718)], (236, 72, 220), 6)
    draw_shape(d, "ellipse", [830, 440, 910, 520], (120, 255, 240))
    draw_shape(d, "rect", [866, 520, 874, 780], (120, 255, 240))
    for k in range(4):
        draw_shape(d, "line", [(80, 160 + k * 60), (400, 160 + k * 60)], (60, 200, 255), 3)
    save(finish(img).filter(ImageFilter.GaussianBlur(0.8)), "room_futuristic.jpg")

    (OUT / "meta.json").write_text(json.dumps(meta, indent=2))
    print("  wrote meta.json")


if __name__ == "__main__":
    main()
