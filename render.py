#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page (1024x1024 PNG).

Drawn from scratch with PIL: a newspaper front page whose headline is the
Strait of Hormuz tanker fires, with five more stories from the same day.
All facts were checked against live reporting on 6 Dec 2026.
"""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 243, 234)
INK = (18, 18, 18)
NAVY = (15, 35, 64)
NAVY2 = (24, 52, 88)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)
LINE = (200, 192, 175)
SEA = (11, 31, 51)
FIRE1 = (232, 93, 4)
FIRE2 = (244, 140, 6)
FIRE3 = (250, 204, 21)
SMOKE = (120, 118, 112)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


def draw_scene(draw, x0, y0, x1, y1):
    """Strait of Hormuz at dusk: burning tankers on a dark sea."""
    rng = random.Random(20261206)
    # sky: dusk gradient, dark blue at top to ember orange at horizon
    horizon = y0 + int((y1 - y0) * 0.55)
    for y in range(y0, horizon + 1):
        t = (y - y0) / max(1, horizon - y0)
        r = int(16 + (214 - 16) * t)
        g = int(32 + (110 - 32) * t)
        b = int(58 + (42 - 58) * t)
        draw.line([(x0, y), (x1, y)], fill=(r, g, b))
    # low sun glow (kept small, inside the sky band)
    for r in range(26, 0, -2):
        draw.ellipse([x0 + 700 - r, horizon - 16 - r // 2,
                      x0 + 700 + r, horizon - 16 + r // 2],
                     fill=(232, 120 + r * 2, 40))
    # sea
    draw.rectangle([x0, horizon, x1, y1], fill=SEA)
    for i in range(26):
        wx = x0 + rng.randint(0, x1 - x0 - 90)
        wy = horizon + 8 + rng.randint(0, y1 - horizon - 12)
        wl = rng.randint(30, 90)
        draw.line([(wx, wy), (wx + wl, wy)], fill=(46, 86, 122), width=2)
    # three tankers, hull + superstructure + fire + smoke
    tankers = [(60, 1.00), (380, 0.82), (690, 1.12)]
    for tx, sc in tankers:
        hull_w, hull_h = int(230 * sc), int(26 * sc)
        hx, hy = x0 + tx, horizon + 26
        draw.polygon([(hx, hy), (hx + hull_w, hy),
                      (hx + hull_w - 18, hy + hull_h),
                      (hx + 18, hy + hull_h)], fill=(8, 8, 10))
        draw.rectangle([hx + hull_w - 62, hy - int(30 * sc),
                        hx + hull_w - 26, hy], fill=(12, 12, 14))
        draw.rectangle([hx + 26, hy - int(16 * sc),
                        hx + 44, hy], fill=(12, 12, 14))
        # deck containers
        for k in range(4):
            cx = hx + 58 + k * 30
            draw.rectangle([cx, hy - int(12 * sc), cx + 24, hy],
                           fill=(52 + k * 8, 48, 44))
        # flames on deck
        fx = hx + int(120 * sc)
        for j, (fw, fh, col) in enumerate([(52, 74, FIRE1),
                                           (38, 56, FIRE2),
                                           (22, 38, FIRE3)]):
            draw.polygon([(fx - fw // 2, hy),
                          (fx - fw // 4, hy - fh),
                          (fx, hy - fh - 14),
                          (fx + fw // 4, hy - fh),
                          (fx + fw // 2, hy)], fill=col)
        # smoke column, kept inside the scene band
        sx = fx + 6
        for j in range(3):
            sy = hy - 52 - j * 12
            sr = 10 + j * 4
            draw.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
                         fill=(SMOKE[0], SMOKE[1], SMOKE[2]))
    # (no jet drawn: the F-16 is carried by the headline text, keeping the
    # scene's flames and smoke unobstructed)


def brief(draw, x, y, w, kicker, head, body, source):
    """One full-width brief row: kicker + headline on line 1, summary on line 2."""
    draw.line([(x, y), (x + w, y)], fill=INK, width=2)
    f_k = font(SANS_B, 20)
    f_h = font(SANS_B, 27)
    f_b = font(SANS, 21)
    f_s = font(SANS_B, 17)
    sw = draw.textlength(source, font=f_s)
    draw.text((x + w - sw, y + 8), source, font=f_s, fill=GREY)
    # shrink headline until kicker + headline fits the row width
    size = 27
    while size > 18:
        f_h = font(SANS_B, size)
        line1 = kicker + "  —  " + head
        if draw.textlength(line1, font=f_h) <= w - sw - 16:
            break
        size -= 1
    draw.text((x, y + 6), kicker, font=f_h, fill=RED)
    kw = draw.textlength(kicker + "  —  ", font=f_h)
    draw.text((x + kw, y + 6), head, font=f_h, fill=INK)
    draw.text((x, y + 36), body, font=f_b, fill=(52, 50, 46))


def fit_font(draw, text, path, start, max_w):
    size = start
    while size > 12:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, size)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.rectangle([0, 0, W, 6], fill=RED)
    draw_center(d, 16, "THE WORLD IN ONE DAY", font(SERIF_B, 58), (247, 243, 234))
    draw_center(d, 78, "SUNDAY  •  6  DECEMBER  2026", font(SANS_B, 26), GOLD)
    d.line([(0, 112), (W, 112)], fill=RED, width=4)

    # ---- headline zone ----
    d.text((36, 128), "THE GULF IN FLAMES  —  STRAIT OF HORMUZ",
           font=font(SANS_B, 27), fill=RED)
    # right-aligned dateline
    dl = "AL JAZEERA  •  6 DEC"
    dw = d.textlength(dl, font=font(SANS_B, 20))
    d.text((W - 36 - dw, 132), dl, font=font(SANS_B, 20), fill=GREY)

    f_h1 = fit_font(d, "ABLAZE IN HORMUZ", SERIF_B, 88, W - 72)
    f_h2 = fit_font(d, "FIVE TANKERS", SERIF_B, 88, W - 72)
    f_head = f_h1 if f_h1.size <= f_h2.size else f_h2
    d.text((36, 158), "FIVE TANKERS", font=f_head, fill=INK)
    d.text((36, 158 + f_head.size + 6), "ABLAZE IN HORMUZ", font=f_head, fill=INK)
    sub = ("Fires erupt aboard five oil tankers in the Strait as the Gulf crisis "
           "deepens — a US F-16 goes down and its pilot is rescued.")
    f_sub = font(SANS, 29)
    ly = 158 + 2 * (f_head.size + 6) + 8
    for ln in wrap(d, sub, f_sub, W - 72):
        d.text((36, ly), ln, font=f_sub, fill=(52, 50, 46))
        ly += 36

    # ---- drawn scene ----
    scene_y0 = ly + 8
    scene_y1 = scene_y0 + 112
    draw_scene(d, 36, scene_y0, W - 36, scene_y1)
    d.rectangle([36, scene_y0, W - 36, scene_y1], outline=INK, width=2)

    # ---- data strip ----
    y0 = scene_y1 + 12
    y1 = y0 + 74
    d.line([(36, y0), (W - 36, y0)], fill=INK, width=2)
    d.line([(36, y1), (W - 36, y1)], fill=INK, width=2)
    stats = [
        ("BITCOIN $43,300", "−66% from Oct peak of $126,210"),
        ("ETF OUTFLOW $715.6M", "US spot bitcoin funds, Thursday"),
        ("600,000+ KILLED", "Russian troops — UK spy chief"),
    ]
    col_w = (W - 72) // 3
    for i, (big, small) in enumerate(stats):
        cx = 36 + i * col_w
        if i:
            d.line([(cx, y0 + 10), (cx, y1 - 10)], fill=LINE, width=2)
        f_big = fit_font(d, big, SANS_B, 29, col_w - 16)
        draw_center(d, y0 + 10, big, f_big, RED, cx + 8, cx + col_w - 8)
        draw_center(d, y0 + 48, small, font(SANS, 20), GREY, cx + 8, cx + col_w - 8)

    # ---- secondary stories: full-width brief rows ----
    briefs = [
        ("UNITED STATES", "FORT HOOD SHOOTER EXECUTED",
         "Nidal Hasan dies by firing squad — the first US military execution since 1961.",
         "BBC"),
        ("PAKISTAN", "8 HOSTAGES DEAD IN MINE SIEGE",
         "Militants storm the Reko Diq gold mine; all gunmen killed, eight hostages dead.",
         "DW"),
        ("CHINA", "26 KILLED IN TUNNEL FIRE",
         "Blaze in an eastern China expressway tunnel kills 26.",
         "AP"),
        ("UNITED STATES", "WALTZ NAMED PRESS SECRETARY",
         "Trump picks UN ambassador Mike Waltz for the White House podium from 1 January 2027.",
         "AP"),
        ("UKRAINE", "600,000+ RUSSIAN TROOPS KILLED",
         "UK spy chief puts Russia's war dead above 600,000 as the war grinds on.",
         "UK INTEL"),
        ("MARKETS", "BITCOIN'S FREEFALL DEEPENS",
         "Down to $43,300 amid quantum fears, forced selling and record ETF outflows.",
         "FINNHUB"),
    ]
    by = y1 + 14
    row_h = 58
    for i, (k, htxt, btxt, src) in enumerate(briefs):
        brief(d, 36, by + i * row_h, W - 72, k, htxt, btxt, src)

    # ---- footer ----
    fy = by + len(briefs) * row_h + 4
    d.line([(36, fy), (W - 36, fy)], fill=INK, width=2)
    draw_center(d, fy + 9,
                "Sources: Al Jazeera  •  BBC  •  Associated Press  •  Reuters  •  DW  •  Finnhub",
                font(SANS, 19), GREY)

    img.save(OUT, optimize=True)
    print(f"saved {OUT} {img.size}")


if __name__ == "__main__":
    main()
