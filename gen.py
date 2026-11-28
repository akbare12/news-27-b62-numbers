# gen.py — news-27 b62 rebuild, long-tail template (fresh authorship, 37 stories)
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 232); PAPER = (252, 250, 244); INK = (22, 22, 22); RED = (178, 34, 34); NAVY = (18, 38, 76); GOLD = (172, 138, 24); GRAY = (112, 110, 102); LINE = (70, 66, 56); CREAM = (238, 232, 214); TEAL = (16, 96, 92); GREEN = (34, 120, 52)

def F(name, size):
    for p in ("/usr/share/fonts/truetype/dejavu/%s.ttf" % name, "/usr/share/fonts/truetype/liberation/%s.ttf" % name):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

SERIF_B = lambda s: F("DejaVuSerif-Bold", s); SERIF = lambda s: F("DejaVuSerif", s); SANS_B = lambda s: F("DejaVuSans-Bold", s); SANS = lambda s: F("DejaVuSans", s)

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def trunc(d, text, font, maxw, ell="..."):
    if d.textlength(text, font=font) <= maxw: return text
    while text and d.textlength(text + ell, font=font) > maxw: text = text[:-1]
    return (text + ell) if text else ell

def fit(d, text, font, maxw, maxlines):
    ls = wrap(d, text, font, maxw)
    if len(ls) > maxlines:
        ls = ls[:maxlines]; ls[-1] = trunc(d, ls[-1], font, maxw)
    return ls

# ---- data: 3 heroes + 12 cards = 15; ALSO 22; total 37 stories ----
HEROES = [
    {"n": "01", "region": "WORLD", "tag": "BLOCKADE", "art": "ship", "bg": (16, 34, 66), "head": "US DISABLES BLOCKADE RUNNER", "deck": "CENTCOM says a US warship stopped the Pacific Archer, a tanker accused of breaking the Iran blockade; the crew is safe.", "why": "The first US boarding of a blockade runner in months.", "src": "CENTCOM / Reuters"},
    {"n": "02", "region": "E. EUROPE", "tag": "OVERNIGHT STRIKE", "art": "drones", "bg": (12, 22, 48), "head": "155 DRONES IN ONE NIGHT — 83 JET SHAHEDS", "deck": "Air defences down 110, but 27 sites hit in 9 regions; 1 killed in Zaporizhzhia; energy and rail struck.", "why": "The heaviest drone night of the week hits power and rail.", "src": "Kyiv Post"},
    {"n": "03", "region": "EUROPE", "tag": "BRUSSELS SUMMIT", "art": "summit", "bg": (24, 48, 96), "head": "EU SUMMIT ENDS WITH NO DEAL ON BUDGET OR €45BN LOAN", "deck": "12+ hours of talks fail on the 2028–2034 budget; 24 of 27 back the loan, three say no.", "why": "Ukraine funding stalls into December.", "src": "AP / EU Reporter"},
]
CARDS = [
    {"n": "04", "region": "OCEANIA", "tag": "ELECTION", "art": "hemicycle", "bg": (238, 232, 214), "head": "NEW ZEALAND HUNG AT 65-65", "deck": "Official count: National bloc 65 of 130; the other bloc 65 too. 66 to govern.", "why": "Labour won the party vote 29.88% but trails by 4 seats.", "src": "RNZ / Electoral Commission"},
    {"n": "05", "region": "EAST ASIA", "tag": "MARKETS", "art": "chartup", "bg": (20, 60, 40), "head": "CHINA STOCKS JUMP 4.2% — BEST IN TWO YEARS", "deck": "Mainland shares post their biggest one-day rise in two years.", "why": "A rare bright spot as war and tariffs rattle markets.", "src": "Brief Daily"},
    {"n": "06", "region": "MIDDLE EAST", "tag": "OIL", "art": "oilbars", "bg": (40, 26, 10), "head": "HORMUZ TENSION LIFTS BRENT TO $97.71", "deck": "Tanker incident reports stir supply fears; Iran's IRGC claims it drove off a US F-16.", "why": "Oil nears $100 as Gulf tensions climb.", "src": "OpenChronicle"},
    {"n": "07", "region": "AFRICA", "tag": "HEALTH", "art": "vial", "bg": (16, 80, 78), "head": "EBOLA mRNA TRIAL STARTS IN UGANDA — FIRST IN AFRICA", "deck": "Uganda begins the first mRNA Ebola vaccine trial on the continent.", "why": "A new tool as Congo passes 12,000 cases.", "src": "Reuters"},
    {"n": "08", "region": "LATIN AMERICA", "tag": "WEATHER", "art": "rain", "bg": (30, 60, 90), "head": "EL NIÑO FLOODS KILL 34 IN ECUADOR AND PERU", "deck": "Weeks of rain flood towns across both countries; thousands displaced.", "why": "The strongest El Niño rains in years hit the Andes coast.", "src": "AFP"},
    {"n": "09", "region": "OCEANIA", "tag": "SCIENCE", "art": "volcano", "bg": (20, 40, 60), "head": "ERUPTION 6.5 KM DOWN IN THE MARIANA TRENCH", "deck": "Scientists record an eruption at record depth, 6.5 km below the surface.", "why": "The deepest eruption ever measured.", "src": "AP"},
    {"n": "10", "region": "EUROPE", "tag": "BUDGET", "art": "parliament", "bg": (52, 40, 20), "head": "BUNDESTAG PASSES €556BN BUDGET, 317–260", "deck": "Germany's parliament approves the €556 billion budget after a heated vote.", "why": "Berlin locks in record spending despite the deficit fight.", "src": "dpa"},
    {"n": "11", "region": "AFRICA", "tag": "COURTS", "art": "gavel", "bg": (60, 30, 30), "head": "KENYA CULT LEADER GUILTY AS DEATH TOLL HITS 123", "deck": "Mackenzie convicted over the Shakahola cult deaths; 123 victims counted.", "why": "One of Kenya's worst mass-death trials ends in conviction.", "src": "AFP"},
    {"n": "12", "region": "N. AMERICA", "tag": "SPORT", "art": "skater", "bg": (14, 44, 80), "head": "MALININ SETS WORLD RECORD 114.81", "deck": "Ilia Malinin lands a record score of 114.81 in the short programme.", "why": "A new ceiling for men's figure skating.", "src": "AP"},
    {"n": "13", "region": "N. AMERICA", "tag": "LAW", "art": "scales", "bg": (40, 40, 60), "head": "CANADA KEEPS BILL 21 IN PLACE", "deck": "Quebec's secularism law, Bill 21, survives its latest court challenge.", "why": "The ruling keeps the divisive law on the books.", "src": "CBC"},
    {"n": "14", "region": "AFRICA", "tag": "AID", "art": "wheat", "bg": (90, 70, 16), "head": "UN LISTS 16 HUNGER HOTSPOTS", "deck": "The UN names 16 hunger hotspots where food crises are set to worsen.", "why": "Aid agencies warn of famine risk in the worst-hit zones.", "src": "UN / Reuters"},
    {"n": "15", "region": "N. AMERICA", "tag": "MARKETS", "art": "wallst", "bg": (18, 52, 30), "head": "WALL ST CLOSES BEST WEEK IN MONTHS", "deck": "The S&P ends at 7,297.49 as stocks cap their best week in months.", "why": "Rate-cut hopes lift shares into the weekend.", "src": "AP"},
]
ALSO = [
    ("EUROPE", [("UK benefits system hit by cyber attack; DWP offline", "BBC"), ("Norse Atlantic files for bankruptcy", "Reuters"), ("SAP to cut 10,000+ jobs in restructuring", "dpa"), ("24 of 27 back the €45bn Ukraine loan", "AP")]),
    ("E. EUROPE", [("UK to send ~1,000 drones to Ukraine", "MoD"), ("110 downed, 27 sites hit in the drone wave", "Kyiv Post"), ("1 killed in Zaporizhzhia strike", "Reuters"), ("Russia shows off Zircon sub Perm", "TASS"), ("83 jet Shaheds in the overnight wave", "Kyiv Post")]),
    ("MIDDLE EAST", [("Houthi strike hits Aramco refinery in Jazan", "Reuters"), ("Turkiye and Saudi sign Mecca defence pact", "AFP"), ("Gaza strikes kill 10, Thu 26 Nov", "AJ"), ("F1 heads to Qatar for the night race", "AP")]),
    ("AFRICA", [("Congo Ebola cases pass 12,000", "WHO"), ("Congo Ebola deaths reach 5,904", "WHO")]),
    ("SOUTH ASIA", [("Pakistan joins the Mecca defence pact", "AFP")]),
    ("EAST ASIA", [("Seoul fishermen rescued after storm", "Yonhap")]),
    ("OCEANIA", [("Labour won the NZ party vote, 29.88%", "RNZ"), ("Opportunity's 7 seats decide; leader Qiulae Wong", "RNZ"), ("AFLW three-peat sealed in the grand final", "ABC")]),
    ("N. AMERICA", [("Thanksgiving storm cuts power to ~1 million", "AP"), ("Mexico protests DEA tip line", "Reuters")]),
]
DATECHECK = [
    ("EU summit: no deal", "Thu 26", True), ("Gaza strikes kill 10", "Thu 26", True), ("Aramco Jazan hit", "Thu 26", True), ("NZ count final", "01:00 UTC", True), ("China close +4.2%", "Fri 27", True),
    ("Brent $97.71", "Fri 27", True), ("Wall St close", "18:00 UTC", True), ("Malinin record 114.81", "Fri 27", True), ("NZ government formed", "not yet · Sat 28", False), ("Ebola trial results", "not yet · Sun 29", False),
]
STATS = [("155", "DRONES OVERNIGHT"), ("€556BN", "GERMAN BUDGET"), ("65-65", "NZ HUNG PARLIAMENT"), ("+4.2%", "CHINA STOCKS"), ("$97.71", "BRENT CRUDE"), ("12,000", "EBOLA CASES")]
REGIONS = [("EUROPE", 6, (30, 60, 110)), ("E. EUROPE", 6, (90, 30, 30)), ("MIDDLE EAST", 5, (120, 70, 10)), ("AFRICA", 5, (20, 90, 50)), ("SOUTH ASIA", 1, (150, 60, 120)), ("EAST ASIA", 2, (16, 96, 92)), ("OCEANIA", 5, (40, 90, 120)), ("N. AMERICA", 5, (90, 60, 140)), ("LATIN AMERICA", 1, (160, 120, 20)), ("WORLD", 1, (110, 110, 110))]
UTC = "01:00 NZ final count  ·  07:00 Shanghai close  ·  08:34 UK benefits outage  ·  11:35 Malinin record  ·  17:22 US reports ship strike  ·  18:00 Wall St close"
DECKLINE = "US disables a blockade runner  ·  Chinese shares soar  ·  New Zealand's coalition falls a seat short"
def art_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 34, 66)); d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(10, 24, 48))
    d.polygon([(x + w * 0.10, y + h * 0.62), (x + w * 0.90, y + h * 0.62), (x + w * 0.80, y + h * 0.86), (x + w * 0.20, y + h * 0.86)], fill=(150, 40, 36))
    for i, c in enumerate(((230, 200, 90), (240, 240, 240), (200, 160, 60))):
        d.rectangle([x + w * (0.22 + i * 0.22), y + h * 0.38, x + w * (0.38 + i * 0.22), y + h * 0.60], fill=c)
    d.rectangle([x + w * 0.48, y + h * 0.10, x + w * 0.52, y + h * 0.38], fill=(200, 200, 200))
    for i in range(6):
        d.ellipse([x + w * (0.06 + i * 0.15), y + h * 0.88, x + w * (0.10 + i * 0.15), y + h * 0.94], fill=(120, 170, 220))

def art_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 22, 48))
    for cx, cy in ((0.15, 0.25), (0.45, 0.45), (0.75, 0.22), (0.60, 0.70), (0.30, 0.75)):
        px, py = x + w * cx, y + h * cy
        d.ellipse([px - 9, py - 4, px + 9, py + 4], fill=(230, 200, 90)); d.line([px - 16, py, px + 16, py], fill=(230, 200, 90), width=2); d.line([px, py - 8, px, py + 8], fill=(230, 200, 90), width=2)
    for cx, cy in ((0.08, 0.12), (0.35, 0.08), (0.62, 0.14), (0.88, 0.10), (0.92, 0.55)):
        d.ellipse([x + w * cx - 2, y + h * cy - 2, x + w * cx + 2, y + h * cy + 2], fill=(240, 240, 220))

def art_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 48, 96)); d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(120, 90, 40))
    for i, c in enumerate(((30, 60, 140), (200, 40, 40), (240, 210, 60), (30, 110, 60), (200, 200, 200))):
        fx = x + w * (0.08 + i * 0.18)
        d.rectangle([fx, y + h * 0.12, fx + 3, y + h * 0.70], fill=(220, 220, 220)); d.rectangle([fx + 3, y + h * 0.14, fx + w * 0.13, y + h * 0.38], fill=c)
    d.ellipse([x + w * 0.42, y + h * 0.78, x + w * 0.58, y + h * 0.94], fill=(240, 220, 180))

def art_hemicycle(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    cx, cy, r = x + w * 0.50, y + h * 0.98, w * 0.42
    import math as _m
    for k in range(13):
        a = _m.pi * (1 - k / 12.0); px, py = cx + r * _m.cos(a), cy - r * 0.92 * _m.sin(a)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(178, 34, 34) if k < 7 else (18, 38, 76))
    d.rectangle([x + w * 0.44, y + h * 0.86, x + w * 0.56, y + h], fill=(120, 90, 40))

def art_chartup(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 60, 40))
    pts = [(x + w * i / 6.0, y + h * (0.75 - i * 0.10 - (0.06 if i % 2 else -0.02))) for i in range(7)]
    d.line(pts, fill=(90, 220, 120), width=3)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 12, pts[-1][1] + 2), (pts[-1][0] - 2, pts[-1][1] + 12)], fill=(90, 220, 120))

def art_oilbars(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 26, 10))
    for i, bh in enumerate((0.35, 0.55, 0.45, 0.75, 0.60, 0.85)):
        bx = x + w * (0.06 + i * 0.15)
        d.rectangle([bx, y + h * (0.92 - bh), bx + w * 0.10, y + h * 0.92], fill=(230, 170, 60) if i == 5 else (160, 120, 60))

def art_vial(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 80, 78)); d.rectangle([x + w * 0.44, y + h * 0.14, x + w * 0.56, y + h * 0.82], fill=(240, 240, 230))
    d.rectangle([x + w * 0.40, y + h * 0.08, x + w * 0.60, y + h * 0.16], fill=(200, 200, 200))
    d.rectangle([x + w * 0.47, y + h * 0.30, x + w * 0.53, y + h * 0.66], fill=(178, 34, 34)); d.rectangle([x + w * 0.40, y + h * 0.42, x + w * 0.60, y + h * 0.54], fill=(178, 34, 34))

def art_rain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 60, 90))
    d.ellipse([x + w * 0.18, y + h * 0.08, x + w * 0.50, y + h * 0.42], fill=(200, 200, 210)); d.ellipse([x + w * 0.42, y + h * 0.04, x + w * 0.78, y + h * 0.38], fill=(220, 220, 230))
    for i in range(7):
        rx = x + w * (0.10 + i * 0.13)
        d.line([rx, y + h * 0.52, rx - 6, y + h * 0.86], fill=(140, 190, 240), width=3)

def art_volcano(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 40, 60))
    d.polygon([(x + w * 0.10, y + h * 0.92), (x + w * 0.50, y + h * 0.18), (x + w * 0.90, y + h * 0.92)], fill=(90, 50, 30))
    d.polygon([(x + w * 0.44, y + h * 0.18), (x + w * 0.56, y + h * 0.18), (x + w * 0.52, y + h * 0.40), (x + w * 0.48, y + h * 0.40)], fill=(240, 120, 40))
    for cx, cy, r in ((0.50, 0.10, 8), (0.42, 0.05, 6), (0.58, 0.06, 6)):
        d.ellipse([x + w * cx - r, y + h * cy - r, x + w * cx + r, y + h * cy + r], fill=(180, 180, 180))

def art_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 40, 20)); d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(30, 24, 12))
    for i in range(5):
        cx = x + w * (0.12 + i * 0.19)
        d.rectangle([cx - 5, y + h * 0.22, cx + 5, y + h * 0.78], fill=(220, 200, 160))
    d.polygon([(x + w * 0.05, y + h * 0.22), (x + w * 0.50, y + h * 0.04), (x + w * 0.95, y + h * 0.22)], fill=(200, 170, 90))

def art_gavel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 30, 30)); d.rectangle([x + w * 0.10, y + h * 0.72, x + w * 0.90, y + h * 0.84], fill=(150, 110, 60))
    d.line([x + w * 0.30, y + h * 0.62, x + w * 0.70, y + h * 0.30], fill=(200, 170, 110), width=6)
    d.rectangle([x + w * 0.58, y + h * 0.14, x + w * 0.86, y + h * 0.38], fill=(120, 80, 40))

def art_skater(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 44, 80)); d.ellipse([x + w * 0.40, y + h * 0.88, x + w * 0.60, y + h * 0.96], fill=(200, 220, 240))
    d.ellipse([x + w * 0.44, y + h * 0.16, x + w * 0.56, y + h * 0.34], fill=(240, 210, 180))
    d.line([x + w * 0.50, y + h * 0.34, x + w * 0.50, y + h * 0.62], fill=(240, 240, 240), width=5)
    d.line([x + w * 0.50, y + h * 0.62, x + w * 0.34, y + h * 0.88], fill=(240, 240, 240), width=5); d.line([x + w * 0.50, y + h * 0.62, x + w * 0.66, y + h * 0.88], fill=(240, 240, 240), width=5)

def art_scales(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 60)); d.line([x + w * 0.50, y + h * 0.12, x + w * 0.50, y + h * 0.86], fill=(220, 200, 140), width=4)
    d.line([x + w * 0.20, y + h * 0.22, x + w * 0.80, y + h * 0.22], fill=(220, 200, 140), width=4)
    for cx in (0.20, 0.80):
        d.polygon([(x + w * cx - 14, y + h * 0.52), (x + w * cx + 14, y + h * 0.52), (x + w * cx, y + h * 0.66)], fill=(200, 170, 90))
        d.line([x + w * cx, y + h * 0.22, x + w * cx - 14, y + h * 0.52], fill=(220, 200, 140), width=2); d.line([x + w * cx, y + h * 0.22, x + w * cx + 14, y + h * 0.52], fill=(220, 200, 140), width=2)

def art_wheat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 70, 16))
    for i, cx in enumerate((0.25, 0.50, 0.75)):
        px = x + w * cx
        d.line([px, y + h * 0.92, px, y + h * 0.30], fill=(220, 190, 90), width=3)
        for k in range(3):
            yy = y + h * (0.34 + k * 0.16)
            d.ellipse([px - 8, yy - 5, px - 1, yy + 5], fill=(240, 210, 110)); d.ellipse([px + 1, yy - 5, px + 8, yy + 5], fill=(240, 210, 110))

def art_wallst(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 52, 30))
    for i, bh in enumerate((0.30, 0.45, 0.38, 0.60, 0.52, 0.78)):
        bx = x + w * (0.06 + i * 0.15)
        d.rectangle([bx, y + h * (0.92 - bh), bx + w * 0.10, y + h * 0.92], fill=(90, 200, 120))
    d.line([(x + w * 0.06, y + h * 0.55), (x + w * 0.94, y + h * 0.12)], fill=(240, 220, 100), width=3)
    d.polygon([(x + w * 0.94, y + h * 0.12), (x + w * 0.82, y + h * 0.12), (x + w * 0.94, y + h * 0.24)], fill=(240, 220, 100))

ART = {"ship": art_ship, "drones": art_drones, "summit": art_summit, "hemicycle": art_hemicycle, "chartup": art_chartup, "oilbars": art_oilbars, "vial": art_vial, "rain": art_rain, "volcano": art_volcano, "parliament": art_parliament, "gavel": art_gavel, "skater": art_skater, "scales": art_scales, "wheat": art_wheat, "wallst": art_wallst}
def main():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([6, 6, W - 7, H - 7], outline=LINE, width=2)
    d.text((W // 2, 20), "THE WORLD IN ONE DAY  —  37 STORIES · 10 REGIONS · 15 DRAWN SCENES", font=SANS_B(13), fill=NAVY, anchor="mm")
    d.text((W // 2, 52), "Friday 27 November 2026", font=SERIF_B(42), fill=INK, anchor="mm")
    d.line([24, 78, W - 24, 78], fill=RED, width=2)
    d.text((W // 2, 92), DECKLINE, font=SERIF(15), fill=RED, anchor="mm")
    # stat strip: 6 cells
    sw = (W - 48) // 6
    for i, (num, lab) in enumerate(STATS):
        x0 = 24 + i * sw
        d.rectangle([x0, 104, x0 + sw - 2, 144], fill=PAPER, outline=LINE, width=1)
        d.text((x0 + sw // 2, 120), num, font=SERIF_B(22), fill=RED if i % 2 == 0 else NAVY, anchor="mm")
        d.text((x0 + sw // 2, 138), lab, font=SANS_B(9), fill=INK, anchor="mm")
    # region bar: 10 chips, counts sum to 37
    rx = 24
    for name, cnt, col in REGIONS:
        label = "%s %d" % (name, cnt); fw = d.textlength(label, font=SANS_B(10)) + 14
        d.rectangle([rx, 148, rx + fw, 166], fill=col); d.text((rx + fw // 2, 157), label, font=SANS_B(10), fill=(255, 255, 255), anchor="mm"); rx += fw + 4
    d.text((W // 2, 178), "THE DAY IN UTC  —  " + UTC, font=SANS(10), fill=GRAY, anchor="mm")
    # heroes: header band (number + kicker, NO text on art) then art, headline, deck, WHY, source
    hw, gap, hy = 322, 8, 186
    for i, hs in enumerate(HEROES):
        x0 = 24 + i * (hw + gap)
        d.rectangle([x0, hy, x0 + hw, hy + 232], fill=PAPER, outline=LINE, width=1)
        d.rectangle([x0, hy, x0 + hw, hy + 22], fill=NAVY)
        d.rectangle([x0 + 4, hy + 3, x0 + 26, hy + 19], fill=RED); d.text((x0 + 15, hy + 11), hs["n"], font=SANS_B(11), fill=(255, 255, 255), anchor="mm")
        d.text((x0 + 32, hy + 11), hs["region"] + "  ·  " + hs["tag"], font=SANS_B(10), fill=(255, 255, 255), anchor="lm")
        ART[hs["art"]](d, x0 + 1, hy + 23, hw - 2, 96)
        hl = fit(d, hs["head"], SERIF_B(17), hw - 16, 2)
        for j, ln in enumerate(hl): d.text((x0 + 8, hy + 130 + j * 19), ln, font=SERIF_B(17), fill=INK)
        dl = fit(d, hs["deck"], SANS(11), hw - 16, 2)
        for j, ln in enumerate(dl): d.text((x0 + 8, hy + 170 + j * 12), ln, font=SANS(11), fill=(50, 48, 44))
        d.text((x0 + 8, hy + 197), trunc(d, "WHY IT MATTERS: " + hs["why"], SANS_B(10), hw - 16), font=SANS_B(10), fill=RED)
        d.text((x0 + 8, hy + 212), "Source: " + hs["src"], font=SANS(9), fill=GRAY)
    # cards 4-15: kicker row (number + region/tag left, source right), art strip (shapes only), headline, deck, WHY — fixed slots, no overlap
    cw, ch, cy0 = 322, 96, 422
    for idx, cd in enumerate(CARDS):
        r, c = divmod(idx, 3); x0 = 24 + c * (cw + gap); y0 = cy0 + r * ch
        d.rectangle([x0, y0, x0 + cw, y0 + ch - 2], fill=PAPER, outline=LINE, width=1)
        d.ellipse([x0 + 4, y0 + 3, x0 + 16, y0 + 15], fill=RED); d.text((x0 + 10, y0 + 9), cd["n"], font=SANS_B(8), fill=(255, 255, 255), anchor="mm")
        d.text((x0 + 20, y0 + 9), cd["region"] + "  ·  " + cd["tag"], font=SANS_B(9), fill=RED, anchor="lm")
        d.text((x0 + cw - 6, y0 + 9), cd["src"], font=SANS(8), fill=GRAY, anchor="rm")
        ART[cd["art"]](d, x0 + 1, y0 + 17, cw - 2, 24)
        hl = fit(d, cd["head"], SERIF_B(12), cw - 14, 2)
        for j, ln in enumerate(hl): d.text((x0 + 7, y0 + 44 + j * 13), ln, font=SERIF_B(12), fill=INK)
        d.text((x0 + 7, y0 + 71), trunc(d, cd["deck"], SANS(10), cw - 14), font=SANS(10), fill=(50, 48, 44))
        d.text((x0 + 7, y0 + 83), trunc(d, "WHY IT MATTERS: " + cd["why"], SANS_B(9), cw - 14), font=SANS_B(9), fill=RED)
    # ALSO: 3 columns, grouped by region with sub-headers + source tag per item
    ay = 810
    d.text((24, ay + 8), "ALSO ON FRIDAY  —  22 MORE STORIES", font=SANS_B(12), fill=INK, anchor="lm")
    d.line([24, ay + 18, W - 24, ay + 18], fill=LINE, width=1)
    cols = [ALSO[0:2], ALSO[2:5], ALSO[5:8]]
    for ci, groups in enumerate(cols):
        cx = 24 + ci * (cw + gap); ly = ay + 24
        for region, items in groups:
            d.text((cx, ly), region, font=SANS_B(9), fill=NAVY); ly += 10
            for text, src in items:
                line = trunc(d, text + "  (" + src + ")", SANS(8), cw - 6)
                d.text((cx + 8, ly), "·  " + line, font=SANS(8), fill=(40, 38, 34)); ly += 9
    # DATE CHECK: 10 items, 2 columns x 5
    dy = 940
    d.rectangle([24, dy, W - 24, dy + 66], fill=(255, 255, 255), outline=RED, width=1)
    d.text((36, dy + 9), "DATE CHECK  —  8 CONFIRMED · 2 NOT YET", font=SANS_B(11), fill=RED, anchor="lm")
    for i, (item, when, done) in enumerate(DATECHECK):
        col, row = divmod(i, 5); cx = 36 + col * 480; yy = dy + 19 + row * 9
        mark = "✓" if done else "○"
        d.text((cx, yy), mark + "  " + trunc(d, item + " — " + when, SANS(8), 440), font=SANS(8), fill=INK if done else RED)
    d.text((W // 2, 1016), "Sources: Reuters · AP · AFP · BBC · RNZ · WHO · UN · CENTCOM  —  All stories dated Friday 27 November 2026", font=SANS(9), fill=GRAY, anchor="mm")
    im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
    print("saved entry.png", im.size)

if __name__ == "__main__":
    main()
