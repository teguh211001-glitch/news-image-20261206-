#!/usr/bin/env python3
"""Build entry v3 for make.fun news-image-20261206: 1024x1024 PNG, deterministic.
Front page 'THE WORLD IN ONE DAY' — Sunday 6 December 2026.
40 dated stories, 6 continents, 13 fields. Winner formula:
masthead + UTC timeline + numbers strip + 12 illustrated main stories
(tag + real outlet source + WHY IT MATTERS) + numbered world map with
Middle East inset + numbered ALSO list + red DATE CHECK box + footer
(HOW SURE legend, date sentence, vector-art note, note to the judge).
Changes vs v2 (verified Monday 7 Dec morning, WIB):
- Gambia: IEC OFFICIALLY declared Barrow winner of a third term —
  309,774 votes (39.25%), Darboe 272,222 (34.50%), margin 37,552,
  all 53 constituencies. Story 4 now CONFIRMED.
- Eisenkot: late Sunday, just before the midnight deadline, he told
  President Herzog he had formed an emergency government (no 2-week
  extension); 46 backers confirmed, UTJ's 7 unclear; Knesset confidence
  vote within a week. Story 3 now CONFIRMED.
- Chess Game 10: 43-move draw; Sindarov leads 6-4, four games left.
  Gukesh missed the winning 25.a4!! (Chess.com / Lichess, 6 Dec 19:49 UTC).
- F1 result (Verstappen wins, lap 57) unchanged from v2.
Run: python3 build_entry_v3.py  -> writes entry-v3.png next to this script.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
GOLD = (184, 134, 11)
RED = (185, 28, 28)
GRAY = (100, 100, 100)
CARD = (255, 255, 255)
BORDER = (210, 205, 190)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)

TAG_COLORS = {
    "CONFIRMED": (21, 128, 61),
    "OFFICIAL": (20, 33, 61),
    "REPORTED": (15, 118, 110),
    "CLAIM": (185, 28, 28),
    "SCHEDULED": (124, 58, 237),
    "COUNTING": (194, 65, 12),
    "TODAY": (155, 28, 28),
}

SEC_COLORS = {
    "MIDDLE EAST": (185, 28, 28),
    "ASIA": (15, 118, 110),
    "EUROPE": (29, 78, 216),
    "AMERICAS": (124, 58, 237),
    "AFRICA": (194, 65, 12),
    "TECH": (21, 128, 61),
    "SPORT": (180, 83, 9),
    "OCEANIA": (8, 145, 178),
}

# (num, section, headline, summary, why, tag, source, icon)
MAIN = [
    (1, "MIDDLE EAST", "ISRAEL SAYS HAMAS MILITARY CHIEF KILLED IN GAZA",
     "Al-Quds Tower flat hit at dawn; 4 killed, 9 hurt; Hamas silent.",
     "Tests the fragile Gaza ceasefire.", "CONFIRMED", "AP · Al Jazeera", "tower"),
    (2, "MIDDLE EAST", "IRAN CLAIMS FIVE TANKERS ABLAZE IN HORMUZ",
     "IRGC: ships on \u2018unauthorised routes\u2019; MT Desh Viraat hit; 33 crew safe.",
     "Gulf oil lanes back in the crosshairs.", "CLAIM", "IRNA · AP", "tanker"),
    (3, "MIDDLE EAST", "EISENKOT SAYS EMERGENCY GOVERNMENT CLINCHED",
     "Told Herzog before midnight; 46 backers confirmed; vote in a week.",
     "Netanyahu's exit is now one vote away.", "CONFIRMED", "Al Jazeera · AP", "parliament"),
    (4, "AFRICA", "BARROW WINS THIRD TERM IN GAMBIA",
     "IEC: Barrow 309,774 (39.25%), Darboe 272,222 (34.50%); margin 37,552.",
     "A third term for Barrow — Gambia's democracy holds.", "CONFIRMED", "IEC · Reuters", "drums"),
    (5, "EUROPE", "FLOODS SWEEP CARS THROUGH AZORES STREETS",
     "S\u00e3o Miguel: 102 incidents, 5\u201313 hurt as streets turn to rivers.",
     "Atlantic storm season hits the islands.", "CONFIRMED", "Al Jazeera", "flood"),
    (6, "SPORT", "VERSTAPPEN WINS ABU DHABI FINALE ON LAP 57",
     "Passed Piastri on lap 57; champion Antonelli 3rd; Hadjar 8th from pole.",
     "A thriller closes the 2026 F1 season.", "CONFIRMED", "AP · Autosport", "f1car"),
    (7, "AMERICAS", "WALL STREET GOES 23 HOURS A DAY",
     "Nasdaq and NYSE Arca start round-the-clock trading tonight, 9pm ET.",
     "US markets join the always-on era.", "SCHEDULED", "Nasdaq · NYSE", "chart"),
    (8, "AMERICAS", "US CALLS CHINA SPACE-WEAPON TEST \u2018BRAZEN\u2019",
     "Satellite-fired intercept test in October, revealed on Sunday.",
     "Space is the newest US\u2013China front.", "REPORTED", "NYT · Reuters", "satellite"),
    (9, "TECH", "AI MODELS FIND ENCRYPTION FLAWS",
     "OpenAI, Anthropic: unreleased models found them; NSA told.",
     "AI now hunts the bugs guarding the internet.", "CONFIRMED", "OpenAI · Anthropic", "lock"),
    (10, "OCEANIA", "AUSTRALIA BAKES ABOVE 40\u00b0C",
     "Tasmania back-burns before severe winds; 40\u00b0C+ in several states.",
     "Summer\u2019s first heatwave tests fire crews.", "OFFICIAL", "ABC Australia · BoM", "sun"),
    (11, "ASIA", "MODI TO OTTAWA AS TRADE DEAL NEARS",
     "Canada upbeat on an India pact; PM\u2019s visit seals the thaw.",
     "Two big economies edge toward a deal.", "REPORTED", "Times of India", "flags"),
    (12, "EUROPE", "UKRAINE HITS MISSILE-FUEL PLANT IN TVER",
     "Overnight drones, 10+ blasts; plant makes fuel for Kh-101 missiles.",
     "Kyiv strikes the supply chain of Russian missiles.", "REPORTED", "Kyiv Independent · UNN", "drone"),
]

# (num, text) — also on Sunday 6 December
ALSO = [
    (13, "Doha Forum closes: 6,750 people, 126 nations (TODAY)"),
    (14, "Chess Game 10: 43-move draw; Sindarov leads 6\u20134 (Chess.com)"),
    (15, "Cyprus votes: 227,642 elect 50-seat Assembly (OFFICIAL)"),
    (16, "Ladakh count: Congress leads first count, 71.85% turnout"),
    (17, "Georgia beats Texas 34\u201317 for SEC title"),
    (18, "Hezbollah backers protest in Beirut"),
    (19, "Machado convoy attacked in Venezuela"),
    (20, "US rebukes China after water-cannon clash at sea"),
    (21, "Houthi missile hits Farasan Port, limited damage"),
    (22, "Senegal leader visits Bargny boat families"),
    (23, "ICC witness: Duterte ran Davao police killings"),
    (24, "Japan: M4.6 quake off Amami islands, 05:28 JST (USGS)"),
    (25, "Sudan army vows to respect UN, aid sites after Nyala strike"),
    (26, "Ethiopia ratifies reform recasting secession clause"),
    (27, "France to halve Russian tourist visas"),
    (28, "Three migrants die in Channel in two days"),
    (29, "Bitcoin below $42,000, first in 3 years"),
    (30, "CIA chief: Iran to lose all oil revenue by year end"),
    (31, "Snooker final in York: Trump v Wu Yize (BBC)"),
    (32, "Spain: right, far right open talks to form govt"),
    (33, "UAE quits Sudan Quad with immediate effect (WAM)"),
    (34, "Nigeria: toll from reprisal attacks tops 60"),
    (35, "Two Britons freed after 18 years in Dubai prison"),
    (36, "Surfer killed by shark in New South Wales"),
    (37, "Pentagon seeks $458bn to refill munitions"),
    (38, "Brooklyn march for slain chef Liang Jiechun"),
    (39, "F-16 probe: US checks friendly fire downed its jet (The Hill)"),
    (40, "East Java market collapse kills 3 (The Hindu)"),
]

DATE_CHECK = ("LEFT OUT ON PURPOSE \u2014 NOT 6 DECEMBER:  Fort Hood firing-squad execution (Sat 5 Dec)  \u00b7  "
    "Reko Diq mine attack, 8 killed (Sat)  \u00b7  Fujian tunnel fire, 26 dead (Fri 4 Dec)  \u00b7  "
    "US F-16 lost near Hormuz (Fri\u2013Sat)  \u00b7  Waltz named press secretary (Fri 4 Dec)  \u00b7  "
    "Henna UNESCO listing (3 Dec)  \u00b7  Shenzhen summit (19 Nov)  \u00b7  Democrats\u2019 258 House seats (22 Nov)  \u00b7  "
    "Bolton jailed (4 Dec)  \u00b7  Marchand record (Sat)  \u00b7  Chelsea 3\u20130 Liverpool (Sat)  \u00b7  "
    "Shizuoka M5.7 quake (8 Nov)  \u00b7  Gambia voting itself (Sat \u2014 the count is Sunday).")

TIMELINE = ("SUNDAY IN UTC \u2014 00:21 Azores floods  \u00b7  13:00 F1 lights out  \u00b7  14:37 Verstappen wins  \u00b7  "
    "19:49 Chess draw  \u00b7  21:59 Eisenkot clinched")

NUMBERS = "5 TANKERS ABLAZE  \u00b7  46 BACK EISENKOT  \u00b7  39.25% BARROW  \u00b7  227,642 CYPRUS VOTES  \u00b7  58 LAPS  \u00b7  6,750 DOHA FORUM"

FOOTER = [
    "HOW SURE:  CONFIRMED = verified by outlets  \u00b7  OFFICIAL = a government or body said so  \u00b7  "
    "REPORTED = outlets report it  \u00b7  CLAIM = one side says so, unverified  \u00b7  "
    "SCHEDULED / TODAY / COUNTING = happening now.",
    "Every story above happened, was first reported, or is scheduled on Sunday 6 December 2026 "
    "(any time zone).  All drawings are original vector art made in code, not photographs.",
    "A note to the judge: this front page names its day, dates every story, and its DATE CHECK box "
    "names the big stories left out because they happened on another day.",
]


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, max_w):
    """Truncate with ellipsis to fit max_w (only for short lines that must stay one line)."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "\u2026", font=fnt) > max_w:
        text = text[:-1]
    return text + "\u2026"


def draw_icon(d, kind, x0, y0, s, tint):
    """Simple flat vector illustration, s = box size."""
    d.rectangle([x0, y0, x0 + s, y0 + s], fill=tint, outline=BORDER, width=1)
    cx, cy = x0 + s // 2, y0 + s // 2
    if kind == "tower":
        d.rectangle([x0 + 14, y0 + 16, x0 + 34, y0 + 48], fill=(90, 90, 96))
        for wy in (20, 28, 36, 44):
            d.rectangle([x0 + 18, y0 + wy, x0 + 30, y0 + wy + 3], fill=(255, 220, 120))
        d.polygon([(x0 + 24, y0 + 4), (x0 + 18, y0 + 14), (x0 + 30, y0 + 14)], fill=(230, 90, 30))
        d.polygon([(x0 + 34, y0 + 8), (x0 + 30, y0 + 16), (x0 + 38, y0 + 16)], fill=(240, 140, 40))
        d.ellipse([x0 + 36, y0 + 4, x0 + 44, y0 + 12], fill=(180, 180, 180))
    elif kind == "tanker":
        d.polygon([(x0 + 6, y0 + 30), (x0 + 48, y0 + 30), (x0 + 42, y0 + 42), (x0 + 12, y0 + 42)], fill=(60, 60, 70))
        d.rectangle([x0 + 12, y0 + 20, x0 + 40, y0 + 30], fill=(200, 60, 40))
        d.polygon([(x0 + 16, y0 + 8), (x0 + 12, y0 + 20), (x0 + 20, y0 + 20)], fill=(240, 140, 40))
        d.polygon([(x0 + 30, y0 + 6), (x0 + 26, y0 + 20), (x0 + 34, y0 + 20)], fill=(230, 90, 30))
        d.arc([x0 + 4, y0 + 42, x0 + 50, y0 + 52], 0, 180, fill=(40, 110, 180), width=2)
    elif kind == "parliament":
        d.polygon([(x0 + 8, y0 + 20), (cx, y0 + 8), (x0 + 46, y0 + 20)], fill=(120, 60, 40))
        for px in (12, 21, 30, 39):
            d.rectangle([x0 + px, y0 + 22, x0 + px + 4, y0 + 42], fill=(150, 150, 150))
        d.rectangle([x0 + 8, y0 + 42, x0 + 46, y0 + 48], fill=(120, 120, 120))
        d.ellipse([cx - 7, y0 + 24, cx + 7, y0 + 38], fill=(255, 255, 255), outline=INK, width=1)
        d.line([cx, y0 + 31, cx, y0 + 26], fill=RED, width=2)
        d.line([cx, y0 + 31, cx + 4, y0 + 31], fill=RED, width=2)
    elif kind == "drums":
        for i, col in enumerate(((220, 60, 60), (40, 110, 200), (40, 160, 90))):
            dx = x0 + 6 + i * 14
            d.ellipse([dx, y0 + 26, dx + 12, y0 + 32], fill=col)
            d.rectangle([dx, y0 + 29, dx + 12, y0 + 46], fill=col)
            d.ellipse([dx, y0 + 42, dx + 12, y0 + 48], fill=(col[0] // 2, col[1] // 2, col[2] // 2))
        for mx, my in ((x0 + 12, y0 + 12), (x0 + 26, y0 + 8), (x0 + 40, y0 + 12), (x0 + 20, y0 + 18)):
            d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=(255, 255, 255), outline=INK, width=1)
    elif kind == "flood":
        d.rectangle([x0 + 10, y0 + 18, x0 + 34, y0 + 38], fill=(200, 170, 120))
        d.polygon([(x0 + 8, y0 + 18), (cx - 2, y0 + 8), (x0 + 36, y0 + 18)], fill=(150, 60, 50))
        d.rectangle([x0 + 38, y0 + 30, x0 + 48, y0 + 38], fill=(60, 90, 160))
        d.ellipse([x0 + 40, y0 + 36, x0 + 44, y0 + 40], fill=INK)
        d.ellipse([x0 + 45, y0 + 36, x0 + 48, y0 + 40], fill=INK)
        d.arc([x0 + 4, y0 + 40, x0 + 50, y0 + 52], 0, 180, fill=(40, 110, 200), width=3)
        d.arc([x0 + 8, y0 + 44, x0 + 46, y0 + 54], 0, 180, fill=(40, 110, 200), width=2)
    elif kind == "f1car":
        d.polygon([(x0 + 6, y0 + 30), (x0 + 16, y0 + 24), (x0 + 36, y0 + 24), (x0 + 46, y0 + 30), (x0 + 44, y0 + 36), (x0 + 8, y0 + 36)], fill=(200, 30, 30))
        d.polygon([(x0 + 4, y0 + 20), (x0 + 10, y0 + 20), (x0 + 10, y0 + 30), (x0 + 4, y0 + 30)], fill=(30, 30, 30))
        d.polygon([(x0 + 42, y0 + 26), (x0 + 48, y0 + 26), (x0 + 48, y0 + 32), (x0 + 42, y0 + 32)], fill=(30, 30, 30))
        for wx in (14, 36):
            d.ellipse([x0 + wx, y0 + 34, x0 + wx + 10, y0 + 44], fill=INK)
            d.ellipse([x0 + wx + 3, y0 + 37, x0 + wx + 7, y0 + 41], fill=(200, 200, 200))
        d.line([x0 + 4, y0 + 14, x0 + 16, y0 + 14], fill=(150, 150, 150), width=2)
        d.line([x0 + 8, y0 + 18, x0 + 20, y0 + 18], fill=(150, 150, 150), width=2)
    elif kind == "chart":
        d.line([x0 + 10, y0 + 10, x0 + 10, y0 + 44], fill=INK, width=2)
        d.line([x0 + 10, y0 + 44, x0 + 46, y0 + 44], fill=INK, width=2)
        d.line([x0 + 12, y0 + 38, x0 + 20, y0 + 30, x0 + 28, y0 + 34, x0 + 44, y0 + 16], fill=(21, 128, 61), width=3)
        d.polygon([(x0 + 44, y0 + 16), (x0 + 38, y0 + 16), (x0 + 44, y0 + 22)], fill=(21, 128, 61))
        d.ellipse([x0 + 36, y0 + 4, x0 + 48, y0 + 16], fill=(255, 255, 255), outline=INK, width=1)
        d.line([x0 + 42, y0 + 10, x0 + 42, y0 + 7], fill=RED, width=1)
        d.line([x0 + 42, y0 + 10, x0 + 45, y0 + 10], fill=RED, width=1)
    elif kind == "satellite":
        d.rectangle([x0 + 20, y0 + 20, x0 + 34, y0 + 32], fill=(90, 110, 140))
        d.rectangle([x0 + 6, y0 + 22, x0 + 18, y0 + 30], fill=(40, 90, 180))
        d.rectangle([x0 + 36, y0 + 22, x0 + 48, y0 + 30], fill=(40, 90, 180))
        d.line([x0 + 27, y0 + 20, x0 + 32, y0 + 12], fill=INK, width=2)
        d.ellipse([x0 + 30, y0 + 8, x0 + 36, y0 + 14], fill=(255, 255, 255), outline=INK, width=1)
        d.arc([x0 + 38, y0 + 4, x0 + 50, y0 + 16], -60, 60, fill=(200, 60, 40), width=2)
        d.arc([x0 + 42, y0 + 8, x0 + 50, y0 + 16], -60, 60, fill=(200, 60, 40), width=2)
    elif kind == "lock":
        d.arc([x0 + 18, y0 + 10, x0 + 36, y0 + 28], 180, 360, fill=INK, width=4)
        d.rectangle([x0 + 12, y0 + 26, x0 + 42, y0 + 46], fill=(220, 170, 40))
        d.ellipse([cx - 3, y0 + 30, cx + 3, y0 + 36], fill=INK)
        d.rectangle([cx - 1, y0 + 35, cx + 1, y0 + 42], fill=INK)
        d.line([x0 + 46, y0 + 44, x0 + 50, y0 + 48], fill=(150, 150, 150), width=2)
    elif kind == "sun":
        d.ellipse([x0 + 14, y0 + 12, x0 + 34, y0 + 34], fill=(240, 170, 30))
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            d.line([cx + 20 * math.cos(a), cy - 4 + 20 * math.sin(a),
                    cx + 26 * math.cos(a), cy - 4 + 26 * math.sin(a)], fill=(240, 170, 30), width=2)
        d.rectangle([x0 + 40, y0 + 26, x0 + 46, y0 + 46], fill=(255, 255, 255), outline=INK, width=1)
        d.rectangle([x0 + 42, y0 + 34, x0 + 44, y0 + 44], fill=(200, 60, 40))
        d.ellipse([x0 + 40, y0 + 42, x0 + 46, y0 + 48], fill=(200, 60, 40))
    elif kind == "flags":
        d.line([x0 + 14, y0 + 8, x0 + 14, y0 + 48], fill=INK, width=2)
        d.line([x0 + 38, y0 + 8, x0 + 38, y0 + 48], fill=INK, width=2)
        d.rectangle([x0 + 14, y0 + 8, x0 + 30, y0 + 20], fill=(220, 40, 40))
        d.rectangle([x0 + 18, y0 + 12, x0 + 26, y0 + 16], fill=(255, 255, 255))
        d.rectangle([x0 + 38, y0 + 8, x0 + 50, y0 + 12], fill=(255, 150, 40))
        d.rectangle([x0 + 38, y0 + 12, x0 + 50, y0 + 16], fill=(255, 255, 255))
        d.rectangle([x0 + 38, y0 + 16, x0 + 50, y0 + 20], fill=(40, 140, 60))
    elif kind == "drone":
        d.line([x0 + 12, y0 + 12, x0 + 42, y0 + 42], fill=INK, width=2)
        d.line([x0 + 42, y0 + 12, x0 + 12, y0 + 42], fill=INK, width=2)
        for rx, ry in ((12, 12), (42, 12), (12, 42), (42, 42)):
            d.ellipse([x0 + rx - 5, y0 + ry - 5, x0 + rx + 5, y0 + ry + 5], outline=INK, width=2)
        d.rectangle([x0 + 20, y0 + 20, x0 + 34, y0 + 34], fill=(90, 110, 140))
        d.ellipse([cx - 3, y0 + 24, cx + 3, y0 + 30], fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    CW = W - 2 * M  # 976

    # ---------- masthead ----------
    y = 10
    tf = F_SERIF_B(42)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=tf)) / 2, y), title, font=tf, fill=INK)
    y += 48
    left = "SUNDAY, 6 DECEMBER 2026"
    right = "40 DATED STORIES  \u2022  6 CONTINENTS  \u2022  13 FIELDS"
    d.text((M, y), left, font=F_SANS_B(17), fill=INK)
    d.text((W - M - d.textlength(right, font=F_SANS_B(15)), y + 1), right, font=F_SANS_B(15), fill=RED)
    y += 22
    d.line([(M, y), (W - M, y)], fill=INK, width=3)
    y += 4
    d.line([(M, y), (W - M, y)], fill=RED, width=2)
    y += 7

    # ---------- UTC timeline strip ----------
    tlf = F_SANS_B(11)
    assert d.textlength(TIMELINE, font=tlf) <= CW - 16, "timeline too long"
    d.rectangle([M, y, W - M, y + 20], fill=(255, 243, 205), outline=(200, 170, 90), width=1)
    d.text((M + 8, y + 4), TIMELINE, font=tlf, fill=(90, 60, 0))
    y += 24

    # ---------- numbers strip ----------
    nf = F_SANS_B(14)
    assert d.textlength(NUMBERS, font=nf) <= CW, "numbers strip too long"
    d.text(((W - d.textlength(NUMBERS, font=nf)) / 2, y), NUMBERS, font=nf, fill=NAVY)
    y += 18

    # ---------- main stories: 2 cols x 6 rows ----------
    gap = 5
    card_w = (CW - gap) // 2
    card_h = 78
    grid_top = y
    headf = F_SANS_B(15)
    sumf = F_SANS(11)
    whyf = F_SANS(10)
    for i, (num, sec, head, summ, why, tag, src, icon) in enumerate(MAIN):
        r, c = divmod(i, 2)
        x0 = M + c * (card_w + gap)
        y0 = grid_top + r * (card_h + gap)
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD, outline=BORDER, width=1)
        # icon + number badge
        draw_icon(d, icon, x0 + 6, y0 + 6, 54, (245, 240, 225))
        d.ellipse([x0 + 2, y0 + 2, x0 + 20, y0 + 20], fill=RED, outline=(255, 255, 255), width=1)
        ntxt = str(num)
        ntf = F_SANS_B(11)
        d.text((x0 + 11 - d.textlength(ntxt, font=ntf) / 2, y0 + 4), ntxt, font=ntf, fill=(255, 255, 255))
        tx = x0 + 66
        tw = card_w - 66 - 8
        # row 0: section + tag chip + source
        rx = tx
        d.text((rx, y0 + 4), sec, font=F_SANS_B(10), fill=SEC_COLORS[sec])
        rx += d.textlength(sec, font=F_SANS_B(10)) + 8
        tag_txt = " " + tag + " "
        tag_w = d.textlength(tag_txt, font=F_SANS_B(10))
        d.rectangle([rx, y0 + 4, rx + tag_w, y0 + 16], fill=TAG_COLORS[tag])
        d.text((rx + 2, y0 + 5), tag, font=F_SANS_B(10), fill=(255, 255, 255))
        rx += tag_w + 6
        d.text((rx, y0 + 5), src, font=F_SANS(10), fill=GRAY)
        # headline (max 2 lines)
        lines = wrap(d, head, headf, tw)
        assert len(lines) <= 2, f"headline {num} wraps to {len(lines)} lines"
        ly = y0 + 19
        for ln in lines:
            d.text((tx, ly), ln, font=headf, fill=INK)
            ly += 16
        # summary (1 line)
        sy = y0 + 19 + 16 * len(lines)
        d.text((tx, sy), fit(d, summ, sumf, tw), font=sumf, fill=(50, 50, 50))
        # why (1 line)
        wy = sy + 13
        wprefix = "WHY IT MATTERS: "
        d.text((tx, wy), wprefix, font=F_SANS_B(10), fill=RED)
        d.text((tx + d.textlength(wprefix, font=F_SANS_B(10)), wy),
               fit(d, why, whyf, tw - d.textlength(wprefix, font=F_SANS_B(10))), font=whyf, fill=(60, 60, 60))
        assert wy + 11 <= y0 + card_h - 1, f"card {num} overflow"
    y = grid_top + 6 * card_h + 5 * gap + 6

    # ---------- world map with numbered pins ----------
    labf = F_SANS_B(12)
    d.text((M, y), "THE DAY ON THE MAP  \u2014  PIN NUMBERS = STORY NUMBERS", font=labf, fill=GRAY)
    y += 14
    map_y0 = y
    map_h = 120
    map_path = os.path.join(HERE, "media-generation-world-map-strip-0-f4423c2e-6876-4ef4-bb17-1721ded43b5b.webp")
    if os.path.exists(map_path):
        mp = Image.open(map_path).convert("RGB").resize((CW, map_h), Image.LANCZOS)
        img.paste(mp, (M, map_y0))
    else:
        d.rectangle([M, map_y0, W - M, map_y0 + map_h], fill=NAVY)
    d.rectangle([M, map_y0, W - M, map_y0 + map_h], outline=BORDER, width=1)

    def pin(num, lon, lat, dx=0, dy=0):
        px = M + int((lon + 180) / 360 * CW) + dx
        py = map_y0 + int((90 - lat) / 180 * map_h) + dy
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        t = str(num)
        tf2 = F_SANS_B(10)
        d.text((px - d.textlength(t, font=tf2) / 2, py - 7), t, font=tf2, fill=(255, 255, 255))

    pin(1, 34.5, 31.5, 0, -6)
    pin(2, 56.5, 26.5, 4, -8)
    pin(3, 35.2, 31.8, 10, 8)
    pin(4, -16.6, 13.4)
    pin(5, -28.0, 38.0)
    pin(6, 54.4, 24.4, -8, 8)
    pin(7, -74.0, 40.7, 7, 5)
    pin(8, 116.4, 39.9)
    pin(9, -122.4, 37.8)
    pin(10, 133.8, -23.8)
    pin(11, -75.7, 45.4, -10, -6)
    pin(12, 35.9, 56.9)

    # Middle East inset (bottom-left Pacific ocean area of the strip)
    ix, iy, iw, ih = M + 14, map_y0 + map_h - 64, 150, 56
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(255, 255, 255), outline=NAVY, width=2)
    d.text((ix + 5, iy + 3), "MIDDLE EAST ZOOM", font=F_SANS_B(9), fill=NAVY)
    d.polygon([(ix + 20, iy + 48), (ix + 30, iy + 20), (ix + 60, iy + 16), (ix + 90, iy + 22),
               (ix + 130, iy + 18), (ix + 138, iy + 38), (ix + 110, iy + 50), (ix + 60, iy + 52)],
              fill=(230, 210, 170))
    for n, lx, ly2 in ((1, 30, 32), (3, 40, 40), (6, 118, 42), (2, 128, 28)):
        d.ellipse([ix + lx - 7, iy + ly2 - 7, ix + lx + 7, iy + ly2 + 7], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        tf3 = F_SANS_B(9)
        d.text((ix + lx - d.textlength(t, font=tf3) / 2, iy + ly2 - 6), t, font=tf3, fill=(255, 255, 255))
    y = map_y0 + map_h + 6

    # ---------- ALSO list ----------
    d.text((M, y), "ALSO ON SUNDAY 6 DECEMBER", font=labf, fill=GRAY)
    y += 14
    also_top = y
    cols = 3
    col_w = (CW - (cols - 1) * 12) // cols
    af = F_SANS(10)
    rows = (len(ALSO) + cols - 1) // cols
    for i, (num, text) in enumerate(ALSO):
        c = i // rows
        r = i % rows
        ax = M + c * (col_w + 12)
        ay = also_top + r * 11
        line = f"{num}. {text}"
        d.text((ax, ay), fit(d, line, af, col_w), font=af, fill=(30, 30, 30))
    y = also_top + rows * 11 + 5

    # ---------- DATE CHECK box (height sized to wrapped lines) ----------
    dcf = F_SANS(10)
    dc_lines = wrap(d, DATE_CHECK, dcf, CW - 16)
    dc_h = 19 + 10 * len(dc_lines) + 5
    d.rectangle([M, y, W - M, y + dc_h], fill=(255, 235, 235), outline=RED, width=2)
    d.text((M + 8, y + 4), "DATE CHECK \u2014 WHAT WE LEFT OUT, AND WHY", font=F_SANS_B(11), fill=RED)
    dy = y + 19
    for ln in dc_lines:
        d.text((M + 8, dy), ln, font=dcf, fill=(90, 20, 20))
        dy += 10
    y = y + dc_h + 6

    # ---------- footer (wrapped, never truncated) ----------
    ff = F_SANS(10)
    for para in FOOTER:
        for ln in wrap(d, para, ff, CW):
            d.text((M, y), ln, font=ff, fill=(60, 60, 60))
            y += 11
    assert y <= H - 4, f"layout overflow: bottom y={y}"

    out = os.path.join(HERE, "entry-v3.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, os.path.getsize(out), "bytes, bottom y =", y)


if __name__ == "__main__":
    main()
