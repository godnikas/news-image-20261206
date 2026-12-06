#!/usr/bin/env python3
"""Draw the 6 December 2026 front page: THE WORLD TODAY, 1024x1024 PNG.

A broadsheet front page drawn from scratch with PIL: masthead, hero story
(Fort Hood execution), three column stories (China tunnel fire, Pakistan mine
attack, Trump names Waltz), and an ALSO TODAY strip. All artwork is original
vector-style drawing; nothing is copied from a photograph.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
RED = (158, 27, 27)
NAVY = (31, 42, 68)
MUTED = (90, 83, 72)
HAIR = (120, 112, 98)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, leading, fill=INK):
    """Draw a wrapped paragraph; return y after the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def draw_flag_scene(draw, x0, y0, x1, y1):
    """Dawn over a base: gradient sky, sun, flag on a pole, guard tower."""
    # vertical gradient: deep navy dawn to amber horizon
    top = (24, 32, 66)
    mid = (84, 76, 110)
    bot = (214, 158, 92)
    h = y1 - y0
    for yy in range(h):
        t = yy / max(h - 1, 1)
        if t < 0.55:
            s = t / 0.55
            c = tuple(int(top[i] + (mid[i] - top[i]) * s) for i in range(3))
        else:
            s = (t - 0.55) / 0.45
            c = tuple(int(mid[i] + (bot[i] - mid[i]) * s) for i in range(3))
        draw.line([(x0, y0 + yy), (x1, y0 + yy)], fill=c)
    # sun disc low on the horizon
    cx, cy, r = x0 + int((x1 - x0) * 0.68), y0 + int(h * 0.62), 34
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(244, 214, 150))
    # distant hills
    draw.polygon(
        [(x0, y1), (x0, y1 - 42), (x0 + 130, y1 - 78), (x0 + 260, y1 - 40),
         (x0 + 340, y1 - 66), (x1, y1 - 30), (x1, y1)],
        fill=(52, 48, 66),
    )
    # ground band
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(28, 26, 34))
    # flag pole + waving flag
    px = x0 + 78
    draw.rectangle([px, y0 + 26, px + 5, y1 - 26], fill=(230, 228, 220))
    draw.ellipse([px - 3, y0 + 18, px + 8, y0 + 29], fill=(230, 228, 220))
    fx0, fy0 = px + 5, y0 + 28
    fw, fh = 168, 92
    # stripes
    for i in range(7):
        col = (178, 34, 52) if i % 2 == 0 else (240, 240, 235)
        draw.rectangle([fx0, fy0 + i * fh // 7, fx0 + fw, fy0 + (i + 1) * fh // 7], fill=col)
    # canton with stars
    draw.rectangle([fx0, fy0, fx0 + 68, fy0 + 50], fill=(28, 38, 84))
    for r_ in range(4):
        for c_ in range(5):
            sx = fx0 + 9 + c_ * 13
            sy = fy0 + 8 + r_ * 11
            draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(240, 240, 235))
    # guard tower silhouette, right side
    tx = x1 - 108
    draw.rectangle([tx, y0 + 96, tx + 52, y1 - 26], fill=(22, 20, 28))
    draw.polygon([(tx - 8, y0 + 96), (tx + 60, y0 + 96), (tx + 52, y0 + 74),
                  (tx, y0 + 74)], fill=(22, 20, 28))
    draw.rectangle([tx + 6, y0 + 78, tx + 46, y0 + 92], fill=(244, 214, 150))
    # fence posts along the ground
    for i in range(7):
        fx = x0 + 200 + i * 30
        draw.line([(fx, y1 - 52), (fx, y1 - 26)], fill=(22, 20, 28), width=3)
    draw.line([(x0 + 195, y1 - 46), (x1 - 120, y1 - 46)], fill=(22, 20, 28), width=2)


def draw_tunnel_icon(draw, x0, y0, x1, y1):
    """Expressway tunnel with a lorry fire: dark arch, orange flames."""
    draw.rectangle([x0, y0, x1, y1], fill=(38, 36, 44))
    # tunnel mouth
    draw.pieslice([x0 + 18, y0 + 6, x1 - 18, y1 + 40], 180, 360, fill=(12, 11, 16))
    # road
    draw.polygon([(x0 + 52, y1), (x0 + 108, y0 + 46), (x1 - 108, y0 + 46),
                  (x1 - 52, y1)], fill=(70, 68, 76))
    draw.line([(x0 + (x1 - x0) // 2, y0 + 48), (x0 + (x1 - x0) // 2, y1 - 4)],
              fill=(240, 200, 90), width=3)
    # flames
    cx = x0 + (x1 - x0) // 2
    for (dx, hh, col) in [(-26, 46, (230, 110, 30)), (0, 62, (245, 160, 40)),
                          (26, 44, (230, 110, 30))]:
        draw.polygon([(cx + dx - 14, y0 + 58), (cx + dx, y0 + 58 - hh),
                      (cx + dx + 14, y0 + 58)], fill=col)
    # smoke
    for (sx, sy, r) in [(cx - 52, y0 + 16, 10), (cx - 34, y0 + 8, 12),
                        (cx + 40, y0 + 12, 11)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 146, 140))


def draw_mine_icon(draw, x0, y0, x1, y1):
    """Desert mountains and a mine headframe."""
    draw.rectangle([x0, y0, x1, y1], fill=(233, 214, 178))
    draw.ellipse([x1 - 52, y0 + 8, x1 - 16, y0 + 44], fill=(244, 214, 150))
    # mountains
    draw.polygon([(x0, y1), (x0 + 70, y0 + 22), (x0 + 150, y1)], fill=(150, 110, 70))
    draw.polygon([(x0 + 110, y1), (x0 + 200, y0 + 34), (x1, y1)], fill=(120, 84, 52))
    draw.polygon([(x0 + 62, y0 + 30), (x0 + 70, y0 + 22), (x0 + 78, y0 + 30)],
                 fill=(246, 241, 231))
    # headframe (A-frame + wheel)
    hx = x0 + 210
    draw.line([(hx, y1), (hx - 26, y0 + 26)], fill=(40, 34, 28), width=5)
    draw.line([(hx, y1), (hx + 26, y0 + 26)], fill=(40, 34, 28), width=5)
    draw.line([(hx - 18, y0 + 52), (hx + 18, y0 + 52)], fill=(40, 34, 28), width=4)
    draw.ellipse([hx - 12, y0 + 14, hx + 12, y0 + 38], fill=(40, 34, 28))
    draw.line([(hx, y0 + 26), (hx, y1)], fill=(40, 34, 28), width=3)
    # ground
    draw.rectangle([x0, y1 - 10, x1, y1], fill=(96, 68, 44))


def draw_podium_icon(draw, x0, y0, x1, y1):
    """White House silhouette on a blue ground."""
    draw.rectangle([x0, y0, x1, y1], fill=(31, 42, 68))
    cx = x0 + (x1 - x0) // 2
    # main block + wings
    draw.rectangle([cx - 92, y0 + 46, cx + 92, y1 - 12], fill=(240, 238, 230))
    draw.rectangle([cx - 130, y0 + 58, cx - 92, y1 - 12], fill=(220, 218, 210))
    draw.rectangle([cx + 92, y0 + 58, cx + 130, y1 - 12], fill=(220, 218, 210))
    # dome
    draw.pieslice([cx - 34, y0 + 8, cx + 34, y0 + 58], 180, 360, fill=(240, 238, 230))
    draw.rectangle([cx - 3, y0 + 2, cx + 3, y0 + 12], fill=(240, 238, 230))
    # columns
    for dx in (-64, -32, 0, 32, 64):
        draw.rectangle([cx + dx - 6, y0 + 58, cx + dx + 6, y1 - 12],
                       fill=(200, 198, 190))
    # windows
    for dx in (-80, -48, 48, 80):
        draw.rectangle([cx + dx - 7, y0 + 64, cx + dx + 7, y0 + 80],
                       fill=(31, 42, 68))
    # flag on top
    draw.rectangle([cx - 1, y0 - 2, cx + 1, y0 + 8], fill=(240, 238, 230))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    X1 = W - M

    # ---- outer frame ----
    d.rectangle([M - 6, M - 6, X1 + 6, H - M + 6], outline=INK, width=3)
    d.rectangle([M, M, X1, H - M], outline=INK, width=1)

    # ---- masthead ----
    y = 40
    d.text((W // 2, y), "THE WORLD TODAY", font=font(SERIF_B, 72),
           fill=INK, anchor="ma")
    y = 122
    rule(d, M + 8, X1 - 8, y, 3)
    rule(d, M + 8, X1 - 8, y + 5, 1)
    y = 140
    f_date = font(SANS_B, 20)
    d.text((M + 8, y), "SUNDAY, 6 DECEMBER 2026", font=f_date, fill=INK)
    d.text((W // 2, y), "ONE DAY  •  ONE PAGE", font=font(SANS, 17),
           fill=MUTED, anchor="ma")
    d.text((X1 - 8, y), "No. 341  •  FREE", font=f_date, fill=INK, anchor="ra")
    y = 170
    rule(d, M + 8, X1 - 8, y, 1, HAIR)

    # ---- hero ----
    hx0, hx1 = M + 8, M + 8 + 540
    ax0, ax1 = M + 8 + 564, X1 - 8
    y = 182
    d.text((hx0, y), "UNITED STATES  —  FORT HOOD, TEXAS", font=font(SANS_B, 19),
           fill=RED)
    y = 210
    y = para(d, (hx0, y), "FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
             font(SERIF_B, 44), hx1 - hx0, 49)
    y += 8
    y = para(d, (hx0, y),
             "Nidal Hasan, who killed 13 in the 2009 rampage, was put to "
             "death on Saturday — the first U.S. military execution since 1961.",
             font(SERIF_I, 21), hx1 - hx0, 27)
    y += 8
    y = para(d, (hx0, y),
             "The sentence was carried out by firing squad at Fort Hood, the "
             "same base where Hasan opened fire 17 years ago. Last-minute "
             "appeals were rejected.",
             font(SERIF, 19), hx1 - hx0, 24)

    # hero art, right
    ay0, ay1 = 182, 440
    draw_flag_scene(d, ax0, ay0, ax1, ay1)
    d.rectangle([ax0, ay0, ax1, ay1], outline=INK, width=2)
    cy = ay1 + 10
    cy = para(d, (ax0, cy),
              "Dawn over Fort Hood, Texas. The firing-squad execution was the "
              "U.S. military's first in 65 years. (Illustration)",
              font(SERIF_I, 16), ax1 - ax0, 21, fill=MUTED)

    # ---- divider before columns ----
    y = 558
    rule(d, M + 8, X1 - 8, y, 3)
    rule(d, M + 8, X1 - 8, y + 5, 1)

    # ---- three columns ----
    cols = [
        ("CHINA  —  FUJIAN", "TUNNEL FIRE KILLS 26 IN CHINA",
         "A lorry caught fire in the Jikeng tunnel on the Shenyang–Haikou "
         "expressway late Friday; 26 people died, state media said.",
         draw_tunnel_icon),
        ("PAKISTAN  —  BALOCHISTAN", "EIGHT HOSTAGES KILLED IN MINE ATTACK",
         "Militants stormed Barrick's Reko Diq camp and seized workers as "
         "hostages. Eight were killed; all seven gunmen died.",
         draw_mine_icon),
        ("WASHINGTON", "TRUMP PICKS WALTZ AS PRESS SECRETARY",
         "President Donald Trump named UN Ambassador Mike Waltz as press "
         "secretary. Waltz takes the podium on 1 January.",
         draw_podium_icon),
    ]
    col_w = 300
    gap = 24
    cx = M + 8
    top = 576
    for kicker, head, body, icon_fn in cols:
        icon_fn(d, cx, top, cx + col_w, top + 72)
        d.rectangle([cx, top, cx + col_w, top + 72], outline=INK, width=1)
        yy = top + 80
        d.text((cx, yy), kicker, font=font(SANS_B, 16), fill=RED)
        yy += 24
        yy = para(d, (cx, yy), head, font(SERIF_B, 26), col_w, 31)
        yy += 4
        para(d, (cx, yy), body, font(SERIF, 17), col_w, 22)
        cx += col_w + gap

    # ---- also today strip ----
    y = 878
    rule(d, M + 8, X1 - 8, y, 3)
    y += 8
    d.text((M + 8, y), "ALSO TODAY", font=font(SANS_B, 19), fill=RED)
    d.text((X1 - 8, y), "6 DECEMBER 2026", font=font(SANS_B, 19), fill=INK,
           anchor="ra")
    y += 30
    items = [
        ("MI6 CHIEF:", "600,000 Russian troops killed in Ukraine."),
        ("THE GULF:", "U.S. F-16 crashes near Hormuz; pilot rescued."),
        ("GAZA:", "Rain floods Gaza tent camps; cold feared."),
        ("THE COURTS:", "Bolton jailed six months over classified material."),
    ]
    iw = 222
    ix = M + 8
    for lead, text in items:
        yy = para(d, (ix, y), lead, font(SANS_B, 16), iw, 18, fill=INK)
        para(d, (ix, yy), text, font(SERIF, 16), iw, 19)
        ix += iw + 14

    # ---- footer ----
    d.text((W // 2, 980),
           "THE WORLD TODAY  •  Sunday 6 December 2026  •  Every story as reported on 6 December 2026  •  Pictures are drawings, not photographs",
           font=font(SANS, 13), fill=MUTED, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
