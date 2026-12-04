#!/usr/bin/env python3
"""Draw the 1024x1024 front page for news-image-20261204 from stories.json.

Layout: navy masthead, lead story + skyline, 2x2 grid, footer. No
timestamps, no randomness, fixed fonts and fixed JPEG quality, so two runs
write identical bytes. Writes entry.png next to this file.
"""

import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

NAVY = (26, 42, 74)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
PAPER = (246, 241, 229)
INK = (30, 30, 30)
GRAY = (96, 96, 96)
RULE = (200, 190, 170)
SKY = (207, 224, 238)

W, H = 1024, 1024


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif-Italic.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, width, max_lines):
    """Wrap text and clip to max_lines, adding an ellipsis when clipped."""
    lines = wrap(draw, text, fnt, width)
    if len(lines) <= max_lines:
        return lines
    clipped = lines[:max_lines]
    last = clipped[-1]
    while last and draw.textlength(last + " …", font=fnt) > width:
        last = last[:-1]
    clipped[-1] = last + " …"
    return clipped


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def skyline(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    draw.ellipse([x1 - 78, y0 + 14, x1 - 26, y0 + 66], fill=GOLD)
    base = y1
    heights = [0.42, 0.62, 0.50, 0.78, 0.58, 0.70, 0.46, 0.66]
    n = len(heights)
    bw = (x1 - x0) / n
    for i, frac in enumerate(heights):
        bx0 = x0 + i * bw + 3
        bx1 = x0 + (i + 1) * bw - 3
        top = base - (y1 - y0) * frac
        draw.rectangle([bx0, top, bx1, base], fill=NAVY)
    draw.rectangle([x0, y1 - 14, x1, y1], fill=(120, 130, 150))


def main():
    with open(os.path.join(HERE, "stories.json"), encoding="utf-8") as f:
        data = json.load(f)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([12, 12, W - 12, H - 12], outline=NAVY, width=3)

    # Masthead.
    d.rectangle([12, 12, W - 12, 158], fill=NAVY)
    title = data["masthead"]
    tf = SERIF_B(62)
    d.text(((W - d.textlength(title, font=tf)) / 2, 26), title,
           font=tf, fill=(255, 255, 255))
    d.line([W / 2 - 190, 104, W / 2 + 190, 104], fill=GOLD, width=2)
    dateline = " ".join(data["dateline"])
    df = SANS_B(19)
    d.text(((W - d.textlength(dateline, font=df)) / 2, 116), dateline,
           font=df, fill=GOLD)
    d.rectangle([12, 158, W - 12, 162], fill=RED)

    # Lead story (left) + skyline (right).
    lead = data["lead"]
    lx, lw = 36, 584
    kf = SANS_B(16)
    d.text((lx, 178), lead["kicker"], font=kf, fill=RED)
    hf = SERIF_B(40)
    lines = fit_lines(d, lead["headline"], hf, lw, 3)
    y = draw_lines(d, lines, lx, 204, hf, INK, 48)
    sf = SANS(17)
    slines = fit_lines(d, lead["summary"], sf, lw, 4)
    y = draw_lines(d, slines, lx, y + 8, sf, INK, 23)
    srcf = SERIF_I(14)
    d.text((lx, 424), "Source: " + lead["source"], font=srcf, fill=GRAY)

    skyline(d, 640, 176, 988, 392)
    capf = SERIF_I(13)
    d.text((640, 400), "The world today — 4 December 2026",
           font=capf, fill=GRAY)

    # Divider above the grid.
    d.line([36, 456, 988, 456], fill=RULE, width=2)

    # 2x2 grid.
    grid = data["grid"]
    cells = [(36, 472), (524, 472), (36, 710), (524, 710)]
    for i, story in enumerate(grid):
        cx, cy = cells[i]
        cw = 464
        # Number circle.
        d.ellipse([cx, cy, cx + 30, cy + 30], fill=NAVY)
        nf = SANS_B(16)
        num = str(i + 2)
        d.text((cx + 15 - d.textlength(num, font=nf) / 2, cy + 5),
               num, font=nf, fill=(255, 255, 255))
        d.text((cx + 40, cy + 5), story["kicker"], font=SANS_B(15), fill=RED)
        ghf = SERIF_B(25)
        glines = fit_lines(d, story["headline"], ghf, cw, 2)
        y = draw_lines(d, glines, cx, cy + 40, ghf, INK, 31)
        gsf = SANS(15)
        gslines = fit_lines(d, story["summary"], gsf, cw, 4)
        y = draw_lines(d, gslines, cx, y + 6, gsf, INK, 20)
        d.text((cx, cy + 196), "Source: " + story["source"],
               font=SERIF_I(13), fill=GRAY)

    # Grid dividers.
    d.line([512, 472, 512, 946], fill=RULE, width=1)
    d.line([36, 698, 988, 698], fill=RULE, width=1)

    # Footer.
    ff = SANS(13)
    foot = data["footer"]
    d.text(((W - d.textlength(foot, font=ff)) / 2, 966), foot,
           font=ff, fill=GRAY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="JPEG", quality=88)
    size = os.path.getsize(out)
    print(f"wrote {out} {size} bytes")


if __name__ == "__main__":
    main()
