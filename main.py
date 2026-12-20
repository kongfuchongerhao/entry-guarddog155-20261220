"""World's Worst Guard Dog: The Snack Heist.

Wordless comedy image, drawn with PIL at 2x and downscaled to 1024x1024.
The guard dog (cap, badge collar) proudly holds a flashlight on the cookie
jar and gives a thumbs-up while a raccoon on the counter stuffs its cheeks.
No text anywhere: the gag is faces, poses and staging.
"""
import math
import os

from PIL import Image, ImageDraw

S = 2  # supersample factor
W = H = 1024 * S


def sc(v):
    return int(v * S)


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


img = Image.new("RGB", (W, H), (247, 227, 184))
d = ImageDraw.Draw(img, "RGBA")

INK = (58, 40, 28)
WALL = (247, 227, 184)
WALL_D = (238, 205, 150)
FLOOR = (176, 116, 72)
FLOOR_D = (150, 94, 56)
CAB = (94, 140, 140)
CAB_D = (72, 112, 112)
COUNTER = (250, 246, 238)
DOG = (232, 168, 92)
DOG_D = (196, 128, 62)
DOG_L = (250, 220, 172)
NAVY = (38, 54, 96)
GOLD = (245, 190, 60)
RAC = (128, 130, 138)
RAC_D = (74, 76, 86)
RAC_L = (214, 216, 222)
PINK = (244, 130, 140)
RED = (214, 64, 64)


def ell(x0, y0, x1, y1, fill, outline=None, width=5):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def rrect(x0, y0, x1, y1, r, fill, outline=None, width=5):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width) if outline else 1)


def poly(pts, fill, outline=None, width=5):
    p = [(sc(x), sc(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=sc(width), joint="curve")


def line(pts, fill, width=6):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=sc(width), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill, width=6):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


# ---------- kitchen background ----------
for i in range(8):  # wall stripes
    if i % 2 == 0:
        d.rectangle(box(i * 128, 0, i * 128 + 64, 820), fill=WALL_D)
d.rectangle(box(0, 820, 1024, 1024), fill=FLOOR)
for x in range(0, 1024, 128):  # floor boards
    line([(x, 820), (x - 60, 1024)], FLOOR_D, 4)
line([(0, 820), (1024, 820)], FLOOR_D, 6)

# night window, top-left
rrect(48, 48, 300, 320, 18, (30, 42, 84), INK, 7)
line([(174, 48), (174, 320)], INK, 6)
line([(48, 184), (300, 184)], INK, 6)
ell(86, 84, 158, 156, (250, 240, 190))          # moon
ell(116, 76, 176, 140, (30, 42, 84))
for sx, sy in [(220, 90), (262, 140), (210, 250), (110, 260), (256, 268)]:
    poly([(sx, sy - 12), (sx + 4, sy - 4), (sx + 12, sy), (sx + 4, sy + 4),
          (sx, sy + 12), (sx - 4, sy + 4), (sx - 12, sy), (sx - 4, sy - 4)],
         (250, 240, 190))

# wall cabinets, top-right (one door ajar, empty shelf)
rrect(560, 56, 990, 300, 14, CAB, INK, 7)
line([(775, 56), (775, 300)], CAB_D, 6)
rrect(584, 80, 751, 276, 10, None, CAB_D, 5)
rrect(799, 80, 966, 276, 10, (52, 70, 70), CAB_D, 5)   # open dark cabinet
ell(726, 168, 748, 190, GOLD, INK, 4)
poly([(966, 80), (1024, 130), (1024, 330), (966, 276)], CAB_D, INK, 6)

# ---------- counter (right) ----------
rrect(500, 586, 1024, 640, 10, COUNTER, INK, 7)
d.rectangle(box(524, 640, 1024, 980), fill=CAB)
d.rectangle(box(524, 640, 1024, 980), outline=INK, width=sc(7))
for cx in (560, 730, 900):  # cabinet doors + knobs
    rrect(cx, 676, cx + 140, 940, 12, None, CAB_D, 6)
    ell(cx + 58, 700, cx + 82, 724, GOLD, INK, 4)

# a wedge of cheese at the far end of the counter
poly([(936, 586), (1010, 586), (1010, 522)], (250, 200, 70), INK, 6)
for hx, hy in [(982, 560), (996, 574), (962, 574)]:
    ell(hx, hy, hx + 14, hy + 14, (226, 168, 44))

# tipped cookie jar spilling cookies toward the raccoon
ell(742, 452, 872, 586, (190, 225, 235, 200), INK, 7)
ell(742, 452, 872, 586, None, (255, 255, 255), 3)
rrect(700, 486, 752, 552, 10, (160, 200, 215), INK, 6)   # jar mouth
ell(668, 560, 716, 592, GOLD, INK, 5)                    # lid on counter


def cookie(cx, cy, r=26):
    ell(cx - r, cy - r, cx + r, cy + r, (216, 150, 84), INK, 5)
    for dx, dy in [(-0.4, -0.3), (0.35, -0.45), (0.1, 0.25),
                   (-0.45, 0.4), (0.5, 0.35)]:
        ell(cx + dx * r - 5, cy + dy * r - 5, cx + dx * r + 5,
            cy + dy * r + 5, (92, 54, 30))


for cx, cy in [(706, 574), (662, 584), (756, 580), (806, 512), (842, 548)]:
    cookie(cx, cy, 24)

# ---------- raccoon on the counter, cheeks stuffed ----------
# striped tail curling up behind
for i in range(6):
    t = i / 5
    tx = 648 + 66 * math.sin(t * 2.2)
    ty = 560 - 150 * t
    ell(tx - 30, ty - 30, tx + 30, ty + 30,
        RAC if i % 2 == 0 else RAC_D, INK, 5)
# body
ell(560, 428, 720, 600, RAC, INK, 7)
ell(596, 478, 684, 596, RAC_L)
# feet
ell(566, 570, 626, 600, RAC_D, INK, 5)
ell(660, 570, 720, 600, RAC_D, INK, 5)
# bulging cheeks + head
ell(566, 330, 714, 472, RAC, INK, 7)
ell(552, 392, 632, 472, RAC_L, INK, 5)    # left stuffed cheek
ell(648, 392, 728, 472, RAC_L, INK, 5)    # right stuffed cheek
# ears
poly([(584, 348), (566, 292), (622, 322)], RAC, INK, 6)
poly([(696, 348), (714, 292), (658, 322)], RAC, INK, 6)
poly([(588, 336), (580, 308), (606, 324)], PINK)
poly([(692, 336), (700, 308), (674, 324)], PINK)
# mask
poly([(574, 366), (640, 348), (706, 366), (700, 414), (640, 430),
      (580, 414)], RAC_D)
# sly happy eyes (closed arcs) + nose + crumb mouth
arc(592, 372, 626, 402, 15, 165, (255, 255, 255), 7)
arc(654, 372, 688, 402, 15, 165, (255, 255, 255), 7)
ell(624, 420, 656, 446, INK)
arc(614, 436, 666, 472, 20, 160, INK, 6)
for cx, cy in [(612, 462), (668, 458), (640, 478)]:
    ell(cx - 5, cy - 5, cx + 5, cy + 5, (216, 150, 84))
# paws: one cramming a cookie in, one clutching the loot sack
line([(592, 500), (612, 452)], RAC, 34)
line([(592, 500), (612, 452)], INK, 3)
cookie(616, 440, 30)
ell(596, 428, 640, 472, RAC_D, INK, 5)
# loot sack overflowing beside it
poly([(838, 986), (862, 856), (922, 812), (982, 856), (1006, 986)],
     (150, 116, 78), INK, 7)
line([(872, 864), (972, 864)], INK, 6)
cookie(904, 830, 28)
cookie(952, 842, 24)
ell(878, 788, 914, 836, RED, INK, 5)      # apple on top of loot
line([(896, 790), (906, 768)], (90, 60, 30), 6)
line([(688, 506), (640, 540)], RAC, 32)   # other paw on sack side

# ---------- the guard dog (big, left, beaming at viewer) ----------
# wagging tail with motion arcs
arc(96, 640, 300, 900, 100, 250, DOG_D, 10)
arc(64, 610, 300, 930, 100, 250, DOG_D, 8)
poly([(210, 820), (96, 716), (128, 676), (248, 772)], DOG, INK, 7)
ell(84, 664, 150, 730, DOG_L, INK, 6)
# legs + feet
rrect(238, 800, 322, 962, 36, DOG, INK, 7)
rrect(372, 800, 456, 962, 36, DOG, INK, 7)
ell(216, 936, 344, 992, DOG_L, INK, 7)
ell(352, 936, 480, 992, DOG_L, INK, 7)
for fx in (262, 300, 398, 436):
    line([(fx, 950), (fx, 978)], INK, 5)
# body
ell(196, 520, 500, 880, DOG, INK, 8)
ell(262, 600, 434, 856, DOG_L)
# left arm: big thumbs-up to the viewer, clear of the ear
line([(232, 620), (96, 560)], DOG, 64)
ell(28, 470, 140, 582, DOG, INK, 7)                    # fist
rrect(88, 376, 138, 486, 24, DOG, INK, 7)              # thumb up
ell(98, 386, 128, 422, DOG_L)
for i in range(3):                                     # curled fingers
    arc(40 + i * 4, 492 + i * 26, 132, 544 + i * 26, 300, 80, INK, 5)
# right arm extended, holding the flashlight on the jar
line([(462, 612), (584, 540)], DOG, 60)
ell(552, 500, 632, 580, DOG, INK, 7)                   # paw
# flashlight + beam (drawn over counter edge, under raccoon glow)
poly([(612, 512), (900, 420), (900, 620), (612, 560)],
     (255, 238, 140, 165))
rrect(588, 500, 668, 556, 12, RED, INK, 7)
poly([(668, 492), (706, 506), (706, 550), (668, 564)], (90, 90, 100), INK, 6)
ell(694, 504, 720, 552, (255, 246, 180), INK, 5)
# head: huge, dopey, proud
ell(150, 196, 546, 560, DOG, INK, 9)
# floppy ears
poly([(214, 250), (146, 330), (162, 520), (234, 540), (244, 360)], DOG_D, INK, 7)
poly([(482, 250), (550, 330), (534, 520), (462, 540), (452, 360)], DOG_D, INK, 7)
# muzzle
ell(238, 392, 458, 552, DOG_L, INK, 6)
ell(302, 398, 394, 464, INK)                           # nose
ell(322, 408, 356, 432, (255, 255, 255))               # nose shine
# enormous grin with tongue lolling out
arc(246, 420, 450, 560, 15, 165, INK, 10)
poly([(316, 516), (392, 516), (384, 606), (348, 626), (322, 600)],
     PINK, INK, 6)
line([(354, 530), (354, 600)], (214, 96, 110), 6)
for tx in (282, 404):                                  # two goofy teeth
    rrect(tx, 500, tx + 30, 540, 8, (255, 255, 255), INK, 5)
# blissful closed eyes + raised brows
arc(216, 316, 300, 376, 15, 165, INK, 11)
arc(396, 316, 480, 376, 15, 165, INK, 11)
arc(222, 282, 294, 322, 200, 330, DOG_D, 9)
arc(402, 282, 474, 322, 210, 340, DOG_D, 9)
# blush
ell(196, 420, 262, 462, (244, 150, 130, 160))
ell(434, 420, 500, 462, (244, 150, 130, 160))
# guard cap with gold badge (no lettering)
poly([(196, 268), (226, 150), (348, 108), (470, 150), (500, 268)],
     NAVY, INK, 8)
rrect(176, 252, 520, 296, 20, NAVY, INK, 7)
ell(314, 158, 382, 226, GOLD, INK, 6)                  # cap badge
poly([(348, 172), (356, 188), (373, 190), (360, 201), (364, 218),
      (348, 208), (332, 218), (336, 201), (323, 190), (340, 188)], NAVY)
# collar + badge tag
arc(238, 520, 458, 640, 20, 160, RED, 26)
ell(318, 596, 378, 656, GOLD, INK, 6)
poly([(348, 608), (354, 622), (369, 624), (357, 633), (361, 648),
      (348, 639), (335, 648), (339, 633), (327, 624), (342, 622)], NAVY)

# hearts: the guard adores the thief
def heart(cx, cy, s, fill):
    poly([(cx, cy + s), (cx - s, cy - s * 0.2), (cx - s * 0.55, cy - s),
          (cx, cy - s * 0.35), (cx + s * 0.55, cy - s),
          (cx + s, cy - s * 0.2)], fill, INK, 4)


heart(566, 316, 28, PINK)
heart(752, 330, 22, RED)
heart(96, 330, 20, PINK)

# paw-print trail across the floor toward the counter
for px, py, a in [(560, 1002, 0), (668, 1002, 0), (776, 1002, 0)]:
    ell(px - 18, py - 12, px + 18, py + 16, (120, 76, 44))
    for dx in (-20, -7, 7, 20):
        ell(px + dx - 7, py - 30, px + dx + 7, py - 14, (120, 76, 44))

out = img.resize((1024, 1024), Image.LANCZOS)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out.save(os.path.join(out_dir, "entry.png"), optimize=True)
print("wrote entry.png 1024x1024")
