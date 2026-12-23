#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

A warm, flat-illustration scene drawn entirely with Pillow primitives:
an orange tabby sits bolt upright with its paws neatly together and
huge innocent eyes, beside a toppled red mug and a glossy coffee
spill.  A trail of coffee paw-prints leads from the spill straight
to the cat, which is definitely a coincidence.

Rendered at 3x and downscaled for smooth edges.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

S = 3                      # supersample factor, downscaled at the end
W = H = 1024
OUT = "/output/entry.png"


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(size, top, bottom):
    strip = Image.new("RGB", (1, size[1]), top)
    d = ImageDraw.Draw(strip)
    for y in range(size[1]):
        d.point((0, y), fill=lerp(top, bottom, y / max(1, size[1] - 1)))
    return strip.resize(size)


def blob(d, cx, cy, rx, ry, wobble, fill, seed=0.0):
    """Organic puddle shape from a wobbled ellipse."""
    points = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        r = 1.0 + wobble * math.sin(3 * a + seed) + 0.5 * wobble * math.sin(5 * a + seed * 2)
        points.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    d.polygon(pts(points), fill=fill)
    return points


def thick_curve(d, points, width, fill):
    d.line(pts(points), fill=fill, width=int(sc(width)), joint="curve")
    for x, y in (points[0], points[-1]):
        r = width / 2
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=fill)


def paw_print(d, cx, cy, size, angle, fill):
    """One little coffee paw-print, rotated by angle (radians).

    The pad sits below four toe beans, all rotated around (cx, cy).
    """
    def rot(dx, dy):
        return (cx + dx * math.cos(angle) - dy * math.sin(angle),
                cy + dx * math.sin(angle) + dy * math.cos(angle))
    # main pad
    pad = [rot(size * 0.62 * math.cos(a), size * 0.5 * math.sin(a) + size * 0.18)
           for a in [2 * math.pi * i / 24 for i in range(24)]]
    d.polygon(pts(pad), fill=fill)
    for dx, dy in ((-0.62, -0.42), (-0.22, -0.62), (0.22, -0.62), (0.62, -0.42)):
        tx, ty = rot(dx * size, dy * size)
        r = size * 0.24
        d.ellipse(box(tx - r, ty - r * 1.25, tx + r, ty + r * 1.25), fill=fill)


# ---------------------------------------------------------------- scene
def draw_background(img):
    d = ImageDraw.Draw(img, "RGBA")
    # warm kitchen wall
    wall = vertical_gradient((sc(W), sc(660)), (255, 238, 205), (250, 214, 166))
    img.paste(wall, (0, 0))
    # soft morning window glow, upper right
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse(box(560, -260, 1180, 360), fill=(255, 252, 220, 120))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(sc(60))))
    d = ImageDraw.Draw(img, "RGBA")
    # arched window with sky, left of the cat
    d.rounded_rectangle(box(56, 84, 300, 470), radius=sc(120), fill=(196, 226, 232))
    d.rounded_rectangle(box(56, 84, 300, 470), radius=sc(120), outline=(214, 164, 110), width=int(sc(14)))
    d.ellipse(box(196, 130, 268, 202), fill=(255, 214, 92))          # sun
    d.ellipse(box(92, 210, 196, 252), fill=(255, 255, 255, 220))     # cloud
    d.ellipse(box(140, 196, 236, 240), fill=(255, 255, 255, 220))
    d.line(pts([(178, 92), (178, 462)]), fill=(214, 164, 110), width=int(sc(10)))
    d.line(pts([(64, 300), (292, 300)]), fill=(214, 164, 110), width=int(sc(10)))
    # hanging plant, upper right
    thick_curve(d, [(905, 0), (905, 92)], 5, (150, 105, 70))
    d.polygon(pts([(858, 92), (952, 92), (934, 168), (876, 168)]), fill=(199, 106, 74))
    d.rounded_rectangle(box(850, 84, 960, 112), radius=sc(10), fill=(176, 88, 60))
    for dx, dy, r in ((-52, 66, 34), (0, 44, 40), (52, 66, 34), (-26, 96, 28), (28, 96, 28)):
        d.ellipse(box(905 + dx - r, dy - r + 40, 905 + dx + r, dy + r + 40), fill=(104, 164, 96))
    for dx, dy in ((-70, 150), (72, 150), (-40, 196), (44, 196)):
        thick_curve(d, [(905, 120), (905 + dx * 0.7, 150), (905 + dx, dy)], 7, (88, 148, 84))
        d.ellipse(box(905 + dx - 16, dy - 10, 905 + dx + 16, dy + 22), fill=(118, 178, 106))
    # picture frame the cat is absolutely not looking at
    d.rounded_rectangle(box(660, 110, 820, 270), radius=sc(10), fill=(255, 248, 232))
    d.rounded_rectangle(box(660, 110, 820, 270), radius=sc(10), outline=(176, 120, 76), width=int(sc(12)))
    d.ellipse(box(712, 150, 768, 206), fill=(244, 164, 80))          # tiny portrait cat
    d.polygon(pts([(716, 162), (724, 132), (742, 156)]), fill=(244, 164, 80))
    d.polygon(pts([(764, 162), (756, 132), (738, 156)]), fill=(244, 164, 80))
    d.ellipse(box(728, 172, 738, 184), fill=(70, 50, 40))
    d.ellipse(box(744, 172, 754, 184), fill=(70, 50, 40))
    thick_curve(d, [(700, 238), (740, 222), (780, 238)], 7, (214, 120, 90))
    # tabletop
    table = vertical_gradient((sc(W), sc(H - 640)), (196, 132, 84), (158, 96, 58))
    img.paste(table, (0, sc(640)))
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(box(0, 632, W, 652), fill=(222, 160, 104))
    for y in (726, 824, 926):
        d.line(pts([(0, y), (W, y - 14)]), fill=(140, 84, 50, 130), width=int(sc(5)))
    for x, y in ((120, 790), (880, 760), (520, 960), (180, 950)):
        d.ellipse(box(x - 34, y - 9, x + 34, y + 9), outline=(140, 84, 50, 110), width=int(sc(4)))
    # table runner under the scene
    d.polygon(pts([(90, 700), (950, 676), (1010, 1000), (30, 1010)]), fill=(244, 226, 196, 200))
    d.polygon(pts([(90, 700), (950, 676), (958, 706), (98, 732)]), fill=(226, 120, 96, 220))
    d.polygon(pts([(44, 962), (1002, 952), (1010, 1000), (30, 1010)]), fill=(226, 120, 96, 220))
    return d


ORANGE = (244, 154, 66)
ORANGE_D = (222, 122, 44)
CREAM = (255, 240, 214)
INK = (74, 48, 36)
COFFEE = (96, 52, 30)
COFFEE_L = (140, 84, 48)


def draw_cat(d):
    cx = 392
    # soft shadow
    d.ellipse(box(cx - 235, 872, cx + 245, 952), fill=(90, 50, 30, 70))
    # tail wrapping around the front, tip pointing at the evidence
    thick_curve(d, [(cx + 150, 880), (cx + 250, 912), (cx + 120, 946),
                    (cx - 60, 950), (cx - 185, 922)], 52, ORANGE)
    for tx in (cx + 196, cx + 96, cx - 20, cx - 128):
        thick_curve(d, [(tx, 908), (tx + 8, 944)], 15, ORANGE_D)
    # haunches and sitting body
    d.ellipse(box(cx - 212, 636, cx - 30, 928), fill=ORANGE)     # left haunch
    d.ellipse(box(cx + 30, 636, cx + 212, 928), fill=ORANGE)     # right haunch
    d.polygon(pts([(cx - 168, 900), (cx - 138, 560), (cx - 60, 500),
                   (cx + 60, 500), (cx + 138, 560), (cx + 168, 900)]), fill=ORANGE)
    d.ellipse(box(cx - 168, 820, cx + 168, 928), fill=ORANGE)
    # cream chest bib, ending above the front legs
    d.polygon(pts([(cx - 92, 540), (cx + 92, 540), (cx + 58, 706),
                   (cx, 756), (cx - 58, 706)]), fill=CREAM)
    # body stripes
    for sx, sy in ((-150, 640), (-158, 716), (150, 640), (158, 716)):
        thick_curve(d, [(cx + sx, sy), (cx + sx * 0.78, sy + 26)], 16, ORANGE_D)
    # front legs, perfectly parallel, paws neatly together: innocence itself
    for lx in (cx - 78, cx + 14):
        d.rounded_rectangle(box(lx - 5, 688, lx + 69, 926), radius=sc(30), fill=ORANGE_D)
        d.rounded_rectangle(box(lx, 692, lx + 64, 922), radius=sc(28), fill=ORANGE)
        d.ellipse(box(lx - 14, 876, lx + 78, 938), fill=CREAM)
        d.ellipse(box(lx - 14, 876, lx + 78, 938), outline=(222, 186, 146), width=int(sc(4)))
        for toe in (lx + 10, lx + 32, lx + 54):
            d.line(pts([(toe, 900), (toe, 926)]), fill=(214, 170, 130), width=int(sc(5)))
    # one incriminating coffee smudge on the right paw
    d.ellipse(box(cx + 44, 890, cx + 78, 914), fill=COFFEE)
    d.ellipse(box(cx + 70, 908, cx + 90, 924), fill=COFFEE_L)
    # tail curled along the front, cream tip nearly touching the spill
    thick_curve(d, [(cx - 210, 918), (cx - 120, 958), (cx + 60, 962), (cx + 208, 936)], 44, ORANGE_D)
    thick_curve(d, [(cx - 210, 916), (cx - 120, 954), (cx + 60, 958), (cx + 208, 934)], 36, ORANGE)
    for tx in (cx - 150, cx - 40, cx + 80):
        thick_curve(d, [(tx, 938), (tx + 10, 972)], 14, ORANGE_D)
    d.ellipse(box(cx + 178, 912, cx + 240, 958), fill=CREAM)
    # ---- head: big, round, devastatingly innocent
    hy = 392
    # ears
    d.polygon(pts([(cx - 168, hy - 88), (cx - 196, hy - 238), (cx - 52, hy - 158)]), fill=ORANGE)
    d.polygon(pts([(cx + 168, hy - 88), (cx + 196, hy - 238), (cx + 52, hy - 158)]), fill=ORANGE)
    d.polygon(pts([(cx - 152, hy - 112), (cx - 170, hy - 200), (cx - 82, hy - 148)]), fill=(250, 178, 168))
    d.polygon(pts([(cx + 152, hy - 112), (cx + 170, hy - 200), (cx + 82, hy - 148)]), fill=(250, 178, 168))
    d.ellipse(box(cx - 196, hy - 178, cx + 196, hy + 188), fill=ORANGE)
    # forehead stripes
    for sx in (-64, 0, 64):
        thick_curve(d, [(cx + sx, hy - 172), (cx + sx * 0.9, hy - 116)], 17, ORANGE_D)
    for sx, sy in ((-178, hy - 30), (-184, hy + 36), (178, hy - 30), (184, hy + 36)):
        thick_curve(d, [(cx + sx, sy), (cx + sx * 0.8, sy + 14)], 15, ORANGE_D)
    # cream muzzle
    d.ellipse(box(cx - 118, hy + 52, cx + 118, hy + 186), fill=CREAM)
    # huge wide eyes, glancing pointedly AWAY from the mug (to the left)
    for ex in (cx - 84, cx + 84):
        d.ellipse(box(ex - 52, hy - 78, ex + 52, hy + 62), fill=(255, 255, 255))
        d.ellipse(box(ex - 52, hy - 78, ex + 52, hy + 62), outline=INK, width=int(sc(5)))
        ix, iy = ex - 20, hy - 26                     # iris shifted away from mug
        d.ellipse(box(ix - 34, iy - 42, ix + 34, iy + 42), fill=(84, 168, 96))
        d.ellipse(box(ix - 17, iy - 30, ix + 17, iy + 30), fill=(38, 30, 26))
        d.ellipse(box(ix - 22, iy - 34, ix - 2, iy - 12), fill=(255, 255, 255))
        d.ellipse(box(ix + 8, iy + 10, ix + 22, iy + 24), fill=(255, 255, 255, 220))
        # raised innocent brows
        thick_curve(d, [(ex - 46, hy - 104), (ex, hy - 122), (ex + 46, hy - 104)], 9, ORANGE_D)
    # pink nose and tiny flat "who, me?" mouth
    d.polygon(pts([(cx - 24, hy + 88), (cx + 24, hy + 88), (cx, hy + 116)]), fill=(240, 120, 130))
    thick_curve(d, [(cx, hy + 116), (cx, hy + 132)], 6, INK)
    thick_curve(d, [(cx - 34, hy + 130), (cx - 16, hy + 142), (cx, hy + 132)], 6, INK)
    thick_curve(d, [(cx + 34, hy + 130), (cx + 16, hy + 142), (cx, hy + 132)], 6, INK)
    # blush
    d.ellipse(box(cx - 168, hy + 78, cx - 96, hy + 122), fill=(250, 160, 140, 150))
    d.ellipse(box(cx + 96, hy + 78, cx + 168, hy + 122), fill=(250, 160, 140, 150))
    # whiskers
    for side in (-1, 1):
        for wy, tilt in ((hy + 92, -16), (hy + 116, 2), (hy + 140, 20)):
            thick_curve(d, [(cx + side * 92, wy),
                            (cx + side * 190, wy + tilt * 0.4),
                            (cx + side * 262, wy + tilt)], 5, (255, 252, 244))
    # slightly tilted halo of total innocence
    halo = Image.new("RGBA", (sc(340), sc(120)), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse(box(30, 34, 310, 92), outline=(255, 205, 64, 255), width=int(sc(17)))
    hd.ellipse(box(30, 34, 310, 92), outline=(255, 236, 150, 255), width=int(sc(6)))
    halo = halo.rotate(9, resample=Image.BICUBIC, expand=True)
    return halo, (cx, hy)


def draw_spill_and_mug(d):
    # glossy coffee spill spreading from the mug mouth toward the cat
    d.ellipse(box(520, 858, 980, 968), fill=(90, 50, 30, 60))
    blob(d, 748, 892, 232, 62, 0.16, COFFEE, seed=1.3)
    blob(d, 640, 906, 130, 42, 0.2, COFFEE, seed=4.0)
    blob(d, 748, 884, 196, 48, 0.14, COFFEE_L, seed=2.1)
    blob(d, 730, 876, 150, 34, 0.12, (168, 108, 66), seed=0.4)
    # glossy highlights
    thick_curve(d, [(626, 886), (706, 874), (790, 878)], 7, (255, 226, 190, 130))
    thick_curve(d, [(676, 916), (748, 910)], 6, (255, 226, 190, 100))
    # splashes and droplets
    for dx, dy, r in ((512, 862, 13), (548, 934, 10), (958, 842, 12),
                      (982, 912, 9), (906, 962, 11), (586, 838, 8), (700, 972, 8)):
        d.ellipse(box(dx - r, dy - r * 0.7, dx + r, dy + r * 0.7), fill=COFFEE)
    # the paw-print trail: from the spill, straight to the suspect
    paw_print(d, 664, 902, 27, -1.2, (222, 176, 128, 210))
    paw_print(d, 652, 978, 26, -1.45, (96, 52, 30, 235))
    paw_print(d, 104, 958, 26, -1.25, (96, 52, 30, 200))
    # ---- toppled red mug, mouth facing the spill (left), handle up
    mx, my = 792, 756
    # handle behind body
    d.arc(box(mx + 62, my - 118, mx + 212, my + 42), start=300, end=130,
          fill=(176, 52, 52), width=int(sc(30)))
    # body: a lying cylinder, slightly tapered toward the base (right)
    d.polygon(pts([(mx - 96, my - 104), (mx + 128, my - 82),
                   (mx + 128, my + 96), (mx - 96, my + 118)]), fill=(214, 64, 60))
    d.ellipse(box(mx + 92, my - 84, mx + 164, my + 98), fill=(190, 52, 52))   # base
    d.ellipse(box(mx + 108, my - 62, mx + 156, my + 76), fill=(226, 196, 178))
    # cream band + paw emblem on the mug
    d.polygon(pts([(mx - 30, my - 98), (mx + 34, my - 94),
                   (mx + 34, my + 104), (mx - 30, my + 110)]), fill=CREAM)
    paw_print(d, mx + 2, my + 8, 34, 0.0, (214, 64, 60))
    # shading and highlight along the body
    d.polygon(pts([(mx - 96, my + 66), (mx + 128, my + 52),
                   (mx + 128, my + 96), (mx - 96, my + 118)]), fill=(176, 52, 52, 160))
    thick_curve(d, [(mx - 78, my - 78), (mx + 40, my - 70), (mx + 116, my - 58)],
                16, (255, 190, 170, 190))
    # open mouth: rim, dark coffee inside, one last drip escaping
    d.ellipse(box(mx - 140, my - 112, mx - 52, my + 126), fill=(240, 226, 206))
    d.ellipse(box(mx - 130, my - 100, mx - 62, my + 114), fill=(120, 66, 38))
    d.ellipse(box(mx - 122, my - 84, mx - 72, my + 96), fill=COFFEE)
    thick_curve(d, [(mx - 118, my - 60), (mx - 104, my), (mx - 116, my + 62)],
                10, (255, 226, 190, 180))
    thick_curve(d, [(mx - 96, my + 118), (mx - 104, my + 152)], 13, COFFEE)
    d.ellipse(box(mx - 118, my + 146, mx - 90, my + 172), fill=COFFEE)
    # steam curls rising from the spill and the mug
    for sx, sy, ph in ((612, 838, 0.0),):
        curl = [(sx + 18 * math.sin(ph + t * 2.6), sy - t * 84) for t in
                [i / 20 for i in range(21)]]
        thick_curve(d, curl, 7, (255, 255, 255, 110))


def main():
    # Layer order: background, then spill/mug, then cat and halo on top.
    img = Image.new("RGBA", (sc(W), sc(H)), (255, 238, 205, 255))
    d = draw_background(img)
    draw_spill_and_mug(d)
    halo, (cx, hy) = draw_cat(d)
    img.alpha_composite(halo, (sc(cx - 170), sc(hy - 292)))
    # innocent sparkles around the head
    d = ImageDraw.Draw(img, "RGBA")
    for sx, sy, r in ((128, 196, 17), (636, 168, 14), (668, 330, 11), (104, 392, 11)):
        d.polygon(pts([(sx, sy - r), (sx + r * 0.28, sy - r * 0.28), (sx + r, sy),
                       (sx + r * 0.28, sy + r * 0.28), (sx, sy + r),
                       (sx - r * 0.28, sy + r * 0.28), (sx - r, sy),
                       (sx - r * 0.28, sy - r * 0.28)]), fill=(255, 205, 64, 235))
    # gentle vignette to focus the joke
    vig = Image.new("RGBA", img.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse(box(-260, -260, W + 260, H + 260), outline=(120, 66, 36, 90), width=int(sc(240)))
    img.alpha_composite(vig.filter(ImageFilter.GaussianBlur(sc(90))))
    final = img.convert("RGB").resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    final.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
