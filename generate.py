#!/usr/bin/env python3
"""Draw the news-image-20261204 entry: a one-day newspaper front page.

Friday 4 December 2026. Five verified stories of the day, drawn flat with
Pillow. No network, no photos, no external assets.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (178, 38, 30)
NAVY = (31, 58, 95)
STEEL = (91, 122, 153)
GOLD = (201, 162, 39)
LIGHT = (233, 227, 214)
GREY = (90, 90, 90)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False, serif=False):
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def skyline(draw, x0, y0, x1, y1):
    """Kyiv skyline silhouette with a half-mast flag and candles."""
    draw.rectangle([x0, y0, x1, y1], fill=NAVY)
    # buildings
    heights = [0.55, 0.8, 0.45, 0.95, 0.65, 0.75, 0.5, 0.9, 0.6]
    n = len(heights)
    bw = (x1 - x0) // n
    for i, hfrac in enumerate(heights):
        bx0 = x0 + i * bw + 3
        bx1 = x0 + (i + 1) * bw - 3
        by0 = y1 - int((y1 - y0) * hfrac)
        draw.rectangle([bx0, by0, bx1, y1], fill=(22, 42, 72))
        # lit windows
        for wy in range(by0 + 8, y1 - 6, 16):
            for wx in range(bx0 + 6, bx1 - 6, 14):
                if (wx + wy) % 29 < 9:
                    draw.rectangle([wx, wy, wx + 4, wy + 5], fill=GOLD)
    # flag pole with flag at half-mast
    px = x1 - 46
    draw.line([(px, y0 + 6), (px, y1)], fill=(220, 220, 210), width=4)
    fy = y0 + 34  # half-mast: flag hangs mid-pole
    draw.rectangle([px + 2, fy, px + 34, fy + 11], fill=(43, 108, 196))
    draw.rectangle([px + 2, fy + 11, px + 34, fy + 22], fill=(255, 213, 0))
    # candles along the bottom
    for i in range(7):
        cx = x0 + 26 + i * 52
        draw.rectangle([cx, y1 - 26, cx + 8, y1 - 6], fill=(240, 236, 224))
        draw.ellipse([cx + 1, y1 - 34, cx + 7, y1 - 26], fill=(255, 176, 32))


def tanker(draw, x0, y0, x1, y1):
    """Oil tanker on waves with a naval mine."""
    # sea
    draw.rectangle([x0, y0, x1, y1], fill=(214, 230, 238))
    for i, wy in enumerate([y1 - 26, y1 - 14]):
        for wx in range(x0, x1 - 30, 46):
            draw.arc([wx, wy, wx + 34, wy + 12], 0, 180, fill=STEEL, width=3)
    # hull
    hull = [(x0 + 8, y1 - 58), (x1 - 8, y1 - 58), (x1 - 26, y1 - 34), (x0 + 26, y1 - 34)]
    draw.polygon(hull, fill=(60, 60, 64))
    # deck containers
    draw.rectangle([x0 + 22, y1 - 82, x0 + 58, y1 - 58], fill=RED)
    draw.rectangle([x0 + 64, y1 - 82, x0 + 100, y1 - 58], fill=GOLD)
    draw.rectangle([x0 + 106, y1 - 76, x0 + 132, y1 - 58], fill=NAVY)
    # funnel with smoke (kept inside the art box)
    draw.rectangle([x1 - 44, y1 - 84, x1 - 28, y1 - 58], fill=INK)
    for i, (sx, sy, sr) in enumerate([(x1 - 38, y1 - 94, 6), (x1 - 46, y1 - 104, 7), (x1 - 56, y1 - 112, 8)]):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 150, 150))
    # naval mine, top right
    mx, my, mr = x1 - 34, y0 + 30, 13
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0), (-0.7, -0.7), (0.7, -0.7), (-0.7, 0.7), (0.7, 0.7)]:
        draw.line([(mx, my), (mx + dx * (mr + 9), my + dy * (mr + 9))], fill=INK, width=3)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=INK)


def train(draw, x0, y0, x1, y1):
    """Armoured train crossing at dawn."""
    # dawn sky
    draw.rectangle([x0, y0, x1, y1], fill=(250, 226, 178))
    draw.ellipse([x1 - 52, y0 + 8, x1 - 12, y0 + 48], fill=(255, 176, 32))
    # ground
    draw.rectangle([x0, y1 - 30, x1, y1], fill=(120, 110, 96))
    draw.line([(x0, y1 - 30), (x1, y1 - 30)], fill=INK, width=3)
    draw.line([(x0, y1 - 20), (x1, y1 - 20)], fill=INK, width=2)
    # three cars
    car_w = (x1 - x0 - 24) // 3
    for i in range(3):
        cx0 = x0 + 8 + i * car_w
        cx1 = cx0 + car_w - 8
        cy0, cy1 = y1 - 66, y1 - 32
        draw.rectangle([cx0, cy0, cx1, cy1], fill=NAVY if i != 1 else (43, 80, 140))
        for wx in range(cx0 + 8, cx1 - 10, 18):
            draw.rectangle([wx, cy0 + 8, wx + 11, cy0 + 20], fill=(255, 236, 160))
        draw.ellipse([cx0 + 10, cy1 - 2, cx0 + 22, cy1 + 10], fill=INK)
        draw.ellipse([cx1 - 22, cy1 - 2, cx1 - 10, cy1 + 10], fill=INK)


def bars(draw, x0, y0, x1, y1):
    """Jobs bar chart: October actual vs November expected."""
    draw.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    base = y1 - 30
    draw.line([(x0 + 8, base), (x1 - 8, base)], fill=INK, width=2)
    # Oct: 165k actual
    draw.rectangle([x0 + 18, base - 58, x0 + 52, base], fill=NAVY)
    # Nov: ~92k expected (dashed outline)
    bx0, bx1, btop = x0 + 66, x0 + 100, base - 33
    for xx in range(bx0, bx1, 8):
        draw.line([(xx, btop), (min(xx + 5, bx1), btop)], fill=RED, width=3)
        draw.line([(xx, base), (min(xx + 5, bx1), base)], fill=RED, width=3)
    for yy in range(btop, base, 8):
        draw.line([(bx0, yy), (bx0, min(yy + 5, base))], fill=RED, width=3)
        draw.line([(bx1, yy), (bx1, min(yy + 5, base))], fill=RED, width=3)
    f = font(15, bold=True)
    draw.text((x0 + 16, base + 5), "OCT", font=f, fill=INK)
    draw.text((x0 + 64, base + 5), "NOV", font=f, fill=INK)
    f2 = font(14, bold=True)
    draw.text((x0 + 10, base - 76), "165K", font=f2, fill=NAVY)
    draw.text((x0 + 58, base - 51), "~92K", font=f2, fill=RED)


def strike_train(draw, x0, y0, x1, y1):
    """A stopped side-view train under a red ban bar."""
    draw.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    # ground + rails
    draw.rectangle([x0, y1 - 30, x1, y1], fill=(226, 220, 208))
    draw.line([(x0, y1 - 30), (x1, y1 - 30)], fill=INK, width=3)
    draw.line([(x0, y1 - 20), (x1, y1 - 20)], fill=INK, width=2)
    # two cars
    car_w = (x1 - x0 - 16) // 2
    for i in range(2):
        cx0 = x0 + 6 + i * car_w
        cx1 = cx0 + car_w - 6
        cy0, cy1 = y1 - 62, y1 - 32
        draw.rectangle([cx0, cy0, cx1, cy1], fill=STEEL)
        for wx in range(cx0 + 7, cx1 - 9, 16):
            draw.rectangle([wx, cy0 + 7, wx + 10, cy0 + 18], fill=(210, 228, 240))
        draw.ellipse([cx0 + 8, cy1 - 2, cx0 + 20, cy1 + 10], fill=INK)
        draw.ellipse([cx1 - 20, cy1 - 2, cx1 - 8, cy1 + 10], fill=INK)
    # red diagonal ban bar
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    draw.line([(cx - 50, cy + 38), (cx + 50, cy - 38)], fill=RED, width=11)


def panel(draw, x0, y0, x1, y1, kicker, headline, body, art):
    draw.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    draw.rectangle([x0, y0, x1, y1], outline=(200, 192, 176), width=2)
    pad = 14
    art_w = 128
    art_x0 = x1 - pad - art_w
    left_w = art_x0 - 10 - (x0 + pad)
    tx = x0 + pad
    # kicker
    draw.text((tx, y0 + 10), kicker, font=font(17, bold=True), fill=RED)
    # art: right column, from headline height down to the bottom pad
    art_y0 = y0 + 36
    art_y1 = y1 - 12
    art(draw, art_x0, art_y0, x1 - pad, art_y1)
    # headline: left column only, so it can never run under the art
    hy = text_block(draw, tx, y0 + 36, headline, font(25, bold=True, serif=True),
                    INK, left_w, leading=29)
    # body: left column only
    text_block(draw, tx, hy + 8, body, font(18), INK, left_w, leading=23)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # outer frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tf = font(58, bold=True, serif=True)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    hline(d, M, W - M, 108, fill=INK, width=3)
    date = "F R I D A Y   4   D E C E M B E R   2 0 2 6"
    df = font(30, bold=True)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 120), date, font=df, fill=RED)
    hline(d, M, W - M, 164, fill=INK, width=2)

    # ---- lead story: Kyiv mourns ----
    ly = 180
    d.text((M, ly), "UKRAINE  •  WAR", font=font(20, bold=True), fill=RED)
    lead_head = "KYIV MOURNS"
    hf = font(88, bold=True, serif=True)
    d.text((M - 2, ly + 26), lead_head, font=hf, fill=INK)
    sub = ("Flags at half-mast as the capital honours 13 people killed in three "
           "days of Russian daylight strikes — and asks allies for air defences.")
    text_block(d, M, ly + 128, sub, font(25), INK, W - 2 * M, leading=32)
    skyline(d, M, ly + 208, W - M, ly + 322)

    # ---- divider ----
    hline(d, M, W - M, 528, fill=INK, width=3)

    # ---- 2x2 grid ----
    gx0, gx1 = M, W - M
    gy0, gy1 = 544, 886
    gw = (gx1 - gx0 - 16) // 2
    gh = (gy1 - gy0 - 16) // 2
    panel(d, gx0, gy0, gx0 + gw, gy0 + gh,
          "MIDDLE EAST  •  ENERGY",
          "Tanker hit by mine",
          "Tehran claims a tanker caught fire in Hormuz. "
          "Monitors have not verified it.",
          tanker)
    panel(d, gx0 + gw + 16, gy0, gx1, gy0 + gh,
          "ASIA  •  DIPLOMACY",
          "Kim home at dawn",
          "Kim Jong Un crossed home by armoured train "
          "after his first state visit to China.",
          train)
    panel(d, gx0, gy0 + gh + 16, gx0 + gw, gy1,
          "AMERICAS  •  ECONOMY",
          "Jobs report out today",
          "~92,000 jobs expected; jobless 4.1%. Last labour read "
          "before the Fed's Dec 9 call.",
          bars)
    panel(d, gx0 + gw + 16, gy0 + gh + 16, gx1, gy1,
          "EUROPE  •  LABOUR",
          "Italy stops for a day",
          "A 24-hour general strike halts trains, flights and schools "
          "across the country.",
          strike_train)

    # ---- footer ticker ----
    hline(d, M, W - M, 902, fill=INK, width=2)
    tick = ("ALSO TODAY:  Bolton faces sentencing in Maryland  •  "
            "England flu admissions hit a record high")
    text_block(d, M, 916, tick, font(20, bold=True), INK, W - 2 * M, leading=26)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
