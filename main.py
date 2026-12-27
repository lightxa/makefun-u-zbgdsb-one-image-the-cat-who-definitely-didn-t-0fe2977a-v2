#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Deterministic, PIL-only render of a prim, wide-eyed cat sitting beside a
sofa with a torn-open armrest, bursting stuffing and a trail of paw
prints. No text anywhere in the image: the evidence tells the joke.
"""

import math
import os
import random

from PIL import Image, ImageDraw

W = H = 1024

WALL = (248, 232, 201)
FLOOR = (178, 122, 74)
FLOOR_DARK = (148, 98, 58)
RUG = (197, 86, 76)
RUG_INNER = (214, 112, 96)
TEAL = (24, 112, 117)
TEAL_LIGHT = (46, 152, 155)
TEAL_MID = (33, 133, 139)
TEAL_DARK = (14, 72, 79)
MUSTARD = (240, 183, 66)
ORANGE = (240, 143, 49)
ORANGE_DARK = (204, 104, 28)
ORANGE_LIGHT = (252, 176, 92)
CREAM = (255, 243, 219)
PINK = (244, 150, 158)
STUFFING = (255, 252, 244)
STUFFING_SHADE = (222, 216, 199)
INK = (43, 34, 30)


def stuffing_cluster(d, rng, cx, cy, radius, count):
    """A puffy cluster of white sofa stuffing."""
    for _ in range(count):
        ang = rng.uniform(0, math.tau)
        dist = rng.uniform(0, radius)
        x = cx + math.cos(ang) * dist
        y = cy + math.sin(ang) * dist * 0.82
        r = rng.uniform(radius * 0.28, radius * 0.52)
        d.ellipse([x - r, y - r, x + r, y + r], fill=STUFFING,
                  outline=STUFFING_SHADE, width=3)
    d.ellipse([cx - radius * 0.42, cy - radius * 0.36,
               cx + radius * 0.42, cy + radius * 0.36], fill=STUFFING)


def paw_print(d, x, y, s, color):
    """One paw print: a main pad with four toe beans above it."""
    d.ellipse([x - s, y - s * 0.72, x + s, y + s * 0.72], fill=color)
    for dx, dy in ((-1.05, -0.95), (-0.38, -1.28), (0.38, -1.28), (1.05, -0.95)):
        tx, ty = x + dx * s, y + dy * s
        d.ellipse([tx - s * 0.34, ty - s * 0.44, tx + s * 0.34, ty + s * 0.44],
                  fill=color)


def jagged_hole(d, cx, cy, rx, ry, rng):
    """A torn hole with ragged fabric flaps around a dark interior."""
    pts = []
    steps = 16
    for i in range(steps):
        ang = math.tau * i / steps
        wobble = rng.uniform(0.72, 1.12)
        pts.append((cx + math.cos(ang) * rx * wobble,
                    cy + math.sin(ang) * ry * wobble))
    d.polygon(pts, fill=(36, 30, 29))
    # Fabric flaps peeling back from the rim.
    for i in range(0, steps, 2):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % steps]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        out_x = cx + (mx - cx) * 1.45
        out_y = cy + (my - cy) * 1.45
        d.polygon([(x1, y1), (x2, y2), (out_x, out_y)],
                  fill=TEAL_LIGHT, outline=TEAL_DARK)


def render():
    rng = random.Random(7)
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # --- Room: wall, framed picture, hanging lamp, floor, rug ---
    d.rectangle([0, 752, W, H], fill=FLOOR)
    for y in range(792, H, 56):
        d.line([0, y, W, y], fill=FLOOR_DARK, width=4)
    for x in range(60, W, 210):
        d.line([x, 752, x - 46, H], fill=FLOOR_DARK, width=3)
    d.rectangle([0, 736, W, 758], fill=(255, 248, 232))
    d.ellipse([36, 786, 988, 1002], fill=RUG)
    d.ellipse([76, 808, 948, 982], fill=RUG_INNER)

    d.rounded_rectangle([88, 66, 292, 238], radius=10,
                        fill=(120, 82, 52))
    d.rectangle([106, 84, 274, 220], fill=(168, 216, 228))
    d.ellipse([222, 100, 260, 138], fill=(252, 205, 82))
    d.polygon([(106, 220), (168, 150), (224, 220)], fill=(96, 160, 102))
    d.polygon([(176, 220), (232, 164), (274, 220)], fill=(74, 140, 88))

    d.line([862, 0, 862, 96], fill=INK, width=5)
    d.polygon([(800, 168), (924, 168), (892, 96), (832, 96)], fill=MUSTARD,
              outline=(196, 142, 38))
    d.ellipse([842, 158, 882, 190], fill=(255, 226, 140))

    # --- Sofa ---
    d.ellipse([44, 742, 736, 842], fill=(0, 0, 0, 52))
    d.rounded_rectangle([82, 326, 672, 648], radius=64, fill=TEAL,
                        outline=TEAL_DARK, width=7)
    d.rounded_rectangle([132, 362, 362, 566], radius=42, fill=TEAL_MID)
    d.rounded_rectangle([382, 362, 616, 566], radius=42, fill=TEAL_MID)
    for bx in (196, 298, 446, 552):
        for by in (428, 500):
            d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=TEAL_DARK)
    d.rounded_rectangle([96, 574, 662, 776], radius=38, fill=TEAL,
                        outline=TEAL_DARK, width=6)
    d.rounded_rectangle([148, 572, 382, 682], radius=34, fill=TEAL_LIGHT)
    d.rounded_rectangle([392, 572, 618, 682], radius=34, fill=TEAL_LIGHT)
    # Mustard cushion, untouched on the far side.
    d.polygon([(158, 502), (268, 474), (292, 592), (182, 620)],
              fill=MUSTARD, outline=(196, 142, 38))
    d.polygon([(176, 514), (256, 494), (274, 580), (194, 600)],
              outline=(196, 142, 38), width=5)
    # Armrests: left intact, right (next to the cat) destroyed.
    d.rounded_rectangle([52, 468, 178, 782], radius=46, fill=TEAL,
                        outline=TEAL_DARK, width=7)
    d.rounded_rectangle([572, 468, 712, 782], radius=46, fill=TEAL,
                        outline=TEAL_DARK, width=7)
    for lx in (112, 626):
        d.rectangle([lx, 776, lx + 30, 824], fill=(92, 60, 38))

    # Paw prints across the seat, heading for the right armrest.
    paw_print(d, 442, 646, 17, TEAL_DARK)
    paw_print(d, 508, 622, 17, TEAL_DARK)
    paw_print(d, 566, 648, 17, TEAL_DARK)

    # Claw scratches above the tear.
    for i in range(4):
        x = 600 + i * 26
        d.line([(x, 492), (x - 16, 556)], fill=(214, 240, 238), width=7)

    # The crime scene: a big torn hole kept visible, stuffing bursting
    # around its rim (not covering it), and a loose spring poking out.
    jagged_hole(d, 642, 632, 66, 108, rng)
    stuffing_cluster(d, rng, 676, 540, 54, 12)
    stuffing_cluster(d, rng, 614, 726, 52, 12)
    stuffing_cluster(d, rng, 716, 690, 42, 10)
    stuffing_cluster(d, rng, 586, 560, 34, 8)
    spring = [(642 + (22 if i % 2 else -22), 566 + i * 19) for i in range(7)]
    d.line(spring, fill=(170, 173, 180), width=8, joint="curve")
    # Tufts flung through the air toward the cat, and chunks on the rug.
    stuffing_cluster(d, rng, 736, 548, 26, 7)
    stuffing_cluster(d, rng, 692, 786, 40, 10)
    stuffing_cluster(d, rng, 612, 836, 34, 9)
    stuffing_cluster(d, rng, 742, 862, 28, 8)

    # Paw-print trail on the rug, from sofa to suspect.
    paw_print(d, 596, 878, 17, (146, 62, 54))
    paw_print(d, 648, 920, 17, (146, 62, 54))
    paw_print(d, 702, 886, 17, (146, 62, 54))

    # --- The cat: sitting primly, radiating innocence ---
    d.ellipse([706, 864, 966, 950], fill=(0, 0, 0, 52))
    # Haunches and torso.
    d.ellipse([718, 688, 956, 928], fill=ORANGE, outline=ORANGE_DARK, width=6)
    d.ellipse([752, 596, 922, 902], fill=ORANGE)
    d.ellipse([792, 652, 884, 864], fill=CREAM)
    for sx, sy in ((748, 700), (740, 762), (926, 700), (934, 762)):
        d.line([(sx, sy), (sx + (26 if sx < 837 else -26), sy + 12)],
               fill=ORANGE_DARK, width=9)
    # Front legs together, paws side by side like a good cat.
    for lx in (788, 846):
        d.rounded_rectangle([lx, 748, lx + 42, 912], radius=20, fill=ORANGE,
                            outline=ORANGE_DARK, width=5)
        d.ellipse([lx - 6, 892, lx + 48, 930], fill=ORANGE_LIGHT,
                  outline=ORANGE_DARK, width=5)
        for tx in (lx + 8, lx + 21, lx + 34):
            d.line([(tx, 902), (tx, 918)], fill=ORANGE_DARK, width=4)

    # Tail curled neatly around the front paws, tip resting by the paw.
    tail = []
    for deg in range(168, 11, -4):
        rad = math.radians(deg)
        tail.append((837 + math.cos(rad) * 128, 852 + math.sin(rad) * 84))
    d.line(tail, fill=ORANGE_DARK, width=40, joint="curve")
    d.line(tail, fill=ORANGE, width=30, joint="curve")
    for deg in (140, 112, 84, 56):
        rad = math.radians(deg)
        x = 837 + math.cos(rad) * 128
        y = 852 + math.sin(rad) * 84
        d.line([(x - math.cos(rad) * 14, y - math.sin(rad) * 14),
                (x + math.cos(rad) * 14, y + math.sin(rad) * 14)],
               fill=ORANGE_DARK, width=8)
    tip_x, tip_y = tail[-1]
    d.ellipse([tip_x - 17, tip_y - 17, tip_x + 17, tip_y + 17],
              fill=ORANGE_LIGHT, outline=ORANGE_DARK, width=4)
    # Ears straight up.
    d.polygon([(744, 446), (758, 318), (842, 396)], fill=ORANGE,
              outline=ORANGE_DARK)
    d.polygon([(930, 446), (916, 318), (832, 396)], fill=ORANGE,
              outline=ORANGE_DARK)
    d.polygon([(766, 420), (776, 350), (822, 398)], fill=PINK)
    d.polygon([(908, 420), (898, 350), (852, 398)], fill=PINK)
    # Head.
    d.ellipse([716, 386, 958, 632], fill=ORANGE, outline=ORANGE_DARK, width=6)
    d.ellipse([768, 516, 906, 626], fill=CREAM)
    for sx in (796, 837, 878):
        d.line([(sx, 402), (sx, 442)], fill=ORANGE_DARK, width=9)
    for sx, sy, ex in ((728, 500, 766), (732, 540, 768),
                       (946, 500, 908), (942, 540, 906)):
        d.line([(sx, sy), (ex, sy + 8)], fill=ORANGE_DARK, width=8)
    # Wide innocent eyes locked on the viewer.
    for ex in (792, 882):
        d.ellipse([ex - 34, 468, ex + 34, 552], fill=(255, 255, 255),
                  outline=INK, width=5)
        d.ellipse([ex - 17, 486, ex + 17, 540], fill=INK)
        d.ellipse([ex - 12, 490, ex + 2, 506], fill=(255, 255, 255))
        d.ellipse([ex + 6, 522, ex + 14, 532], fill=(255, 255, 255))
        d.arc([ex - 36, 430, ex + 36, 486], start=205, end=335,
              fill=ORANGE_DARK, width=8)
    # Small nose, tiny virtuous mouth, whiskers.
    d.polygon([(822, 548), (852, 548), (837, 566)], fill=(232, 110, 124))
    d.arc([806, 556, 838, 592], start=8, end=140, fill=INK, width=5)
    d.arc([836, 556, 868, 592], start=40, end=172, fill=INK, width=5)
    for wy, tilt in ((540, -14), (562, 0), (584, 14)):
        d.line([(778, wy), (688, wy + tilt)], fill=(255, 255, 255), width=5)
        d.line([(896, wy), (986, wy + tilt)], fill=(255, 255, 255), width=5)
    # Incriminating stuffing stuck on the head and on one front paw:
    # the two places a cat who never touched the sofa would not have it.
    stuffing_cluster(d, rng, 842, 386, 38, 10)
    stuffing_cluster(d, rng, 800, 906, 24, 8)
    # One nervous sweat drop beside the ear, under all that innocence.
    d.polygon([(700, 424), (684, 462), (716, 462)], fill=(120, 196, 232))
    d.ellipse([682, 448, 718, 484], fill=(120, 196, 232))
    d.ellipse([690, 456, 700, 470], fill=(220, 244, 255))

    return img.convert("RGB")


def self_check(path):
    with Image.open(path) as img:
        assert img.format == "PNG", f"not a PNG: {img.format}"
        assert img.size == (1024, 1024), f"wrong size: {img.size}"
        assert img.mode == "RGB", f"wrong mode: {img.mode}"
        colors = img.getcolors(maxcolors=1 << 22)
        assert colors is not None and len(colors) > 30, "image looks blank"
        extrema = img.convert("L").getextrema()
        assert extrema[1] - extrema[0] > 120, "not enough tonal variation"
        counts = {color: n for n, color in colors}
        for name, color in (("stuffing", STUFFING), ("cat", ORANGE),
                            ("sofa", TEAL)):
            assert counts.get(color, 0) > 1000, f"{name} barely visible"
    print(f"self_check ok: {path} 1024x1024 RGB PNG, {len(colors)} colors, "
          f"stuffing={counts[STUFFING]}px cat={counts[ORANGE]}px "
          f"sofa={counts[TEAL]}px")


def main():
    img = render()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.png"
        img.save(path, "PNG")
    except OSError:
        path = "./entry.png"
        img.save(path, "PNG")
    self_check(path)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
