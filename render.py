#!/usr/bin/env python3
"""THE DAY IN SIX FRAMES — Wednesday, 25 November 2026.

Deterministic Pillow renderer for the news-image-20261125 resubmit.
Draws a 1024x1024 flat-illustration poster: a hero refinery panel, a 2x2
grid (KOSPI crash, warship sunk, turkey pardon, hostages freed), a wide
space panel, and an ALSO TODAY ticker. No network, no randomness without
a fixed seed, no timestamps, no photographs.

Usage: python3 render.py [output.png]   (default: entry.png beside this file)
"""
import hashlib
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.png")

SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W = 1024
BG = (18, 20, 28)
WHITE = (245, 246, 248)
MUTED = (150, 155, 168)
AMBER = (243, 178, 54)
DARK = (24, 22, 18)


def F(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, max_w, path, start, minimum=10):
    """Largest font size <= start whose text fits max_w."""
    size = start
    while size > minimum:
        f = F(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return F(path, minimum)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def chip(draw, x, y, text, bg, fg=WHITE):
    f = F(SANS_B, 15)
    w_ = int(draw.textlength(text, font=f)) + 18
    draw.rounded_rectangle([x, y, x + w_, y + 26], radius=6, fill=bg)
    draw.text((x + 9, y + 4), text, font=f, fill=fg)
    return w_


def headline_block(draw, x, y_bottom, head, cap, max_w, head_color=WHITE,
                   cap_color=(205, 208, 216), head_start=30, cap_start=17,
                   head_font=SANS_B, cap_font=SANS):
    hf = fit(draw, head, max_w, head_font, head_start)
    cf = fit(draw, cap, max_w, cap_font, cap_start)
    cap_y = y_bottom - 24
    head_y = cap_y - (hf.size + 12)
    draw.text((x, head_y), head, font=hf, fill=head_color)
    draw.text((x, cap_y), cap, font=cf, fill=cap_color)
    return head_y


img = Image.new("RGB", (W, W), BG)
d = ImageDraw.Draw(img)

MX = 16            # side margin
CW = W - 2 * MX    # content width = 992

# ---------------------------------------------------------------- masthead
title_f = fit(d, "THE DAY IN SIX FRAMES", CW, SANS_B, 66)
d.text((MX, 10), "THE DAY IN SIX FRAMES", font=title_f, fill=WHITE)
date_f = fit(d, "WEDNESDAY \u00b7 25 NOVEMBER 2026 \u00b7 WORLD NEWS IN ONE "
                "PICTURE \u00b7 SNAPSHOT 13:00 UTC", CW, SANS_B, 17)
d.text((MX, 76), "WEDNESDAY \u00b7 25 NOVEMBER 2026 \u00b7 WORLD NEWS IN ONE "
                 "PICTURE \u00b7 SNAPSHOT 13:00 UTC", font=date_f, fill=AMBER)

# ---------------------------------------------------------------- hero panel
HX0, HY0, HX1, HY1 = MX, 104, W - MX, 404
# dusk gradient: deep red (top) -> orange (bottom of sky)
sky_top = (94, 22, 30)
sky_bot = (238, 122, 44)
sky_h = 210
for i in range(sky_h):
    t = i / max(1, sky_h - 1)
    c = tuple(int(sky_top[k] + (sky_bot[k] - sky_top[k]) * t) for k in range(3))
    d.line([(HX0, HY0 + i), (HX1, HY0 + i)], fill=c)
# sun disc low on the horizon
d.ellipse([HX0 + 640, HY0 + 120, HX0 + 730, HY0 + 210], fill=(250, 190, 90))
# ground band
GY = HY0 + sky_h
d.rectangle([HX0, GY, HX1, HY1], fill=(10, 10, 12))
INK = (8, 8, 10)
# refinery silhouette: storage tanks
for tx, tw, th in [(60, 130, 62), (215, 110, 50), (700, 150, 70), (868, 96, 54)]:
    d.rectangle([HX0 + tx, GY - th, HX0 + tx + tw, GY], fill=INK)
    d.ellipse([HX0 + tx, GY - th - 10, HX0 + tx + tw, GY - th + 10], fill=INK)
# distillation towers
for tx, tw, th in [(360, 44, 150), (430, 34, 118), (560, 40, 138)]:
    d.rectangle([HX0 + tx, GY - th, HX0 + tx + tw, GY], fill=INK)
    for k in range(1, 5):
        py = GY - th + k * (th // 5)
        d.rectangle([HX0 + tx - 7, py, HX0 + tx + tw + 7, py + 5], fill=INK)
# connecting pipes
d.line([(HX0 + 120, GY - 84), (HX0 + 382, GY - 84)], fill=INK, width=9)
d.line([(HX0 + 452, GY - 64), (HX0 + 700, GY - 64)], fill=INK, width=9)
d.line([(HX0 + 580, GY - 100), (HX0 + 760, GY - 100)], fill=INK, width=7)
# flare stack with flame
FX = HX0 + 640
d.rectangle([FX, GY - 168, FX + 10, GY], fill=INK)
flame = [(FX - 4, GY - 168), (FX + 5, GY - 208), (FX + 14, GY - 168)]
d.polygon(flame, fill=(255, 140, 30))
d.polygon([(FX + 1, GY - 170), (FX + 5, GY - 192), (FX + 9, GY - 170)],
          fill=(255, 205, 80))
chip(d, HX0 + 14, HY0 + 14, "WAR", (178, 34, 40))
hf = fit(d, "HOUTHIS HIT SAUDI REFINERY", CW - 40, SANS_B, 46)
d.text((HX0 + 20, HY1 - 78), "HOUTHIS HIT SAUDI REFINERY", font=hf, fill=WHITE,
       stroke_width=1, stroke_fill=(0, 0, 0))
cf = fit(d, "Strike on Ras Tanura & Riyadh's finance district \u2014 Reuters",
         CW - 40, SANS, 20)
d.text((HX0 + 20, HY1 - 30),
       "Strike on Ras Tanura & Riyadh's finance district \u2014 Reuters",
       font=cf, fill=(215, 216, 222))

# ---------------------------------------------------------------- grid 2x2
GY0 = 412
PH = 190
GAP = 8
PW = (CW - 16) // 2          # 488
rows = [GY0, GY0 + PH + GAP]
cols = [MX, MX + PW + 16]
PAD = 14


def panel(x0, y0, bg):
    x1, y1 = x0 + PW, y0 + PH
    d.rectangle([x0, y0, x1, y1], fill=bg)
    return x0, y0, x1, y1


# --- panel 1: MONEY (KOSPI crash) ---
x0, y0, x1, y1 = panel(cols[0], rows[0], (13, 54, 56))
chip(d, x0 + PAD, y0 + PAD, "MONEY", (10, 110, 110))
# grid lines
for gx in range(x0 + 60, x1 - 20, 56):
    d.line([(gx, y0 + 48), (gx, y1 - 74)], fill=(26, 84, 86), width=1)
for gy in range(y0 + 56, y1 - 70, 26):
    d.line([(x0 + 24, gy), (x1 - 24, gy)], fill=(26, 84, 86), width=1)
# plunging line chart
pts = [(x0 + 30, y0 + 62), (x0 + 110, y0 + 58), (x0 + 170, y0 + 76),
       (x0 + 225, y0 + 70), (x0 + 290, y0 + 96), (x0 + 350, y0 + 92),
       (x0 + 415, y1 - 84)]
d.line(pts, fill=WHITE, width=4, joint="curve")
d.line(pts[-2:], fill=(232, 60, 52), width=5)
# big red down arrow at the end
ax, ay = pts[-1]
d.polygon([(ax - 4, ay - 26), (ax + 26, ay - 2), (ax - 28, ay + 8)],
          fill=(232, 60, 52))
headline_block(d, x0 + PAD, y1 - 10, "KOSPI CRASHES -5.3%",
               "Asia stocks tumble as tariff fears hit tech \u2014 Reuters",
               PW - 2 * PAD)

# --- panel 2: WAR AT SEA (warship sunk) ---
x0, y0, x1, y1 = panel(cols[1], rows[0], (10, 38, 84))
chip(d, x0 + PAD, y0 + PAD, "WAR", (178, 34, 40))
# warship silhouette (grey)
SHIP = (120, 122, 132)
sx, sy = x0 + 185, y0 + 84
d.polygon([(sx, sy), (sx + 210, sy), (sx + 188, sy + 20), (sx + 26, sy + 20)],
          fill=SHIP)
d.rectangle([sx + 52, sy - 16, sx + 120, sy], fill=SHIP)
d.rectangle([sx + 128, sy - 26, sx + 158, sy], fill=SHIP)
d.line([(sx + 168, sy - 34), (sx + 168, sy)], fill=SHIP, width=4)
d.rectangle([sx + 160, sy - 36, sx + 182, sy - 28], fill=(200, 60, 50))
d.line([(sx + 30, sy - 10), (sx + 52, sy - 10)], fill=SHIP, width=5)
# drone quadcopter + dotted path
dx_, dy_ = x0 + 48, y0 + 46
for t in [i / 22 for i in range(23)]:
    px = dx_ + 118 * t
    py = dy_ + 36 * t - 22 * math.sin(math.pi * t)
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(190, 200, 215))
qx, qy = dx_ + 126, dy_ + 32
d.rectangle([qx - 9, qy - 4, qx + 9, qy + 4], fill=(225, 228, 235))
for ox, oy in [(-14, -8), (14, -8), (-14, 8), (14, 8)]:
    d.line([(qx, qy), (qx + ox, qy + oy)], fill=(225, 228, 235), width=2)
    d.ellipse([qx + ox - 5, qy + oy - 2, qx + ox + 5, qy + oy + 2],
              outline=(225, 228, 235), width=2)
# wave bands (kept above the headline zone)
for k, wc in enumerate([(24, 74, 138), (34, 96, 168)]):
    wy = y0 + 106 + k * 8
    wave = []
    for wx in range(x0 + 6, x1 - 6, 8):
        wave.append((wx, wy + 2 * math.sin((wx - x0) / 22 + k * 1.7)))
    d.line(wave, fill=wc, width=2)
headline_block(d, x0 + PAD, y1 - 10, "WARSHIP SUNK OFF LIBYA",
               "Ukraine says sea drones sank a Russian warship \u2014 Reuters",
               PW - 2 * PAD)

# --- panel 3: POLITICS (turkey pardon) ---
CREAM = (246, 232, 200)
x0, y0, x1, y1 = panel(cols[0], rows[1], CREAM)
chip(d, x0 + PAD, y0 + PAD, "POLITICS", (146, 64, 30))
# turkey: fanned tail feathers (polygons from a hub), body, head
hx, hy = x0 + 322, y0 + 80
feather_cols = [(146, 84, 40), (178, 106, 48), (120, 66, 34), (196, 128, 60),
                (104, 56, 30)]
for i, ang in enumerate([-78, -52, -26, 0, 26, 52, 78]):
    a = math.radians(ang - 90)
    L = 62
    tip = (hx + L * math.cos(a), hy - 6 + L * math.sin(a))
    perp = (math.cos(a + math.pi / 2), math.sin(a + math.pi / 2))
    bw = 12
    d.polygon([(hx - bw * perp[0], hy - bw * perp[1]),
               (hx + bw * perp[0], hy + bw * perp[1]), tip],
              fill=feather_cols[i % len(feather_cols)])
d.ellipse([hx - 30, hy - 28, hx + 30, hy + 26], fill=(110, 66, 32))
d.ellipse([hx - 11, hy - 50, hx + 11, hy - 22], fill=(126, 78, 38))
d.polygon([(hx + 9, hy - 40), (hx + 23, hy - 34), (hx + 9, hy - 29)],
          fill=(232, 130, 30))
d.ellipse([hx + 2, hy - 43, hx + 6, hy - 39], fill=(20, 16, 12))
d.line([(hx - 9, hy + 26), (hx - 9, hy + 36)], fill=(90, 54, 26), width=3)
d.line([(hx + 9, hy + 26), (hx + 9, hy + 36)], fill=(90, 54, 26), width=3)
headline_block(d, x0 + PAD, y1 - 10, "TWO TURKEYS PARDONED",
               "Trump spares Freedom & Feathers for Thanksgiving \u2014 Reuters",
               PW - 2 * PAD, head_color=(46, 32, 18),
               cap_color=(96, 76, 50))

# --- panel 4: SOCIETY (hostages freed) ---
x0, y0, x1, y1 = panel(cols[1], rows[1], (44, 51, 64))
chip(d, x0 + PAD, y0 + PAD, "SOCIETY", (84, 96, 178))
# storefront
bx0, by0, bx1, by1 = x0 + 120, y0 + 50, x1 - 60, y1 - 78
d.rectangle([bx0, by0, bx1, by1], fill=(86, 96, 112))
# police lights on the roof
d.ellipse([bx0 + 66, by0 - 13, bx0 + 82, by0 - 3], fill=(235, 60, 55))
d.ellipse([bx0 + 86, by0 - 13, bx0 + 102, by0 - 3], fill=(70, 120, 245))
d.ellipse([bx0 + 60, by0 - 17, bx0 + 88, by0 + 1], outline=(235, 90, 80))
d.ellipse([bx0 + 80, by0 - 17, bx0 + 108, by0 + 1], outline=(110, 150, 250))
# awning stripes
stripe_w = (bx1 - bx0) // 8
for i in range(8):
    col = (196, 52, 48) if i % 2 == 0 else (238, 236, 228)
    d.polygon([(bx0 + i * stripe_w, by0 + 14),
               (bx0 + (i + 1) * stripe_w, by0 + 14),
               (bx0 + (i + 1) * stripe_w - 4, by0 + 30),
               (bx0 + i * stripe_w - 4, by0 + 30)], fill=col)
# door + windows
d.rectangle([bx0 + 22, by0 + 44, bx0 + 66, by1 - 6], fill=(30, 36, 46))
d.rectangle([bx0 + 88, by0 + 44, bx0 + 140, by1 - 6], fill=(168, 188, 205))
d.rectangle([bx0 + 156, by0 + 44, bx0 + 196, by1 - 6], fill=(30, 36, 46))
d.ellipse([bx0 + 56, by0 + 66, bx0 + 61, by0 + 71], fill=(220, 200, 90))
headline_block(d, x0 + PAD, y1 - 10, "20 HOSTAGES FREED",
               "Colombia police storm supermarket after 17 hours \u2014 BBC News",
               PW - 2 * PAD)

# ---------------------------------------------------------------- space panel
# Drawn on its own layer and pasted, so stars/smoke can never spill out.
SX0, SY0, SX1, SY1 = MX, 808, W - MX, 928
sp = Image.new("RGB", (SX1 - SX0, SY1 - SY0), (8, 10, 30))
sd = ImageDraw.Draw(sp)
rng = random.Random(20261125)
for _ in range(90):
    sx_ = rng.randint(6, (SX1 - SX0) - 6)
    sy_ = rng.randint(6, (SY1 - SY0) - 6)
    r = rng.choice([1, 1, 2])
    sd.ellipse([sx_ - r, sy_ - r, sx_ + r, sy_ + r],
               fill=(200, 205, 225) if r == 1 else (235, 238, 250))
# space station silhouette (top right, local coords)
stx, sty = (SX1 - SX0) - 226, 24
sd.rectangle([stx + 60, sty, stx + 96, sty + 14], fill=(150, 158, 175))
sd.rectangle([stx, sty + 2, stx + 52, sty + 12], fill=(70, 96, 150))
sd.rectangle([stx + 104, sty + 2, stx + 156, sty + 12], fill=(70, 96, 150))
sd.line([(stx + 78, sty + 14), (stx + 78, sty + 26)], fill=(150, 158, 175),
        width=3)
# rocket launching diagonally (local centre, angle -38 deg)
cx, cy = 729, 42
ang = math.radians(-38)
ux, uy = math.cos(ang), math.sin(ang)          # along body, toward nose
px_, py_ = -uy, ux                              # perpendicular
L, HW = 96, 15


def pt(along, perp):
    return (cx + along * ux + perp * px_, cy + along * uy + perp * py_)


# flame + smoke behind the tail
tail = pt(-L // 2, 0)
flame_tip = pt(-L // 2 - 44, 0)
sd.polygon([pt(-L // 2, -HW + 3), pt(-L // 2, HW - 3), flame_tip],
           fill=(255, 138, 32))
sd.polygon([pt(-L // 2, -6), pt(-L // 2, 6), pt(-L // 2 - 26, 0)],
           fill=(255, 205, 84))
for dxs, dys, rs in [(-50, 14, 10), (-72, 24, 14), (-96, 32, 17),
                     (-32, 26, 8)]:
    sd.ellipse([tail[0] + dxs - rs, tail[1] + dys - rs,
                tail[0] + dxs + rs, tail[1] + dys + rs], fill=(96, 100, 116))
# body, nose, fins, window
sd.polygon([pt(-L // 2, -HW), pt(L // 2 - 22, -HW), pt(L // 2 - 22, HW),
            pt(-L // 2, HW)], fill=(238, 240, 244))
sd.polygon([pt(L // 2 - 22, -HW), pt(L // 2 + 14, 0), pt(L // 2 - 22, HW)],
           fill=(214, 64, 52))
sd.polygon([pt(-L // 2, -HW), pt(-L // 2 - 16, -HW - 14),
            pt(-L // 2 + 12, -HW)], fill=(214, 64, 52))
sd.polygon([pt(-L // 2, HW), pt(-L // 2 - 16, HW + 14), pt(-L // 2 + 12, HW)],
           fill=(214, 64, 52))
win = pt(14, 0)
sd.ellipse([win[0] - 7, win[1] - 7, win[0] + 7, win[1] + 7],
           fill=(70, 120, 190), outline=(40, 44, 56), width=2)
img.paste(sp, (SX0, SY0))
chip(d, SX0 + PAD, SY0 + PAD, "SPACE", (52, 84, 168))
hf = fit(d, "SHENZHOU-24 LIFTS OFF", 470, SANS_B, 32)
d.text((SX0 + PAD, SY1 - 66), "SHENZHOU-24 LIFTS OFF", font=hf, fill=WHITE)
cf = fit(d, "First foreign astronaut boards China's Tiangong station "
            "\u2014 Reuters", 560, SANS, 17)
d.text((SX0 + PAD, SY1 - 32),
       "First foreign astronaut boards China's Tiangong station \u2014 Reuters",
       font=cf, fill=(205, 208, 216))

# ---------------------------------------------------------------- ticker
TX0, TY0, TX1, TY1 = 0, 936, W, 984
d.rectangle([TX0, TY0, TX1, TY1], fill=AMBER)
ticker = ("ALSO TODAY \u2014 Real Madrid 5-1 PSV \u00b7 Russia's 500,000 war "
          "dead \u00b7 Huawei guilty in New York \u00b7 Bitcoin slips to "
          "$59,257 \u00b7 UK energy bills to jump 26% \u00b7 Thanksgiving "
          "travel chaos at O'Hare")
size = 19
while size > 10:
    tf = F(SANS_B, size)
    lines = wrap(d, ticker, tf, W - 28)
    if len(lines) <= 2 and all(d.textlength(ln, font=tf) <= W - 28
                               for ln in lines):
        break
    size -= 1
total_h = len(lines) * (size + 3)
ly = TY0 + (TY1 - TY0 - total_h) // 2
for ln in lines:
    lw = d.textlength(ln, font=tf)
    d.text(((W - lw) / 2, ly), ln, font=tf, fill=DARK)
    ly += size + 3

# ---------------------------------------------------------------- footer
foot = ("Every story checked against the source named with it \u00b7 All 50 "
        "stories in STORIES.md \u00b7 Drawn by render.py \u2014 no photographs")
ff = fit(d, foot, CW, SANS, 13)
fw_ = d.textlength(foot, font=ff)
d.text(((W - fw_) / 2, 994), foot, font=ff, fill=MUTED)

img.save(OUT)
data = open(OUT, "rb").read()
print("wrote", OUT)
print("size", img.size)
print("bytes", len(data))
print("sha256", hashlib.sha256(data).hexdigest())
