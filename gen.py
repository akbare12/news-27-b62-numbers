#!/usr/bin/env python3
"""Render the news-27 front page for b62 (Trio C). Build-time only; PIL here.
Run: python3 gen.py  -> writes entry.png (1024x1024, <= 1 MiB)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 222)
PAPER = (252, 248, 236)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
GOLD = (176, 141, 58)
TAN = (217, 196, 154)
INK = (28, 28, 28)
MUT = (96, 90, 78)
LINE = (120, 105, 70)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_text(d, text, f, maxw, maxlines):
    """Wrap and truncate with ellipsis so nothing overflows its box."""
    lines = wrap(d, text, f, maxw)
    if len(lines) > maxlines:
        lines = lines[:maxlines]
        while lines and d.textlength(lines[-1] + "...", font=f) > maxw:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "..."
    return lines


# --- story data: (num, region, tag, headline, deck, source, level, scene) ---
HEROES = [
    (1, "EUROPE", "UKRAINE", "155 DRONES OVER UKRAINE IN ONE NIGHT",
     "83 jet-powered Shaheds; 110 shot down, 27 sites hit, 1 killed in Zaporizhzhia. Power and rail hit in 9 regions.",
     "Kyiv Post", "C", "drones",
     "The biggest drone night of the day."),
    (2, "ASIA-PACIFIC", "NEW ZEALAND", "NEW ZEALAND HUNG AT 65-65",
     "Official count: National bloc 65, other bloc 65. Labour wins the party vote 29.88% to 28.35%; 66 needed to govern.",
     "Electoral Commission", "C", "parliament",
     "No bloc reaches 66 - Opportunity (7) decides who governs."),
    (3, "ASIA-PACIFIC", "CHINA", "CHINA STOCKS JUMP 4.2%",
     "Biggest one-day surge in two years as markets rally. Shanghai leads Asia's gains on Friday.",
     "Brief Daily", "R", "market",
     "The sharpest market move of the day."),
]

CARDS = [
    (4, "EUROPE", "EU SUMMIT", "EU SUMMIT ENDS WITH NO DEAL",
     "No deal on the 2028-2034 budget or the EUR45bn Ukraine loan after 12+ hours.",
     "AP", "C", "summit"),
    (5, "EUROPE", "UKRAINE", "ZELENSKYY: CALLING PUTIN A FRIEND IS 'LIKE BEFRIENDING HITLER'",
     "BBC interview aired Friday: Trump's word for Putin is 'strange'.",
     "BBC", "C", "quote"),
    (6, "MIDDLE EAST", "OIL", "HORMUZ TENSION LIFTS BRENT TO $97.71",
     "Tanker fears push oil up; IRGC says it drove off a US F-16 near Hengam.",
     "OpenChronicle", "R", "oil"),
    (7, "MIDDLE EAST", "SAUDI ARABIA", "HOUTHI STRIKE HITS ARAMCO REFINERY IN JAZAN",
     "Thu 26 Nov: attack kills 1 Nepalese worker and halts part of the plant.",
     "Brief Daily", "R", "blast"),
    (8, "MIDDLE EAST", "GAZA", "ISRAELI STRIKES KILL 10 IN GAZA",
     "Thu 26 Nov: 10 Palestinians killed, hospital officials say.",
     "Brief Daily", "R", "blast"),
    (9, "AMERICAS", "USA", "THANKSGIVING STORM CUTS POWER TO ~1 MILLION",
     "US East Coast outages and flight delays as the storm toll is counted.",
     "Brief Daily", "C", "storm"),
    (10, "TECH", "CHIPS", "NVIDIA BLACKWELL CHIPS FOUND IN CHINA",
     "Top Blackwell chips turn up at a firm under US investigation.",
     "Brief Daily", "R", "chip"),
    (11, "AFRICA", "CONGO", "EBOLA IN CONGO PASSES 12,000 CASES",
     "5,904 deaths recorded as the outbreak crosses a grim milestone.",
     "Brief Daily", "C", "medic"),
    (12, "MIDDLE EAST", "DEFENCE", "MECCA PACT: TURKIYE, PAKISTAN, SAUDI SIGN DEFENCE DEAL",
     "Erdogan approves the joint defence pact; an attack on one is an attack on all.",
     "27 Nov digest", "C", "pact"),
    (13, "EUROPE", "LATVIA", "UNKNOWN DRONE ENTERS LATVIAN AIRSPACE",
     "NATO jets scramble at dawn on Friday; warnings sound in Ludza.",
     "Reuters", "R", "radar"),
]

ALSO = [
    (14, "Ukraine hits synthetic-rubber plant at Yefremov, Tula", "C"),
    (15, "Crimea blackout: Sevastopol without power", "R"),
    (16, "Spain: 2,000 migrants reach the Canary Islands in 24 hours", "C"),
    (17, "Trump: ~80,000 US troops to stay in Europe (26 Nov)", "R"),
    (18, "Poland weighs a no-fly zone along its Ukraine border", "R"),
    (19, "Trump softens the joint NATO statement shared with Rutte", "R"),
    (20, "US Air Force cyber intrusion reported", "R"),
    (21, "Russian sabotage in Europe up 16% this year (IISS)", "C"),
    (22, "NFL Thanksgiving: 3 games end in final seconds (26 Nov)", "C"),
    (23, "Hernandez de Cos named next ECB president", "C"),
    (24, "Ukraine hits Marinovka airfield in Volgograd (Su-34s)", "R"),
    (25, "Ukraine hits Subkhankulovo station in Bashkortostan", "R"),
    (26, "NZ: Hamilton East flips to Labour by 173 votes", "C"),
    (27, "NZ: Labour wins party vote 29.88% vs 28.35%", "C"),
    (28, "NZ: Opportunity (7), led by Qiulae Wong, is kingmaker", "C"),
    (29, "UK to supply ~1,000 drones to Ukraine, GBP260m", "C"),
    (30, "Zelenskyy warns of further Russian strikes on the grid", "C"),
    (31, "Macron: no budget talks reopened after 31 Dec", "C"),
    (32, "EU loan split: EUR25bn defence + EUR20bn budget aid", "C"),
    (33, "Fico: Slovakia has 'done enough' on Ukraine aid", "C"),
    (34, "Ukraine halts electricity exports after the strikes", "C"),
    (35, "110 of the 155 drones shot down overnight", "C"),
    (36, "83 of them were jet-powered Shaheds", "C"),
]

# pin: story num -> (lat, lon, city, lat_range, lon_range)
PINS = {
    1: (50.45, 30.52, "Kyiv", (49, 52), (29, 32)),
    2: (-41.29, 174.78, "Wellington", (-43, -40), (173, 176)),
    3: (39.90, 116.40, "Beijing", (38, 41), (115, 118)),
    4: (50.85, 4.35, "Brussels", (49, 52), (3, 6)),
    6: (26.50, 56.00, "Hormuz", (25, 28), (54, 58)),
    7: (16.90, 42.55, "Jazan", (15, 18), (41, 44)),
    8: (31.50, 34.47, "Gaza", (30, 33), (33, 36)),
    9: (40.70, -74.00, "New York", (39, 42), (-76, -72)),
    11: (-4.32, 15.31, "Kinshasa", (-6, -3), (14, 17)),
    12: (39.93, 32.86, "Ankara", (38, 41), (31, 34)),
    13: (56.50, 27.70, "Ludza", (55, 58), (26, 29)),
    14: (54.20, 37.60, "Tula", (53, 56), (36, 39)),
}

STRIP = [("155", "DRONES AT UKRAINE"), ("83", "JET-POWERED SHAHEDS"),
         ("65-65", "NZ PARLIAMENT"), ("+4.2%", "CHINA STOCKS"),
         ("$97.71", "BRENT CRUDE"), ("12,000", "EBOLA CASES")]

DATE_CHECK_OUT = [
    ("COP31 ends with no deal", "22 Nov"),
    ("Macy's parade postponed", "ann. 25 Nov"),
    ("Trump tariffs announced", "25 Nov"),
    ("Houthi strike on Ras Tanura", "25 Nov"),
    ("Shenzhou-24 launches", "25 Nov"),
    ("Huawei found guilty", "24 Nov"),
]
DATE_CHECK_NOT_YET = [
    "EU budget - 17-18 Dec",
    "NZ government formation",
    "more grid strikes warned",
]

# --- vector scenes (drawn, not photos) ---
SCENE_BG = {"drones": (24, 30, 52), "parliament": (58, 74, 96),
            "market": (22, 68, 48), "summit": (44, 52, 84),
            "quote": (84, 44, 44), "oil": (20, 48, 70),
            "blast": (96, 52, 22), "storm": (52, 62, 78),
            "chip": (30, 44, 66), "medic": (66, 96, 72),
            "pact": (70, 58, 30), "radar": (28, 58, 44)}


def scene(d, box, key):
    x0, y0, x1, y1 = box
    bg = SCENE_BG.get(key, NAVY)
    d.rectangle(box, fill=bg)
    w, h = x1 - x0, y1 - y0
    if key == "drones":
        for i, (dx, dy) in enumerate([(0.15, 0.3), (0.35, 0.18), (0.55, 0.35),
                                     (0.72, 0.2), (0.88, 0.42), (0.45, 0.55)]):
            cx, cy = x0 + w * dx, y0 + h * dy
            d.ellipse([cx - 4, cy - 2, cx + 4, cy + 2], fill=(240, 200, 90))
            d.line([cx - 16, cy, cx + 16, cy], fill=(240, 200, 90), width=1)
        d.polygon([(x0, y1), (x0 + w * 0.3, y0 + h * 0.75),
                   (x0 + w * 0.6, y1)], fill=(12, 16, 30))
        d.polygon([(x0 + w * 0.55, y1), (x0 + w * 0.85, y0 + h * 0.7),
                   (x1, y1)], fill=(16, 20, 36))
    elif key == "parliament":
        d.rectangle([x0 + w * 0.2, y0 + h * 0.35, x1 - w * 0.2, y1 - h * 0.15],
                    fill=(232, 222, 190))
        d.polygon([(x0 + w * 0.15, y0 + h * 0.35), (x0 + w * 0.5, y0 + h * 0.08),
                   (x1 - w * 0.15, y0 + h * 0.35)], fill=(178, 34, 34))
        for i in range(5):
            sx = x0 + w * (0.28 + i * 0.11)
            d.rectangle([sx, y0 + h * 0.5, sx + w * 0.05, y1 - h * 0.22],
                        fill=NAVY)
        d.text((x0 + w * 0.5, y1 - h * 0.16), "65 - 65",
               font=font(SANS_B, 13), fill=RED, anchor="mm")
    elif key == "market":
        pts = [(x0 + w * 0.05, y0 + h * 0.8), (x0 + w * 0.25, y0 + h * 0.65),
               (x0 + w * 0.45, y0 + h * 0.7), (x0 + w * 0.65, y0 + h * 0.4),
               (x0 + w * 0.85, y0 + h * 0.25), (x1 - 4, y0 + h * 0.12)]
        d.line(pts, fill=(120, 220, 140), width=3, joint="curve")
        d.polygon(pts + [(x1 - 4, y1), (x0 + w * 0.05, y1)],
                  fill=(40, 110, 70))
        d.text((x0 + 6, y0 + 5), "+4.2%", font=font(SANS_B, 15),
               fill=(190, 240, 190))
    elif key == "summit":
        d.ellipse([x0 + w * 0.15, y0 + h * 0.55, x1 - w * 0.15, y0 + h * 0.8],
                  fill=(120, 90, 40))
        for i, c in enumerate([(30, 60, 120), (178, 34, 34), (30, 60, 120),
                               (178, 34, 34), (30, 60, 120)]):
            fx = x0 + w * (0.12 + i * 0.19)
            d.rectangle([fx, y0 + h * 0.18, fx + w * 0.1, y0 + h * 0.5],
                        fill=c)
        d.text((x0 + w * 0.5, y0 + h * 0.9), "NO DEAL",
               font=font(SANS_B, 13), fill=(240, 220, 160), anchor="mm")
    elif key == "quote":
        d.text((x0 + 8, y0 + 2), "\u201c", font=font(SERIF, 44),
               fill=(240, 200, 120))
        d.text((x0 + w * 0.5, y0 + h * 0.62), "BBC INTERVIEW",
               font=font(SANS_B, 11), fill=(255, 255, 255), anchor="mm")
    elif key == "oil":
        for i in range(3):
            yy = y0 + h * (0.55 + i * 0.14)
            d.arc([x0 + 4, yy - 6, x1 - 4, yy + 10], 0, 180,
                  fill=(140, 190, 220), width=2)
        d.rectangle([x0 + w * 0.3, y0 + h * 0.25, x1 - w * 0.3, y0 + h * 0.5],
                    fill=(40, 40, 40))
        d.rectangle([x0 + w * 0.42, y0 + h * 0.12, x0 + w * 0.48, y0 + h * 0.25],
                    fill=(40, 40, 40))
        d.text((x0 + w * 0.5, y0 + h * 0.08), "$97.71",
               font=font(SANS_B, 13), fill=(240, 220, 140), anchor="mm")
    elif key == "blast":
        cx, cy = x0 + w * 0.5, y0 + h * 0.5
        for r, c in [(26, (255, 180, 60)), (18, (255, 120, 40)),
                     (10, (255, 220, 120))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        for a in range(0, 360, 45):
            import math
            x2 = cx + 34 * math.cos(math.radians(a))
            y2 = cy + 34 * math.sin(math.radians(a))
            d.line([cx, cy, x2, y2], fill=(255, 180, 60), width=2)
    elif key == "storm":
        d.ellipse([x0 + w * 0.2, y0 + h * 0.15, x0 + w * 0.8, y0 + h * 0.55],
                  fill=(220, 225, 235))
        d.ellipse([x0 + w * 0.1, y0 + h * 0.3, x0 + w * 0.55, y0 + h * 0.62],
                  fill=(190, 200, 215))
        for i in range(4):
            lx = x0 + w * (0.2 + i * 0.18)
            d.line([lx, y0 + h * 0.65, lx - 4, y0 + h * 0.9],
                   fill=(140, 180, 240), width=2)
    elif key == "chip":
        d.rectangle([x0 + w * 0.3, y0 + h * 0.2, x1 - w * 0.3, y1 - h * 0.2],
                    fill=(20, 28, 44), outline=(120, 200, 160), width=2)
        for i in range(3):
            px = x0 + w * (0.3 + i * 0.2)
            d.line([px, y0 + h * 0.08, px, y0 + h * 0.2], fill=(120, 200, 160),
                   width=2)
            d.line([px, y1 - h * 0.2, px, y1 - h * 0.08], fill=(120, 200, 160),
                   width=2)
        d.text((x0 + w * 0.5, y0 + h * 0.5), "AI",
               font=font(SANS_B, 14), fill=(120, 200, 160), anchor="mm")
    elif key == "medic":
        d.rectangle([x0 + w * 0.42, y0 + h * 0.2, x0 + w * 0.58, y1 - h * 0.2],
                    fill=(255, 255, 255))
        d.rectangle([x0 + w * 0.28, y0 + h * 0.38, x1 - w * 0.28, y0 + h * 0.62],
                    fill=(255, 255, 255))
    elif key == "pact":
        for i, c in enumerate([(178, 34, 34), (30, 90, 60), (30, 60, 120)]):
            fx = x0 + w * (0.14 + i * 0.3)
            d.rectangle([fx, y0 + h * 0.2, fx + w * 0.16, y0 + h * 0.65],
                        fill=c)
            d.line([fx + w * 0.08, y0 + h * 0.2, fx + w * 0.08, y0 + h * 0.08],
                   fill=(240, 230, 200), width=2)
        d.ellipse([x0 + w * 0.38, y0 + h * 0.68, x1 - w * 0.38, y0 + h * 0.88],
                  outline=(240, 220, 160), width=2)
    elif key == "radar":
        cx, cy = x0 + w * 0.5, y0 + h * 0.55
        for r in (12, 22, 32):
            d.ellipse([cx - r, cy - r, cx + r, cy + r],
                      outline=(140, 230, 170), width=1)
        d.line([cx, cy, cx + 26, cy - 20], fill=(140, 230, 170), width=2)
        d.ellipse([cx + 22, cy - 24, cx + 30, cy - 16], fill=(255, 120, 80))


# --- dotted/tan world map ---
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-70, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 32), (-81, 26), (-90, 21), (-97, 16), (-105, 20), (-110, 23),
     (-120, 34), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -41), (-70, -50),
     (-73, -53), (-70, -40), (-72, -20), (-77, -12), (-80, -5), (-81, 0)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -29),
     (25, -34), (18, -35), (15, -27), (12, -18), (13, -10), (9, 4),
     (-8, 5), (-15, 11)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (3, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (30, 70), (25, 71),
     (18, 69), (12, 65), (5, 58), (-5, 50), (-10, 43)],
    [(30, 36), (35, 36), (40, 41), (45, 42), (50, 46), (55, 51), (60, 55),
     (65, 60), (70, 68), (75, 73), (80, 73), (90, 75), (110, 77), (130, 72),
     (150, 70), (170, 66), (178, 65), (162, 60), (158, 52), (142, 50),
     (140, 40), (135, 35), (130, 32), (127, 35), (122, 38), (120, 31),
     (115, 23), (108, 18), (105, 10), (100, 8), (98, 12), (95, 16),
     (92, 21), (88, 22), (85, 19), (80, 13), (77, 8), (73, 15), (70, 20),
     (66, 25), (61, 25), (57, 26), (54, 27), (52, 29), (50, 30), (48, 30),
     (44, 29), (43, 27), (40, 30), (39, 32), (36, 36), (33, 36)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (132, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
     (129, -15), (126, -14), (122, -17), (118, -20)],
]


def inside_poly(lon, lat, poly):
    inside, n = False, len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 230, 205), outline=NAVY, width=2)
    # dotted tan land: dot grid tested against continent polygons
    step = 7
    for gy in range(y0 + 4, y1 - 4, step):
        lat = 85 - (gy - y0) / (y1 - y0) * 145
        for gx in range(x0 + 4, x1 - 4, step):
            lon = -180 + (gx - x0) / (x1 - x0) * 360
            if any(inside_poly(lon, lat, p) for p in CONTINENTS):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN)
    d.text((x0 + 8, y0 + 6), "WHERE IT HAPPENED", font=font(SANS_B, 11),
           fill=NAVY)
    for num, (lat, lon, city, latr, lonr) in PINS.items():
        # assert pin sits in the city it labels
        assert latr[0] <= lat <= latr[1] and lonr[0] <= lon <= lonr[1], \
            f"pin {num} {city} out of range"
        px = x0 + (lon + 180) / 360 * (x1 - x0)
        py = y0 + (85 - lat) / 145 * (y1 - y0)
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px, py), str(num), font=font(SANS_B, 8), fill=(255, 255, 255),
               anchor="mm")
    return len(PINS)


def badge(d, x, y, level):
    """Literal C / R / CL badge, 13px tall."""
    col = {"C": (22, 90, 50), "R": (30, 70, 140), "CL": (150, 90, 10)}[level]
    w = 16 if level != "CL" else 22
    d.rectangle([x, y, x + w, y + 13], fill=col)
    d.text((x + w / 2, y + 6), level, font=font(SANS_B, 9),
           fill=(255, 255, 255), anchor="mm")
    return w

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 7], fill=GOLD)
    d.rectangle([0, H - 7, W, H], fill=GOLD)

    # --- masthead: kicker + giant serif date (largest text on the page) ---
    d.text((W // 2, 22), "THE WORLD IN ONE DAY", font=font(SANS_B, 15),
           fill=NAVY, anchor="mm")
    title_size = 58
    while True:
        tf = font(SERIF, title_size)
        if d.textlength("Friday 27 November 2026", font=tf) <= 990:
            break
        title_size -= 1
    assert title_size > 32, "date title must be the largest text"
    d.text((16, 34), "Friday ", font=tf, fill=NAVY)
    w_fri = d.textlength("Friday ", font=tf)
    d.text((16 + w_fri, 34), "27 November 2026", font=tf, fill=RED)
    title_bottom = 34 + title_size + 8

    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 36, f"story count {total} != 36"
    regions = {}
    for s in HEROES + CARDS:
        regions[s[1]] = regions.get(s[1], 0) + 1
    for n, _t, _l in ALSO:
        pass
    # ALSO regions counted from their heroes/cards neighbours by tag map below
    also_regions = {14: "EUROPE", 15: "EUROPE", 16: "EUROPE", 17: "EUROPE",
                    18: "EUROPE", 19: "EUROPE", 20: "AMERICAS",
                    21: "EUROPE", 22: "AMERICAS", 23: "EUROPE",
                    24: "EUROPE", 25: "EUROPE", 26: "ASIA-PACIFIC",
                    27: "ASIA-PACIFIC", 28: "ASIA-PACIFIC", 29: "EUROPE",
                    30: "EUROPE", 31: "EUROPE", 32: "EUROPE",
                    33: "EUROPE", 34: "EUROPE", 35: "EUROPE",
                    36: "EUROPE"}
    for n, _t, _l in ALSO:
        r = also_regions[n]
        regions[r] = regions.get(r, 0) + 1
    assert sum(regions.values()) == 36
    n_regions = len(regions)
    d.text((W // 2, title_bottom + 8),
           f"36 STORIES \u00b7 {n_regions} REGIONS \u00b7 FRIDAY'S WORLD, IN ONE PAGE",
           font=font(SANS_B, 14), fill=MUT, anchor="mm")

    # --- strip: 6 big numbers ---
    y = title_bottom + 18
    bw, gap = 160, 7
    x = 16
    for num, lab in STRIP:
        d.rectangle([x, y, x + bw, y + 44], fill=PAPER, outline=NAVY, width=1)
        d.text((x + bw / 2, y + 14), num, font=font(SANS_B, 26),
               fill=RED, anchor="mm")
        d.text((x + bw / 2, y + 34), lab, font=font(SANS_B, 10),
               fill=NAVY, anchor="mm")
        x += bw + gap
    assert len(STRIP) == 6

    # --- region bar ---
    y += 50
    order = ["EUROPE", "MIDDLE EAST", "ASIA-PACIFIC", "AMERICAS", "AFRICA",
             "TECH"]
    cols = {"EUROPE": NAVY, "MIDDLE EAST": RED, "ASIA-PACIFIC": (22, 90, 50),
            "AMERICAS": (120, 70, 20), "AFRICA": (110, 60, 110),
            "TECH": (30, 70, 90)}
    seg = "   ".join(f"{r} {regions[r]}" for r in order if r in regions)
    d.rectangle([16, y, W - 16, y + 20], fill=NAVY)
    d.text((W // 2, y + 10), seg, font=font(SANS_B, 12),
           fill=(255, 255, 255), anchor="mm")

    # --- UTC strip: only the verified hour ---
    y += 26
    d.rectangle([16, y, W - 16, y + 18], fill=(232, 222, 190),
                outline=GOLD, width=1)
    d.text((W // 2, y + 9),
           "THE DAY IN UTC  \u2014  01:00  NZ OFFICIAL COUNT (14:00 NZDT)",
           font=font(SANS_B, 12), fill=NAVY, anchor="mm")

    # --- heroes: 3 equal columns, art on top ---
    y += 24
    hy, hh = y, 196
    cw = (W - 32 - 16) // 3
    for i, (num, reg, tag, head, deck, src, lvl, key, why) in enumerate(HEROES):
        hx = 16 + i * (cw + 8)
        d.rectangle([hx, hy, hx + cw, hy + hh], fill=PAPER, outline=NAVY,
                    width=1)
        scene(d, (hx + 1, hy + 1, hx + cw - 1, hy + 87), key)
        d.text((hx + 8, hy + 92), f"{num}  {tag}", font=font(SANS_B, 11),
               fill=RED)
        bw2 = badge(d, hx + cw - 26, hy + 91, lvl)
        yy = hy + 110
        for ln in fit_text(d, head, font(SERIF, 16), cw - 16, 2):
            d.text((hx + 8, yy), ln, font=font(SERIF, 16), fill=NAVY)
            yy += 18
        for ln in fit_text(d, deck, font(SANS, 10), cw - 16, 2):
            d.text((hx + 8, yy), ln, font=font(SANS, 10), fill=INK)
            yy += 12
        for ln in fit_text(d, "WHY: " + why, font(SANS, 8),
                           cw - 16, 1):
            d.text((hx + 8, yy), ln, font=font(SANS, 8), fill=MUT)
            yy += 11
        assert yy <= hy + hh - 14, f"hero {num} text overflows"
        d.text((hx + 8, hy + hh - 13), f"Source: {src}",
               font=font(SANS, 9), fill=MUT)

    # --- cards: 5 x 2, art >= 45% of card height ---
    y = hy + hh + 8
    ch, card_art = 124, 58
    assert card_art * 100 // ch >= 45
    cw2 = (W - 32 - 32) // 5
    for i, (num, reg, tag, head, deck, src, lvl, key) in enumerate(CARDS):
        r, c = divmod(i, 5)
        cx = 16 + c * (cw2 + 8)
        cy = y + r * (ch + 8)
        d.rectangle([cx, cy, cx + cw2, cy + ch], fill=PAPER, outline=NAVY,
                    width=1)
        scene(d, (cx + 1, cy + 1, cx + cw2 - 1, cy + card_art), key)
        d.text((cx + 5, cy + card_art + 3), f"{num} {tag}",
               font=font(SANS_B, 9), fill=RED)
        badge(d, cx + cw2 - 24, cy + card_art + 3, lvl)
        yy = cy + card_art + 16
        hlines = fit_text(d, head, font(SANS_B, 9), cw2 - 10, 2)
        for ln in hlines:
            d.text((cx + 5, yy), ln, font=font(SANS_B, 9), fill=NAVY)
            yy += 10
        for ln in fit_text(d, deck, font(SANS, 8), cw2 - 10, 2):
            d.text((cx + 5, yy), ln, font=font(SANS, 8), fill=INK)
            yy += 9
        assert yy <= cy + ch - 12, f"card {num} text overflows"
        d.text((cx + 5, cy + ch - 11), src, font=font(SANS, 8), fill=MUT)

    # --- bottom row: map (left) + ALSO (right) ---
    y = y + 2 * ch + 8 + 8
    map_box = (16, y, 326, y + 240)
    n_pins = draw_map(d, map_box)
    assert n_pins >= 10
    ax = 334
    d.text((ax, y + 2), "ALSO ON FRIDAY \u2014 23 MORE STORIES",
           font=font(SANS_B, 13), fill=NAVY)
    d.line([ax, y + 20, W - 16, y + 20], fill=NAVY, width=1)
    col_w = (W - 16 - ax - 12) // 2
    for i, (num, text, lvl) in enumerate(ALSO):
        col, row = divmod(i, 12)
        ix = ax + col * (col_w + 12)
        iy = y + 26 + row * 18
        d.text((ix, iy), f"{num}.", font=font(SANS_B, 10), fill=RED)
        badge(d, ix + 24, iy, lvl)
        bx = ix + 24 + (16 if lvl != "CL" else 22) + 4
        lines = fit_text(d, text, font(SANS, 9), col_w - (bx - ix) - 2, 1)
        yy = iy - 1
        for ln in lines:
            d.text((bx, yy), ln, font=font(SANS, 9), fill=INK)
            yy += 11

    # --- DATE CHECK (red border box) + HOW SURE legend ---
    y = y + 240 + 8
    dh = 60
    d.rectangle([16, y, 656, y + dh], fill=(255, 244, 238), outline=RED,
                width=2)
    d.text((24, y + 4), "DATE CHECK \u2014 LEFT OUT ON PURPOSE",
           font=font(SANS_B, 11), fill=RED)
    items = [f"{t} \u2014 {dt}" for t, dt in DATE_CHECK_OUT]
    for i, it in enumerate(items):
        col, row = divmod(i, 3)
        d.text((24 + col * 210, y + 19 + row * 12), "\u2022 " + it,
               font=font(SANS, 9), fill=INK)
    d.text((24, y + 45), "NOT YET: " + "; ".join(DATE_CHECK_NOT_YET),
           font=font(SANS, 9), fill=MUT)
    d.rectangle([664, y, W - 16, y + dh], fill=PAPER, outline=NAVY, width=1)
    d.text((672, y + 4), "HOW SURE", font=font(SANS_B, 11), fill=NAVY)
    d.text((672, y + 18), "C = CONFIRMED (2+ outlets)", font=font(SANS, 9),
           fill=INK)
    d.text((672, y + 30), "R = REPORTED (1 outlet)", font=font(SANS, 9),
           fill=INK)
    d.text((672, y + 42), "CL = CLAIM (one side, unverified)",
           font=font(SANS, 9), fill=INK)
    d.text((672, y + 52), "Scenes are drawn illustrations.",
           font=font(SANS, 9), fill=MUT)

    # --- footer ---
    d.text((W // 2, H - 18),
           "Sources: AP \u00b7 Reuters \u00b7 BBC \u00b7 RNZ \u00b7 Electoral Commission NZ \u00b7 Kyiv Post \u00b7 Brief Daily \u00b7 OpenChronicle \u00b7 IISS \u2014 compiled after Friday 27 Nov 2026 ended in UTC",
           font=font(SANS, 10), fill=MUT, anchor="mm")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    assert img.size == (1024, 1024)
    assert size <= 1048576, f"entry.png {size} bytes > 1 MiB"
    print(f"entry.png {size} bytes 1024x1024 stories=36 regions={n_regions} "
          f"pins={n_pins} title_size={title_size}")


if __name__ == "__main__":
    main()
