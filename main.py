"""Deny Everything: The Cat on the Keyboard.

Draws one 1024x1024 picture with Pillow: a cat caught sitting on a
keyboard, one paw still planted on the keys, wearing its best innocent
denying face while the monitor glows with the gibberish it just typed --
and the email it just sent to the boss.
"""

import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor, downscaled at the end for smooth edges
W = H = 1024 * S


def font(size, bold=False, mono=False):
    names = []
    if mono:
        names = ["DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"]
    else:
        names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    for name in names:
        for root in ("/usr/share/fonts/truetype/dejavu/",
                     "/usr/share/fonts/truetype/liberation/"):
            try:
                return ImageFont.truetype(root + name, size * S)
            except OSError:
                continue
    return ImageFont.load_default(size=size * S)


def rr(d, box, radius, **kw):
    d.rounded_rectangle([v * S for v in box], radius=radius * S, **kw)


def ell(d, box, **kw):
    d.ellipse([v * S for v in box], **kw)


def line(d, pts, **kw):
    if "width" in kw:
        kw["width"] = kw["width"] * S
    d.line([(x * S, y * S) for x, y in pts], **kw)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def text(d, xy, s, fnt, **kw):
    d.text((xy[0] * S, xy[1] * S), s, font=fnt, **kw)


def draw():
    img = Image.new("RGB", (W, H), (16, 18, 38))
    d = ImageDraw.Draw(img, "RGBA")

    # room: soft vertical gradient + screen glow
    for y in range(1024):
        t = y / 1024
        c = (int(16 + 26 * t), int(18 + 14 * t), int(38 + 30 * t))
        d.line([(0, y * S), (W, y * S)], fill=c, width=S)
    ell(d, (60, -260, 964, 560), fill=(80, 200, 220, 42))

    # ---- monitor with the gibberish ----
    rr(d, (84, 52, 940, 478), 28, fill=(24, 27, 44), outline=(90, 100, 140), width=4 * S)
    rr(d, (112, 80, 912, 436), 16, fill=(10, 42, 52))
    for i, c in enumerate([(255, 95, 95), (255, 200, 80), (95, 230, 140)]):
        ell(d, (138 + i * 40, 102, 162 + i * 40, 126), fill=c)
    text(d, (300, 98), "untitled — definitely not the cat", font(25, mono=True),
         fill=(150, 200, 210))
    # the twist, up top where the ears cannot hide it: it already sent
    rr(d, (140, 142, 884, 206), 12, fill=(255, 84, 84))
    text(d, (166, 154), "EMAIL TO BOSS: SENT!", font(42, bold=True),
         fill=(255, 255, 255))
    text(d, (742, 158), "UNDO?", font(36, bold=True), fill=(255, 230, 150))
    text(d, (140, 228), "asdfghjkl; qwertyuiop", font(52, bold=True, mono=True),
         fill=(140, 240, 220))
    text(d, (140, 300), "zzzz;;;;;;  mmmmmmm,,,", font(52, bold=True, mono=True),
         fill=(140, 240, 220))
    text(d, (140, 372), "pppoooiii   999999999", font(52, bold=True, mono=True),
         fill=(110, 200, 200))
    # monitor stand
    poly(d, [(462, 478), (562, 478), (592, 540), (432, 540)], fill=(24, 27, 44))

    # ---- desk ----
    poly(d, [(0, 800), (1024, 800), (1024, 1024), (0, 1024)], fill=(58, 40, 66))

    # ---- keyboard (perspective trapezoid) ----
    poly(d, [(120, 742), (904, 742), (986, 992), (38, 992)], fill=(34, 38, 62),
         outline=(100, 112, 160))
    rows = [(758, 52, 66), (822, 58, 74), (892, 64, 82)]
    for ri, (y, kh, kw) in enumerate(rows):
        x = 150 - ri * 22
        while x + kw < 880 + ri * 22:
            fill = (74, 84, 124)
            rr(d, (x, y, x + kw - 10, y + kh - 12), 9, fill=fill)
            x += kw
    rr(d, (330, 952, 694, 986), 10, fill=(74, 84, 124))  # spacebar

    # ---- cat body sitting on the keyboard ----
    orange, dark, cream = (245, 150, 60), (196, 104, 32), (255, 232, 200)
    # tail curling round the side, tip up
    import math
    tail = [(690 + 190 * math.sin(a), 896 - 150 * (1 - math.cos(a)) / 2 - 140 * a)
            for a in [i / 14 for i in range(15)]]
    line(d, tail, fill=orange, width=50)
    ell(d, (818, 690, 882, 754), fill=cream)
    # body + belly
    ell(d, (330, 620, 700, 930), fill=orange)
    ell(d, (420, 700, 612, 920), fill=cream)
    for x in (392, 622):  # body stripes
        line(d, [(x, 700), (x - 14, 770)], fill=dark, width=13)

    # raised paw: the universal "wasn't me"
    line(d, [(648, 700), (782, 580)], fill=orange, width=74)
    ell(d, (736, 512, 836, 616), fill=orange)
    ell(d, (758, 536, 814, 596), fill=(255, 170, 180))
    for dx in (-26, 0, 26):
        ell(d, (786 + dx - 13, 500, 786 + dx + 13, 532), fill=(255, 170, 180))

    # head
    poly(d, [(348, 470), (372, 318), (486, 408)], fill=orange)   # left ear
    poly(d, [(676, 470), (652, 318), (538, 408)], fill=orange)   # right ear
    poly(d, [(378, 448), (392, 362), (458, 412)], fill=(255, 170, 180))
    poly(d, [(646, 448), (632, 362), (566, 412)], fill=(255, 170, 180))
    ell(d, (318, 392, 706, 740), fill=orange)
    for x in (452, 512, 572):  # forehead stripes
        line(d, [(x, 410), (x, 462)], fill=dark, width=14)
    # muzzle
    ell(d, (408, 596, 616, 716), fill=cream)
    # huge innocent eyes, pupils slid up-and-away
    for cx in (436, 588):
        ell(d, (cx - 62, 486, cx + 62, 612), fill=(255, 255, 255))
        ell(d, (cx - 30, 496, cx + 18, 556), fill=(30, 26, 34))
        ell(d, (cx - 20, 504, cx - 2, 524), fill=(255, 255, 255))
    # raised worried brows
    d.arc([372 * S, 452 * S, 500 * S, 530 * S], 200, 330, fill=dark, width=11 * S)
    d.arc([524 * S, 452 * S, 652 * S, 530 * S], 210, 340, fill=dark, width=11 * S)
    # nose + small shocked "o" mouth
    poly(d, [(488, 622), (536, 622), (512, 648)], fill=(240, 110, 130))
    ell(d, (492, 656, 532, 700), fill=(120, 50, 55))
    ell(d, (502, 668, 522, 692), fill=(240, 130, 145))
    # blush + whiskers
    ell(d, (352, 612, 428, 652), fill=(255, 150, 150, 130))
    ell(d, (596, 612, 672, 652), fill=(255, 150, 150, 130))
    for dy in (-16, 6, 28):
        line(d, [(420, 636 + dy), (268, 618 + dy * 2)], fill=(255, 244, 224), width=6)
        line(d, [(604, 636 + dy), (756, 618 + dy * 2)], fill=(255, 244, 224), width=6)

    # paw still planted on the keys, one key glowing under it
    rr(d, (238, 884, 330, 950), 12, fill=(255, 84, 84))
    text(d, (268, 896), "!", font(44, bold=True), fill=(255, 255, 255))
    line(d, [(392, 760), (322, 862)], fill=orange, width=80)
    ell(d, (252, 838, 392, 938), fill=orange)
    for dx in (-38, 0, 38):
        line(d, [(322 + dx, 866), (322 + dx, 906)], fill=dark, width=8)

    # denial speech bubble
    rr(d, (652, 428, 972, 516), 34, fill=(255, 255, 255))
    poly(d, [(716, 512), (668, 576), (792, 514)], fill=(255, 255, 255))
    text(d, (690, 448), "wasn't me.", font(44, bold=True), fill=(30, 30, 48))

    return img.resize((1024, 1024), Image.LANCZOS)


def main():
    os.makedirs("/output", exist_ok=True)
    draw().save("/output/entry.png", optimize=True)
    print("wrote /output/entry.png (1024x1024)")


if __name__ == "__main__":
    main()
