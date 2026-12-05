#!/usr/bin/env python3
"""Render THE SATURDAY GLOBE — a one-page newspaper summing up world news
of Saturday 5 December 2026. Draws entry.png (1024x1024, under 1 MiB)
with PIL.

Page plan, top to bottom:
  masthead (title, date, schematic world map with per-region story counts)
  hero: the Fujian tunnel fire, with a drawn tunnel-and-flames illustration
  feature row: Hormuz F-16 / Ukraine strikes / US jobs slide / Reko Diq hostages
  grid: 5 columns x 5 rows of short stories from every continent
  "also today" ticker strip + sources footer
All 30 stories were checked against live news sources on 5 Dec 2026.
"""
import os
import random

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(BASE, "entry.png")

PAGE_W, PAGE_H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
GREY = (74, 74, 74)
RED = (163, 22, 33)
NIGHT = (26, 30, 48)
GOLD = (214, 178, 44)
SKY = (29, 78, 158)
TEAL = (14, 110, 110)
OCHRE = (140, 90, 0)
WINE = (176, 58, 46)
LEAF = (31, 120, 60)
CARD = (255, 253, 247)
CARD_EDGE = (205, 198, 180)


def load_font(fname, size):
    """Bundled font first, then system paths, then PIL's built-in font."""
    paths = [
        os.path.join(BASE, "fonts", fname),
        os.path.join("/usr/share/fonts/truetype/liberation", fname),
        os.path.join("/usr/share/fonts/truetype/dejavu", fname),
    ]
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def serif_b(size):
    return load_font("LiberationSerif-Bold.ttf", size)


def serif(size):
    return load_font("LiberationSerif-Regular.ttf", size)


def sans_b(size):
    return load_font("LiberationSans-Bold.ttf", size)


def sans(size):
    return load_font("LiberationSans-Regular.ttf", size)


REGION_COLOUR = {
    "EUROPE": SKY,
    "MIDDLE EAST": OCHRE,
    "ASIA": WINE,
    "AMERICAS": TEAL,
    "AFRICA": (120, 72, 20),
    "OCEANIA": (90, 60, 140),
    "TECH": (60, 60, 60),
    "MARKETS": (40, 90, 40),
    "SCIENCE": (100, 40, 110),
    "BUSINESS": (40, 90, 40),
    "SPORT": (150, 40, 90),
}


def text_wrap(draw, text, fnt, max_w):
    """Greedy word wrap: lines of `text` that fit inside `max_w` pixels."""
    out, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def draw_wrapped(draw, x, y, lines, fnt, fill, step):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


# ------------------------------------------------------------------ stories
LEAD = {
    "tag": "CHINA  \u00b7  ASIA  \u2014  LEAD STORY",
    "head": "TUNNEL FIRE KILLS 26 IN FUJIAN",
    "body": ("A truck caught fire inside a highway tunnel in Fujian province "
             "on Friday evening, killing at least 26 people in one of "
             "China's deadliest road disasters this year."),
    "fact": "26 killed in Fujian tunnel  \u00b7  Truck fire late Friday  \u00b7  Rescue teams still at the scene",
}

FEATURES = [
    ("MIDDLE EAST", "US F-16 goes down near Hormuz; pilot rescued",
     "A US fighter jet crashed near Hormuz on Friday; a drone boat pulled "
     "its pilot from the sea."),
    ("EUROPE", "Russian strikes kill four across Ukraine",
     "Missiles hit Kyiv and the Kaniv dam town on Saturday; 25 cruise "
     "missiles were downed, Zelenskiy says."),
    ("AMERICAS  \u00b7  MARKETS", "US jobs fall; stocks slide on AI fears",
     "Employers cut 6,000 jobs in November; the S&P 500 fell 1.47% and the "
     "Nasdaq 2.37% on AI worries."),
    ("ASIA", "Militants seize 30 hostages at Pakistan mine",
     "Baloch separatists took about 30 workers hostage at the Reko Diq "
     "mine, two of them Australian."),
]

GRID = [
    ("EUROPE", "EU frees \u20ac1.79bn for Ukraine air defence",
     "Brussels releases funds for SAMP/T air defence for Kyiv."),
    ("EUROPE", "Russia builds up sites near Finland",
     "Moscow expands military sites near the Finnish border, reports say."),
    ("EUROPE", "Paris, London: Kremlin call tape is fake",
     "France and the UK call the \u2018leaders' call\u2019 a fake."),
    ("EUROPE", "Meloni rallies Rome's right at Atreju",
     "Italy's PM keynotes at Circus Maximus with Le Pen, Abascal."),
    ("EUROPE", "16 sides chase last World Cup places",
     "Play-offs settle Europe's last direct Brazil 2027 berths."),
    ("MIDDLE EAST", "Floods swamp Gaza tent camps",
     "Heavy rain damages over 2,800 shelters; meningitis cases rise."),
    ("MIDDLE EAST", "Doha Forum opens on \u2018Global Trust\u2019",
     "Guterres, World Bank chief Banga and Gulf leaders open two days of talks."),
    ("MIDDLE EAST", "Saudi-led force stops Riyadh missile",
     "Coalition says it stopped a missile aimed at the capital."),
    ("AMERICAS", "Bolton gets six months in prison",
     "Ex-NSA chief jailed over classified papers; fined $2.25m."),
    ("AMERICAS", "Fort Hood execution set for Saturday",
     "Hasan faces a firing squad at 1 p.m. CST, the first since 1961."),
    ("AMERICAS", "Leaflet plane flies over Havana",
     "Cuba condemns a flight dropping leaflets calling for elections."),
    ("AMERICAS", "Gonz\u00e1lez, Machado rally in Venezuela",
     "Back from exile, Gonz\u00e1lez joins Machado at the Coromoto rally."),
    ("AMERICAS", "Bolivia fuel strike hits day six",
     "Transport unions keep highway blockades after talks break down."),
    ("EUROPE", "Blast kills five at Russian nuclear site",
     "An explosion at the Sarov weapons research centre kills five people."),
    ("ASIA", "Three get life for Abby Choi murder",
     "A Hong Kong court jails three relatives of the victim's ex-husband for life."),
    ("ASIA", "SpiceJet grounds flights for six days",
     "Cash-strapped carrier suspends schedules 5\u201310 December."),
    ("ASIA", "Japan scrambles jets over Senkakus",
     "Tokyo scrambles jets as a Russian helicopter nears the islands."),
    ("ASIA", "Papua unrest toll reaches 62",
     "At least 62 died in Papua riots, police say, most civilians."),
    ("TECH", "Nvidia delays filing amid Huang probe",
     "Board investigates the CEO over export controls."),
    ("TECH", "Google, Mozilla drop P-256 crypto",
     "Browsers drop the standard after an NSA advisory on AI flaws."),
    ("AFRICA", "Gambia votes; Barrow seeks third term",
     "Over 1.1 million voters choose among seven candidates."),
    ("AFRICA", "23 migrants die off Tunisia",
     "At least 23 dead, four of them children, after a boat sinks."),
    ("AFRICA", "Gales, hail batter KwaZulu-Natal",
     "Storms fell trees and rip roofs along South Africa's coast."),
    ("OCEANIA", "Sydney swelters at 40\u00b0C",
     "Total fire bans grip Sydney and the Blue Mountains in the heat."),
    ("SCIENCE", "SpaceX targets Falcon 9 launch",
     "Falcon 9 aims to fly the NROL-132 mission from Vandenberg on Saturday."),
]

TICKER = ("ALSO TODAY  \u2014  Brent $91.63  \u00b7  Antonelli takes F1 title at Abu Dhabi qualifying  \u00b7  "
          "Chelsea host Liverpool at 12:30 GMT  \u00b7  World Soil Day targets compaction  \u00b7  "
          "First full day of Hanukkah  \u00b7  Thailand honours late King Bhumibol on National Day  \u00b7  "
          "Modi & Shah lead police summit at Tirupati")

FOOTER = ("Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 Euronews \u00b7 AllAfrica \u00b7 Gulf Times \u00b7 "
          "The Kyiv Independent \u2014 every story dated Saturday 5 December 2026")


# ------------------------------------------------------------------ drawing
def draw_world_panel(draw, x0, y0, x1, y1):
    """Schematic world map with story counts per region."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 234, 240), outline=CARD_EDGE)
    draw.text((x0 + 10, y0 + 6), "SIX CONTINENTS \u2014 30 STORIES",
              font=sans_b(11), fill=INK)
    blobs = [
        ("N. AMERICA", 4, TEAL, [(16, 8), (52, 2), (86, 6), (90, 22), (58, 30), (28, 26)]),
        ("S. AMERICA", 2, TEAL, [(64, 34), (90, 32), (94, 54), (76, 64), (62, 48)]),
        ("EUROPE", 7, SKY, [(136, 4), (164, 0), (172, 12), (150, 20), (134, 14)]),
        ("AFRICA", 3, (120, 72, 20), [(136, 26), (168, 24), (178, 40), (164, 58), (144, 52), (134, 36)]),
        ("ASIA", 6, WINE, [(178, 2), (244, 0), (266, 14), (252, 28), (210, 30), (182, 20)]),
        ("OCEANIA", 1, (90, 60, 140), [(246, 40), (272, 38), (278, 50), (254, 54)]),
    ]
    ox, oy = x0 + 8, y0 + 22
    for label, count, colour, poly in blobs:
        pts = [(ox + px, oy + py) for px, py in poly]
        draw.polygon(pts, fill=colour)
        cx = sum(p[0] for p in pts) // len(pts)
        cy = sum(p[1] for p in pts) // len(pts)
        if count:
            draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 255, 255),
                         outline=INK)
            t = str(count)
            tw = draw.textlength(t, font=sans_b(11))
            draw.text((cx - tw / 2, cy - 8), t, font=sans_b(11), fill=INK)
    draw.text((x0 + 8, y0 + 90),
              "N. AMERICA 4  \u00b7  EUROPE 7  \u00b7  MIDEAST 4  \u00b7  ASIA 6  \u00b7  AFRICA 3  \u00b7  OCEANIA 1",
              font=sans(8), fill=GREY)


def draw_tunnel_art(draw, x0, y0, x1, y1):
    """Night tunnel mouth: dark bore, flames, smoke, emergency lights."""
    draw.rectangle([x0, y0, x1, y1], fill=NIGHT)
    rng = random.Random(5122026)
    # stars / dust (right side only, clear of the caption at top-left)
    for _ in range(30):
        sx = rng.randint(x0 + 200, x1 - 4)
        sy = rng.randint(y0 + 4, y0 + 40)
        r = rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(200, 206, 224))
    # hillside above the tunnel mouth
    draw.polygon([(x0, y0 + 66), (x0 + 90, y0 + 18), (x1 - 70, y0 + 22),
                  (x1, y0 + 70), (x1, y1), (x0, y1)], fill=(18, 22, 38))
    # tunnel mouth: arched opening
    mx0, mx1 = x0 + 52, x1 - 52
    my0, my1 = y0 + 52, y1 - 30
    draw.rounded_rectangle([mx0, my0, mx1, my1], radius=42,
                           fill=(8, 8, 12), outline=(120, 118, 110), width=6)
    # flames licking out of the bore
    flame_cols = [(255, 120, 20), (255, 170, 40), (255, 210, 80)]
    for i in range(9):
        fx = mx0 + 14 + i * ((mx1 - mx0 - 28) // 8)
        fh = rng.randint(26, 58)
        col = flame_cols[i % 3]
        draw.polygon([(fx - 12, my1), (fx - 4, my1 - fh),
                      (fx + 2, my1 - fh - 12), (fx + 8, my1 - fh),
                      (fx + 14, my1)], fill=col)
    # glow at the base of the fire
    draw.ellipse([mx0 + 6, my1 - 22, mx1 - 6, my1 + 4], fill=(255, 140, 30))
    # smoke curls above the mouth
    for i, (sx, sy, sr) in enumerate([(mx0 + 30, my0 + 26, 10),
                                      (mx0 + 78, my0 + 18, 12),
                                      (mx0 + 126, my0 + 28, 9)]):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(70, 72, 84))
    # road leading out, with lane dashes
    draw.polygon([(mx0 - 30, my1), (mx1 + 30, my1),
                  (x1 - 8, y1 - 4), (x0 + 8, y1 - 4)], fill=(40, 40, 46))
    for i in range(4):
        lx = mx0 + 20 + i * 34
        draw.line([lx, my1 + 6, lx + 12, y1 - 8], fill=(230, 220, 120), width=3)
    # emergency lights on the roadside
    for cx, col in [(x0 + 22, (255, 60, 60)), (x1 - 22, (70, 140, 255))]:
        draw.ellipse([cx - 7, y1 - 22, cx + 7, y1 - 8], fill=col)
    draw.text((x0 + 12, y0 + 8), "FUJIAN  \u00b7  FRIDAY NIGHT",
              font=sans_b(10), fill=(200, 208, 224))
    draw.text((x0 + 12, y0 + 24), "AT LEAST 26 KILLED",
              font=sans_b(11), fill=GOLD)


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    M = 20
    CW = PAGE_W - 2 * M  # 984 content width

    # ---- masthead ----
    y = 14
    d.text((M, y), "THE SATURDAY GLOBE", font=serif_b(56), fill=INK)
    d.text((M, y + 64), "SATURDAY, 5 DECEMBER 2026", font=sans_b(17), fill=RED)
    d.text((M + 282, y + 65), "30 STORIES  \u00b7  SIX CONTINENTS  \u00b7  ONE DAY, ONE PAGE",
           font=sans(14), fill=GREY)
    draw_world_panel(d, M + 668, y - 2, M + CW, y + 106)
    d.line([M, y + 108, M + CW, y + 108], fill=RED, width=3)
    d.line([M, y + 113, M + CW, y + 113], fill=INK, width=1)

    # ---- hero ----
    hy0, hy1 = 140, 308
    d.rectangle([M, hy0, M + CW, hy1], fill=CARD, outline=CARD_EDGE)
    hx = M + 16
    d.text((hx, hy0 + 10), LEAD["tag"], font=sans_b(12), fill=RED)
    head_lines = text_wrap(d, LEAD["head"], serif_b(32), 606)
    yy = draw_wrapped(d, hx, hy0 + 28, head_lines, serif_b(32), INK, 35)
    body_lines = text_wrap(d, LEAD["body"], sans(15), 606)
    yy = draw_wrapped(d, hx, yy + 4, body_lines, sans(15), INK, 19)
    d.line([hx, yy + 4, hx + 606, yy + 4], fill=CARD_EDGE, width=1)
    d.text((hx, yy + 9), LEAD["fact"], font=sans_b(12), fill=GREY)
    draw_tunnel_art(d, M + CW - 330, hy0, M + CW, hy1)

    # ---- feature row ----
    fy0, fy1 = 320, 452
    fw = (CW - 3 * 10) // 4
    for i, (tag, head, body) in enumerate(FEATURES):
        x0 = M + i * (fw + 10)
        d.rectangle([x0, fy0, x0 + fw, fy1], fill=CARD, outline=CARD_EDGE)
        d.rectangle([x0, fy0, x0 + fw, fy0 + 4], fill=RED)
        tx = x0 + 12
        d.text((tx, fy0 + 12), tag, font=sans_b(11),
               fill=REGION_COLOUR.get(tag.split("  ")[0], INK))
        hl = text_wrap(d, head, serif_b(19), fw - 24)
        yy = draw_wrapped(d, tx, fy0 + 32, hl[:2], serif_b(19), INK, 22)
        bl = text_wrap(d, body, sans(12), fw - 24)
        draw_wrapped(d, tx, yy + 3, bl[:4], sans(12), GREY, 15)

    # ---- grid 5 x 5 ----
    gy0 = 464
    gw = (CW - 4 * 8) // 5
    gh = 82
    for i, (tag, head, body) in enumerate(GRID):
        r, c = divmod(i, 5)
        x0 = M + c * (gw + 8)
        y0 = gy0 + r * (gh + 8)
        d.rectangle([x0, y0, x0 + gw, y0 + gh], fill=CARD, outline=CARD_EDGE)
        tx = x0 + 9
        d.text((tx, y0 + 6), tag, font=sans_b(9),
               fill=REGION_COLOUR.get(tag, INK))
        hl = text_wrap(d, head, sans_b(12), gw - 18)
        yy = draw_wrapped(d, tx, y0 + 20, hl[:2], sans_b(12), INK, 14)
        bl = text_wrap(d, body, sans(10), gw - 18)
        draw_wrapped(d, tx, yy + 2, bl[:2], sans(10), GREY, 12)

    # ---- ticker + footer ----
    ty0 = gy0 + 5 * gh + 4 * 8 + 12
    d.rectangle([M, ty0, M + CW, ty0 + 44], fill=(232, 226, 210),
                outline=CARD_EDGE)
    tl = text_wrap(d, TICKER, sans(12), CW - 24)
    draw_wrapped(d, M + 12, ty0 + 5, tl[:2], sans(12), INK, 16)
    d.text((M, ty0 + 54), FOOTER, font=sans(11), fill=GREY)
    d.text((M + CW - 212, ty0 + 54), "THE SATURDAY GLOBE", font=sans_b(11),
           fill=INK)

    img.save(TARGET, "PNG", optimize=True)
    print("saved", TARGET, os.path.getsize(TARGET), "bytes")


if __name__ == "__main__":
    build()
