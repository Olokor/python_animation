"""
make_thumbnail.py
Draws the YouTube thumbnail (1280x720 PNG) with Pillow, using the same palette
as the video. Output: output/thumbnail.png

    python make_thumbnail.py
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
NAVY_TOP, NAVY_BOT = (4, 9, 20), (12, 24, 56)
CYAN, AMBER, VIOLET, WHITE = (34, 211, 238), (251, 191, 36), (139, 92, 246), (248, 250, 252)

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\arial.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / H
        c = tuple(int(NAVY_TOP[i] * (1 - t) + NAVY_BOT[i] * t) for i in range(3))
        for x in range(W):
            px[x, y] = c

    # glow layer
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)

    # token row (left) and attention arcs
    tokens = ["The", "bank", "was", "crowded"]
    x = 60
    boxes = []
    for i, tk in enumerate(tokens):
        f = font(44)
        tw = gd.textlength(tk, font=f)
        bx = (x, 470, x + tw + 44, 550)
        boxes.append(bx)
        x = bx[2] + 16
    d = ImageDraw.Draw(img)
    for i, bx in enumerate(boxes):
        col = AMBER if tokens[i] == "bank" else CYAN
        for g in (gd,):
            g.rounded_rectangle(bx, 16, outline=col, width=8)
        d.rounded_rectangle(bx, 16, fill=(15, 29, 63), outline=col, width=4)
        d.text(((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2), tokens[i], font=font(44), fill=WHITE, anchor="mm")
    # arcs from "bank" to the other tokens
    bank = boxes[1]
    bcx = (bank[0] + bank[2]) / 2
    for j, (w, col) in zip((3, 0), ((10, AMBER), (4, CYAN))):
        tb = boxes[j]
        tcx = (tb[0] + tb[2]) / 2
        top = 470 - (20 + abs(tcx - bcx) * 0.18)
        pts = []
        for k in range(41):
            t = k / 40
            xx = bcx * (1 - t) + tcx * t
            yy = 470 - 4 * (top_h := (470 - top)) * t * (1 - t)
            pts.append((xx, yy))
        d.line(pts, fill=col, width=w, joint="curve")
        gd.line(pts, fill=col, width=w + 8, joint="curve")

    # neural net (right)
    layers = [3, 5, 5, 3]
    xs = [800, 920, 1040, 1160]
    ys_of = lambda n: [560 - (n - 1) * 33 + i * 66 for i in range(n)]
    for li in range(len(layers) - 1):
        for ya in ys_of(layers[li]):
            for yb in ys_of(layers[li + 1]):
                d.line([(xs[li], ya), (xs[li + 1], yb)], fill=(40, 70, 130), width=2)
    for li, n in enumerate(layers):
        for k, yy in enumerate(ys_of(n)):
            col = VIOLET if li in (1, 2) else CYAN
            if li == 3 and k == 1:
                col = AMBER
            gd.ellipse((xs[li] - 24, yy - 24, xs[li] + 24, yy + 24), fill=col)
            d.ellipse((xs[li] - 16, yy - 16, xs[li] + 16, yy + 16), fill=col, outline=WHITE, width=2)

    glow = glow.filter(ImageFilter.GaussianBlur(18))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.55)
    d = ImageDraw.Draw(img)
    # redraw crisp objects on top of the glow
    for i, bx in enumerate(boxes):
        col = AMBER if tokens[i] == "bank" else CYAN
        d.rounded_rectangle(bx, 16, fill=(15, 29, 63), outline=col, width=4)
        d.text(((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2), tokens[i], font=font(44), fill=WHITE, anchor="mm")

    # headline
    d.text((60, 70), "HOW CHATGPT", font=font(120), fill=WHITE)
    d.text((60, 205), "UNDERSTANDS TEXT", font=font(98), fill=AMBER)
    d.text((60, 330), "Transformers & Attention, animated", font=font(44), fill=CYAN)
    os.makedirs("output", exist_ok=True)
    img.save(os.path.join("output", "thumbnail.png"))
    print("wrote output/thumbnail.png")


if __name__ == "__main__":
    main()
