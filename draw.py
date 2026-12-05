#!/usr/bin/env python3
"""Front page summing up world news on Saturday 5 December 2026.

Draws a 1024x1024 newspaper page with PIL and DejaVu fonts.
Everything is fixed: layout, text, colours, fonts. No clock, no
randomness, no network, so every run writes identical bytes.
Run from this directory:  python3 draw.py  ->  entry.png
"""
import math

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
MARGIN = 36
BACKGROUND = (247, 242, 232)
INK = (18, 18, 18)
BODY_GREY = (58, 56, 50)
RULE_GREY = (178, 172, 160)
RED = (176, 32, 32)
NAVY = (16, 36, 64)
TEAL = (13, 88, 84)
OCHRE = (172, 120, 22)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
LEAD_BG = (224, 235, 240)
FAINT = (96, 92, 84)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, font, max_width):
    """Split text into lines that fit max_width pixels."""
    out = []
    current = ""
    for word in text.split():
        candidate = word if not current else current + " " + word
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def centred(draw, y, text, font, colour):
    draw.text((SIZE // 2, y), text, font=font, fill=colour, anchor="ma")


def paragraph(draw, x, y, text, font, colour, max_width, leading):
    for line in fit_lines(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=colour)
        y += leading
    return y


def flame(draw, cx, cy):
    """Sixteen-point starburst for fire above the tanker."""
    points = []
    for i in range(16):
        radius = 27 if i % 2 == 0 else 11
        angle = math.pi * i / 8
        points.append((cx + radius * math.cos(angle),
                       cy + radius * math.sin(angle)))
    draw.polygon(points, fill=(232, 146, 30))


def tanker(draw, x, y):
    """Small tanker pictogram, hull plus two container stacks."""
    draw.polygon([(x - 68, y + 16), (x + 74, y + 16),
                  (x + 56, y + 42), (x - 52, y + 42)], fill=(64, 64, 64))
    draw.rectangle([x - 54, y - 8, x + 18, y + 16], fill=RED)
    draw.rectangle([x + 22, y - 8, x + 60, y + 16], fill=NAVY)
    draw.rectangle([x - 30, y - 28, x - 6, y - 8], fill=(64, 64, 64))
    flame(draw, x + 16, y - 52)


def jet(draw, x, y):
    """Simple jet silhouette flying above the tanker."""
    draw.polygon([(x - 46, y), (x + 40, y - 8), (x + 58, y),
                  (x + 40, y + 8), (x - 46, y + 4)], fill=(30, 30, 30))
    draw.polygon([(x - 6, y - 4), (x + 12, y - 26), (x + 22, y - 4)],
                 fill=(30, 30, 30))


def story_card(draw, x, y, w, h, accent, place, head_a, head_b, text):
    draw.rectangle([x, y, x + w, y + h], fill=CARD,
                   outline=RULE_GREY, width=2)
    draw.rectangle([x, y, x + w, y + 6], fill=accent)
    draw.text((x + 14, y + 15), place, font=load(SANS_BOLD, 19), fill=accent)
    draw.text((x + 14, y + 45), head_a, font=load(SANS_BOLD, 27), fill=INK)
    draw.text((x + 14, y + 77), head_b, font=load(SANS_BOLD, 27), fill=INK)
    paragraph(draw, x + 14, y + 116, text, load(SANS, 20),
              BODY_GREY, w - 28, 26)


def build():
    img = Image.new("RGB", (SIZE, SIZE), BACKGROUND)
    draw = ImageDraw.Draw(img)

    # Masthead: paper name, then the day this page sums up.
    draw.rectangle([MARGIN, 28, SIZE - MARGIN, 34], fill=RED)
    centred(draw, 44, "THE WORLD IN ONE DAY", load(SERIF, 62), INK)
    centred(draw, 122, "SATURDAY, 5 DECEMBER 2026", load(SANS_BOLD, 34), RED)
    draw.line([MARGIN, 172, SIZE - MARGIN, 172], fill=INK, width=3)
    draw.line([MARGIN, 178, SIZE - MARGIN, 178], fill=INK, width=1)

    # Lead story: the Strait of Hormuz.
    top, bottom = 192, 432
    draw.rectangle([MARGIN, top, SIZE - MARGIN, bottom], fill=LEAD_BG,
                   outline=NAVY, width=3)
    draw.rectangle([MARGIN, top, SIZE - MARGIN, top + 34], fill=NAVY)
    draw.text((MARGIN + 14, top + 4), "LEAD STORY  •  STRAIT OF HORMUZ",
              font=load(SANS_BOLD, 20), fill=WHITE)
    jet(draw, 872, 268)
    tanker(draw, 890, 352)
    draw.text((MARGIN + 14, top + 48), "F-16 DOWN AND TANKERS",
              font=load(SERIF, 46), fill=INK)
    draw.text((MARGIN + 14, top + 100), "ON FIRE AT HORMUZ",
              font=load(SERIF, 46), fill=INK)
    paragraph(draw, MARGIN + 14, top + 154,
              "A US F-16 crashes near the strait and its pilot is "
              "rescued. Iran says three tankers hit mines, a claim "
              "not verified. Two more tankers catch fire off the UAE.",
              load(SANS, 21), BODY_GREY, 790, 28)

    # Four more stories from four regions.
    grid_top, card_h, gap = 448, 208, 16
    card_w = (SIZE - 2 * MARGIN - gap) // 2
    cards = [
        ("PAKISTAN, BALOCHISTAN", RED,
         "5 KILLED, HOSTAGES", "SEIZED AT MINE",
         "Militants storm the Barrick copper-gold camp at Reko Diq; "
         "about two dozen workers, including foreigners, are held."),
        ("CHINA, FUJIAN", TEAL,
         "26 KILLED IN TUNNEL", "FIRE IN FUJIAN",
         "A truck catches fire in a highway tunnel; most victims "
         "die from smoke, state media say."),
        ("UKRAINE, KYIV", NAVY,
         "RUSSIAN STRIKES HIT", "KYIV; 4 KILLED",
         "Missiles hit the capital and nearby Kaniv; rescuers search "
         "the wreckage for survivors."),
        ("THE GAMBIA", OCHRE,
         "BARROW SEEKS THIRD", "TERM AS GAMBIA VOTES",
         "Voters drop marbles into drums in a seven-candidate race; "
         "results are expected on Sunday."),
    ]
    for i, (place, accent, head_a, head_b, text) in enumerate(cards):
        x = MARGIN + (i % 2) * (card_w + gap)
        y = grid_top + (i // 2) * (card_h + gap)
        story_card(draw, x, y, card_w, card_h, accent, place,
                   head_a, head_b, text)

    # Bottom strip: economy, climate and Gaza.
    strip_top, strip_bottom = 888, 976
    draw.rectangle([MARGIN, strip_top, SIZE - MARGIN, strip_bottom],
                   fill=NAVY)
    draw.text((MARGIN + 14, strip_top + 8), "ALSO ON 5 DECEMBER",
              font=load(SANS_BOLD, 19), fill=(255, 214, 90))
    paragraph(draw, MARGIN + 14, strip_top + 34,
              "US employers cut 6,000 jobs in November; S&P 500 falls "
              "1.47%  •  UN: this El Nino is the strongest on record  •  "
              "Floods hit Gaza tent camps",
              load(SANS_BOLD, 20), WHITE, SIZE - 2 * MARGIN - 28, 25)

    centred(draw, 986,
            "Reported Saturday 5 December 2026  •  Sources: AP, Reuters, "
            "AFP, Al Jazeera, CNN",
            load(SANS, 17), FAINT)
    return img


if __name__ == "__main__":
    build().save("entry.png", format="PNG", optimize=True)
