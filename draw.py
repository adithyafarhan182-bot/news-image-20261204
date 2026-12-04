#!/usr/bin/env python3
"""Draw the entry image: a one-page newspaper front page summing up the
world news of Friday, 4 December 2026.

Built with Pillow in the author's session; the submitted program (main.py)
only copies the finished PNG, so the graded run needs no fonts and no
network and always writes identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952 usable width

PAPER = (247, 242, 231)
INK = (22, 21, 19)
RED = (158, 27, 27)
GREY = (110, 104, 92)
RULE = (190, 180, 160)
BAND = (22, 21, 19)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def centred(draw, cx, y, s, fnt, fill=INK):
    draw.text((cx, y), s, font=fnt, fill=fill, anchor="ma")


def hline(draw, x0, x1, y, fill=RULE, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def vline(draw, x, y0, y1, fill=RULE, width=1):
    draw.line([(x, y0), (x, y1)], fill=fill, width=width)


def draw_wrapped(draw, x, y, lines, fnt, leading, fill=INK):
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- kicker + masthead -------------------------------------------
    centred(d, W // 2, 26, "ONE DAY  •  ONE PAGE  •  THE WORLD",
            font(SANS_B, 19), fill=GREY)
    centred(d, W // 2, 48, "THE WORLD", font(SERIF_B, 118))
    hline(d, MARGIN, W - MARGIN, 178, fill=INK, width=3)
    hline(d, MARGIN, W - MARGIN, 184, fill=INK, width=1)

    # ---- dateline band: the date, big and unmistakable ---------------
    d.rectangle([MARGIN, 196, W - MARGIN, 252], fill=BAND)
    centred(d, W // 2, 206, "FRIDAY, 4 DECEMBER 2026",
            font(SERIF_B, 42), fill=(247, 242, 231))

    # ---- lead story: Venezuela ---------------------------------------
    y = 272
    text(d, MARGIN, y, "VENEZUELA  —  CARACAS", font(SANS_B, 24), fill=RED)
    y = 302
    for line in ["González comes home",
                 "after two years in exile"]:
        text(d, MARGIN, y, line, font(SERIF_B, 52))
        y += 60
    deck = ("Opposition leader Edmundo González is greeted by crowds in "
            "Caracas alongside María Corina Machado — and calls for "
            "“elections now”.")
    y = draw_wrapped(d, MARGIN, y + 6,
                     wrap(d, deck, font(SANS, 25), CW),
                     font(SANS, 25), 32, fill=(52, 50, 46))
    hline(d, MARGIN, W - MARGIN, 486, fill=INK, width=2)

    # ---- four-card grid ----------------------------------------------
    cards = [
        ("RUSSIA  •  BRITAIN  •  FRANCE",
         "Kremlin reads out a fake transcript",
         "Paris and London say the Burnham–Macron call never happened."),
        ("UKRAINE",
         "Strikes on Kyiv kill eight",
         "A drone damages Germany’s embassy; Berlin pledges "
         "IRIS-T missiles."),
        ("UNITED STATES  •  CHIPS",
         "Nvidia chief testifies on smuggling",
         "Jensen Huang faces the US Senate over chips reaching China; "
         "Trump defends him."),
        ("GAZA",
         "500 troops planned for Gaza",
         "An international force of about 500 is planned to deploy "
         "within 60 days."),
    ]
    col_w = (CW - 20) // 2
    row_h, row_gap = 144, 12
    top = 500
    for i, (kick, head, body) in enumerate(cards):
        cx = MARGIN + (i % 2) * (col_w + 20)
        cy = top + (i // 2) * (row_h + row_gap)
        text(d, cx, cy, kick, font(SANS_B, 20), fill=RED)
        hy = draw_wrapped(d, cx, cy + 26,
                          wrap(d, head, font(SERIF_B, 30), col_w),
                          font(SERIF_B, 30), 36)
        draw_wrapped(d, cx, hy + 4,
                     wrap(d, body, font(SANS, 22), col_w),
                     font(SANS, 22), 27, fill=(52, 50, 46))
    vline(d, MARGIN + col_w + 10, top, top + 2 * row_h + row_gap,
          fill=RULE, width=1)
    hline(d, MARGIN, W - MARGIN, top + row_h + row_gap // 2,
          fill=RULE, width=1)

    # ---- bottom band: Houthi + markets -------------------------------
    y = 806
    hline(d, MARGIN, W - MARGIN, y, fill=INK, width=2)
    y += 12
    for j, (kick, body) in enumerate([
            ("HOUTHI  •  SAUDI ARABIA",
             "Houthi strike on Saudi base kills Syrian navy commander, "
             "three officers."),
            ("MARKETS",
             "Bitcoin suffers its sharpest one-day sell-off in four years."),
    ]):
        cx = MARGIN + j * (col_w + 20)
        text(d, cx, y, kick, font(SANS_B, 20), fill=RED)
        draw_wrapped(d, cx, y + 26,
                     wrap(d, body, font(SANS, 22), col_w),
                     font(SANS, 22), 27, fill=(52, 50, 46))
    vline(d, MARGIN + col_w + 10, y, y + 78, fill=RULE, width=1)

    # ---- IN BRIEF ------------------------------------------------------
    y = 906
    hline(d, MARGIN, W - MARGIN, y, fill=INK, width=2)
    y += 10
    text(d, MARGIN, y, "IN BRIEF", font(SANS_B, 20), fill=INK)
    text(d, W - MARGIN, y + 2,
         "All stories first reported 3–4 December 2026.",
         font(SANS, 16), fill=GREY, anchor="ra")
    brief = [
        ("SERBIA", "Vučić’s party to boycott the 27 Dec presidential vote."),
        ("EU", "Solidarity pool: 30,000 relocations or €600m for 2027."),
        ("MYANMAR", "Airstrike kills 23 civilians."),
        ("SAROV", "Fire at nuclear centre kills five; radiation normal."),
        ("SPACE", "Gaia maps the Milky Way in its finest detail yet."),
        ("SPORT", "Tiger Woods returns at the Hero World Challenge."),
    ]
    bw = (CW - 40) // 3
    for i, (kick, body) in enumerate(brief):
        bx = MARGIN + (i % 3) * (bw + 20)
        by = y + 24 + (i // 3) * 38
        line = kick + " — " + body
        lines = wrap(d, line, font(SANS, 18), bw)
        draw_wrapped(d, bx, by, lines[:2], font(SANS, 18), 19,
                     fill=(52, 50, 46))

    img.save("entry.png", "PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
