#!/usr/bin/env python3
"""Render 'The Day in Panels' — 28 November 2026 world news, storyboard style.

One dense 1024x1024 comic storyboard: every story is a panel with a drawn
icon and a speech-bubble kicker; panels sized by story weight; gutters read
as a timeline running left-to-right, top-to-bottom. Deterministic: two runs
produce byte-identical output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (255, 248, 231)
INK = (26, 26, 26)
PANEL = (255, 255, 255)
PANEL_ALT = (255, 252, 244)
BUBBLE = (255, 241, 204)
FOOTER_BG = (26, 26, 26)

REGION_COLORS = {
    "Asia": (198, 40, 40),
    "Middle East": (230, 126, 34),
    "Europe": (41, 98, 168),
    "Africa": (46, 139, 87),
    "North America": (123, 63, 167),
    "South America": (0, 137, 123),
    "Oceania": (176, 141, 0),
    "Global": (96, 96, 96),
}
REGION_SHORT = {
    "Asia": "ASIA", "Middle East": "MIDEAST", "Europe": "EUROPE",
    "Africa": "AFRICA", "North America": "N. AMERICA",
    "South America": "S. AMERICA", "Oceania": "OCEANIA", "Global": "GLOBAL",
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


# (headline, kicker, region, icon)
STORIES = [
    ("Kunar school blast kills 7 students", "7 dead, ~100 hurt at depot", "Asia", "blast"),
    ("Russia: 1,246 drones downed overnight", "Record claim; Kyiv offers ceasefire", "Europe", "drone"),
    ("Houthi missile at Riyadh shot down", "3rd weapon type in 72 hours", "Middle East", "missile"),
    ("Israeli strike kills 2 MSF staff in Gaza", "MSF Gaza toll reaches 17", "Middle East", "cross"),
    ("Labor loses Victoria after 12 years", "Liberal Jess Wilson wins landslide", "Oceania", "vote"),
    ("Taiwan votes; China sends 33 warplanes", "KMT holds Taipei, New Taipei", "Asia", "vote"),
    ("Spain votes Sunday; the right ahead", "Snap election, PP + Vox lead polls", "Europe", "vote"),
    ("Germany passes record \u20ac556bn budget", "\u20ac210bn new debt; defence, infra", "Europe", "chart"),
    ("Cult leader Mackenzie guilty of 123 deaths", "Shakahola fasting tragedy", "Africa", "gavel"),
    ("Peru helicopter crash kills 8", "VRAEM rescue mission ends in tragedy", "South America", "heli"),
    ("Myanmar airstrike on school kills 30", "Infant among dead in Magway", "Asia", "blast"),
    ("US disables tanker in Iran blockade", "Pacific Archer seized in Gulf", "Middle East", "ship"),
    ("EU budget talks collapse", "\u20ac45bn Ukraine loan left hanging", "Europe", "chart"),
    ("Senegal reclaim AFCON title", "CAS overturns CAF decision", "Africa", "trophy"),
    ("DR Congo Ebola passes 12,000 cases", "5,904 dead across 8 provinces", "Africa", "virus"),
    ("Argentina bans money-printing", "Milei's anti-inflation pillar", "South America", "chart"),
    ("Tribunal rejects Falklands oil bid", "ITLOS votes 18\u20133 for UK", "South America", "oil"),
    ("Lula picks Trabuco as finance chief", "Real falls 1.65% on the news", "South America", "chart"),
    ("El Ni\u00f1o floods hit Peru and Ecuador", "Cities submerged, rivers overflow", "South America", "rain"),
    ("Canada upholds Quebec symbols ban", "Top court rules 6\u20131 on Bill 21", "North America", "gavel"),
    ("Trump calls GDP figures \u201cfake\u201d", "Demands Commerce Dept probe", "North America", "chart"),
    ("Black Friday online sales top $13bn", "$9.7bn by 6:30pm, up 12.8%", "North America", "cart"),
    ("US trade deficit widens on AI imports", "Imports hit a record high", "North America", "chart"),
    ("Macy's 100th parade marches a day late", "Storm-delayed, finally marches", "North America", "parade"),
    ("Stocks' best week in over a year", "S&P +5.6%; Nvidia +31.5% in a day", "Global", "chart"),
    ("BepiColombo reaches Mercury orbit", "8-year trip; glitch cuts braking", "Global", "rocket"),
    ("Measles deaths at historic low", "But 59 countries face outbreaks", "Global", "virus"),
    ("UN warns hunger will deepen", "16 regions at risk as aid is cut", "Global", "wheat"),
    ("N. Korea hackers launder $6.3bn crypto", "One of the largest laundering ops", "Asia", "hack"),
    ("Hackers breach USAF Cloud One", "Pentagon denies cyberattack", "North America", "hack"),
    ("Iranian drone kills 2 Italians in Kuwait", "Italy blames Tehran; Iran denies", "Middle East", "drone"),
    ("Saudi strikes hit Sanaa; 11 dead in Taiz", "Power plant ablaze in Mokha", "Middle East", "blast"),
    ("South Sudan voter sign-up closes", "First elections since independence", "Africa", "vote"),
    ("First generic HIV jabs reach Zambia", "Twice-yearly lenacapavir lands", "Africa", "cross"),
    ("Guinea-Bissau junta delays vote to 2028", "Transition extended again", "Africa", "vote"),
    ("IS attack kills 13 guards in Niger", "Toll feared as high as 32", "Africa", "blast"),
    ("Cairo tanker fire kills 31", "Ring-road inferno; toll later 32", "Africa", "blast"),
    ("NZ coalition one seat short", "Hung parliament; centrists hold key", "Oceania", "vote"),
    ("Australia drops Nathan Lyon", "Pace-heavy NZ squads named", "Oceania", "trophy"),
    ("Italy reach 4th straight Davis Cup final", "Musetti stars in 2\u20131 win", "Europe", "trophy"),
]

# rows: list of (story_index, column_span) with heights
ROWS = [
    ([(0, 2), (1, 2)], 114),
    ([(2, 1), (3, 1), (4, 1), (5, 1)], 98),
    ([(6, 1), (7, 1), (8, 1), (9, 1)], 70),
    ([(10, 1), (11, 1), (12, 1), (13, 1)], 70),
    ([(14, 1), (15, 1), (16, 1), (17, 1)], 70),
    ([(18, 1), (19, 1), (20, 1), (21, 1)], 70),
    ([(22, 1), (23, 1), (24, 1), (25, 1)], 70),
    ([(26, 1), (27, 1), (28, 1), (29, 1)], 70),
    ([(30, 1), (31, 1), (32, 1), (33, 1)], 70),
    ([(34, 1), (35, 1), (36, 1), (37, 1)], 70),
    ([(38, 2), (39, 2)], 82),
]


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, s, color):
    """Draw a simple pictogram centred at (cx, cy), size s."""
    u = s / 10.0
    if kind == "blast":
        pts = []
        for i in range(16):
            r = s * 0.5 if i % 2 == 0 else s * 0.22
            a = 3.14159 * i / 8
            pts.append((cx + r * 0.95 * (1 if i % 4 < 2 else -1) * abs(__import__("math").cos(a)) * 0 + r * __import__("math").cos(a),
                        cy + r * __import__("math").sin(a)))
        d.polygon(pts, fill=color)
        d.ellipse([cx - 1.6 * u, cy - 1.6 * u, cx + 1.6 * u, cy + 1.6 * u], fill=PAPER)
    elif kind == "drone":
        d.rectangle([cx - 3 * u, cy - 1 * u, cx + 3 * u, cy + 1 * u], fill=color)
        for dx, dy in ((-3, -2), (3, -2), (-3, 2), (3, 2)):
            d.ellipse([cx + dx * u - 1.4 * u, cy + dy * u - 1.4 * u,
                       cx + dx * u + 1.4 * u, cy + dy * u + 1.4 * u], outline=color, width=max(1, int(u)))
    elif kind == "missile":
        d.polygon([(cx - 4 * u, cy + 1 * u), (cx + 1 * u, cy - 4 * u),
                   (cx + 4 * u, cy + 1 * u), (cx + 1 * u, cy + 1 * u)], fill=color)
        d.polygon([(cx - 4 * u, cy + 1 * u), (cx - 5 * u, cy + 3.5 * u),
                   (cx - 2 * u, cy + 2.5 * u)], fill=color)
        d.polygon([(cx + 4 * u, cy + 1 * u), (cx + 5 * u, cy + 3.5 * u),
                   (cx + 2 * u, cy + 2.5 * u)], fill=color)
    elif kind == "cross":
        d.rectangle([cx - 1.4 * u, cy - 4 * u, cx + 1.4 * u, cy + 4 * u], fill=color)
        d.rectangle([cx - 4 * u, cy - 1.4 * u, cx + 4 * u, cy + 1.4 * u], fill=color)
    elif kind == "vote":
        d.rectangle([cx - 3.5 * u, cy - 1 * u, cx + 3.5 * u, cy + 4 * u], outline=color, width=max(1, int(u)))
        d.rectangle([cx - 3.5 * u, cy - 2.5 * u, cx + 3.5 * u, cy - 1 * u], fill=color)
        d.line([cx - 2 * u, cy + 1 * u, cx - 0.5 * u, cy + 2.5 * u, cx + 2.5 * u, cy - 1 * u],
               fill=color, width=max(1, int(1.2 * u)))
    elif kind == "chart":
        d.line([cx - 4 * u, cy + 4 * u, cx + 4 * u, cy + 4 * u], fill=color, width=max(1, int(u)))
        d.line([cx - 4 * u, cy + 4 * u, cx - 4 * u, cy - 4 * u], fill=color, width=max(1, int(u)))
        for i, h in enumerate((-2, 0, 2.5, 4)):
            x = cx - 3 * u + i * 2 * u
            d.rectangle([x, cy - h * u, x + 1.4 * u, cy + 3.5 * u], fill=color)
    elif kind == "gavel":
        d.rectangle([cx - 3.5 * u, cy - 4 * u, cx + 3.5 * u, cy - 1.5 * u], fill=color)
        d.line([cx, cy - 1.5 * u, cx + 2.5 * u, cy + 4 * u], fill=color, width=max(1, int(1.4 * u)))
        d.line([cx - 4 * u, cy + 4 * u, cx + 4 * u, cy + 4 * u], fill=color, width=max(1, int(1.2 * u)))
    elif kind == "heli":
        d.ellipse([cx - 2.5 * u, cy - 0.5 * u, cx + 2.5 * u, cy + 2.5 * u], fill=color)
        d.line([cx - 5 * u, cy - 1.5 * u, cx + 5 * u, cy - 1.5 * u], fill=color, width=max(1, int(1.2 * u)))
        d.line([cx + 2 * u, cy, cx + 4.5 * u, cy - 2 * u], fill=color, width=max(1, int(u)))
    elif kind == "ship":
        d.polygon([(cx - 4 * u, cy + 1 * u), (cx + 4 * u, cy + 1 * u),
                   (cx + 3 * u, cy + 3.5 * u), (cx - 3 * u, cy + 3.5 * u)], fill=color)
        d.rectangle([cx - 1 * u, cy - 3.5 * u, cx + 1 * u, cy + 1 * u], fill=color)
        d.line([cx - 4 * u, cy + 4.5 * u, cx + 4 * u, cy + 4.5 * u], fill=color, width=max(1, int(u)))
    elif kind == "trophy":
        d.polygon([(cx - 2 * u, cy - 4 * u), (cx + 2 * u, cy - 4 * u),
                   (cx + 1.2 * u, cy), (cx - 1.2 * u, cy)], fill=color)
        d.line([cx - 2 * u, cy - 3 * u, cx - 3.5 * u, cy - 1 * u], fill=color, width=max(1, int(u)))
        d.line([cx + 2 * u, cy - 3 * u, cx + 3.5 * u, cy - 1 * u], fill=color, width=max(1, int(u)))
        d.rectangle([cx - 0.8 * u, cy, cx + 0.8 * u, cy + 2.5 * u], fill=color)
        d.rectangle([cx - 2 * u, cy + 2.5 * u, cx + 2 * u, cy + 4 * u], fill=color)
    elif kind == "virus":
        d.ellipse([cx - 2.2 * u, cy - 2.2 * u, cx + 2.2 * u, cy + 2.2 * u], fill=color)
        for a in range(0, 360, 45):
            import math
            r = math.radians(a)
            d.line([cx + 2.2 * u * math.cos(r), cy + 2.2 * u * math.sin(r),
                    cx + 4 * u * math.cos(r), cy + 4 * u * math.sin(r)],
                   fill=color, width=max(1, int(u)))
    elif kind == "oil":
        d.polygon([(cx, cy - 4 * u), (cx + 3 * u, cy + 1 * u), (cx - 3 * u, cy + 1 * u)], fill=color)
        d.ellipse([cx - 2.6 * u, cy + 0.5 * u, cx + 2.6 * u, cy + 4 * u], fill=color)
    elif kind == "rain":
        d.ellipse([cx - 3.5 * u, cy - 3.5 * u, cx - 0.5 * u, cy - 0.5 * u], fill=color)
        d.ellipse([cx - 0.5 * u, cy - 3 * u, cx + 3.5 * u, cy + 0.5 * u], fill=color)
        for dx in (-2, 0, 2):
            d.line([cx + dx * u, cy + 1.5 * u, cx + (dx - 0.7) * u, cy + 4 * u],
                   fill=color, width=max(1, int(u)))
    elif kind == "cart":
        d.rectangle([cx - 3.5 * u, cy - 2.5 * u, cx + 3.5 * u, cy + 1 * u], outline=color, width=max(1, int(u)))
        d.ellipse([cx - 2 * u, cy + 2 * u, cx - 0.5 * u, cy + 3.5 * u], fill=color)
        d.ellipse([cx + 1 * u, cy + 2 * u, cx + 2.5 * u, cy + 3.5 * u], fill=color)
    elif kind == "parade":
        d.ellipse([cx - 3 * u, cy - 3 * u, cx + 3 * u, cy + 1 * u], outline=color, width=max(1, int(u)))
        d.line([cx - 1 * u, cy + 1 * u, cx - 1 * u, cy + 4 * u], fill=color, width=max(1, int(u)))
        d.line([cx + 1 * u, cy + 1 * u, cx + 1 * u, cy + 4 * u], fill=color, width=max(1, int(u)))
        d.polygon([(cx, cy - 4.5 * u), (cx + 1.5 * u, cy - 2.5 * u), (cx, cy - 2.5 * u)], fill=color)
    elif kind == "rocket":
        d.polygon([(cx, cy - 4.5 * u), (cx + 2 * u, cy - 0.5 * u),
                   (cx - 2 * u, cy - 0.5 * u)], fill=color)
        d.rectangle([cx - 2 * u, cy - 0.5 * u, cx + 2 * u, cy + 2.5 * u], fill=color)
        d.polygon([(cx - 2 * u, cy + 2.5 * u), (cx - 3.5 * u, cy + 4 * u), (cx - 2 * u, cy + 3 * u)], fill=color)
        d.polygon([(cx + 2 * u, cy + 2.5 * u), (cx + 3.5 * u, cy + 4 * u), (cx + 2 * u, cy + 3 * u)], fill=color)
    elif kind == "wheat":
        d.line([cx, cy - 4 * u, cx, cy + 4 * u], fill=color, width=max(1, int(u)))
        for i in range(3):
            y = cy - 3 * u + i * 2 * u
            d.ellipse([cx - 1.6 * u, y, cx, y + 1.6 * u], fill=color)
            d.ellipse([cx, y, cx + 1.6 * u, y + 1.6 * u], fill=color)
    elif kind == "hack":
        d.rectangle([cx - 3.5 * u, cy - 2.5 * u, cx + 3.5 * u, cy + 3 * u], outline=color, width=max(1, int(u)))
        hfnt = font("DejaVuSansMono-Bold.ttf", max(6, int(3.2 * u)))
        htxt = "</>"
        d.text((cx - d.textlength(htxt, font=hfnt) / 2, cy - 2.6 * u), htxt, font=hfnt, fill=color)
    else:
        d.ellipse([cx - 3 * u, cy - 3 * u, cx + 3 * u, cy + 3 * u], outline=color, width=max(1, int(u)))


def draw_bubble(d, x, y, w, h, text, fnt, color):
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=BUBBLE, outline=INK, width=1)
    d.polygon([(x + 8, y + h - 1), (x + 4, y + h + 4), (x + 14, y + h - 1)], fill=BUBBLE, outline=INK)
    d.text((x + 7, y + (h - fnt.size) // 2 - 1), text, font=fnt, fill=INK)


def draw_panel(d, x, y, w, h, idx, span):
    headline, kicker, region, icon = STORIES[idx]
    color = REGION_COLORS[region]
    fill = PANEL if idx % 2 == 0 else PANEL_ALT
    d.rounded_rectangle([x, y, x + w - 1, y + h - 1], radius=5, fill=fill, outline=INK, width=2)
    # region colour strip
    d.rounded_rectangle([x + 2, y + 2, x + w - 3, y + 7], radius=2, fill=color)
    # number badge
    bx, by = x + 7, y + 12
    d.ellipse([bx, by, bx + 18, by + 18], fill=INK)
    num = str(idx + 1)
    nf = font("DejaVuSans-Bold.ttf", 10 if len(num) < 2 else 9)
    tw = d.textlength(num, font=nf)
    d.text((bx + (18 - tw) / 2, by + 3), num, font=nf, fill=(255, 255, 255))

    if span == 2 and h >= 100:
        # big panel: icon left, headline right, bubble bottom
        icon_cx, icon_cy, isz = x + 62, y + h // 2 - 4, 56 if h >= 110 else 44
        draw_icon(d, icon, icon_cx, icon_cy, isz, color)
        tx = x + 100
        twd = x + w - 10 - tx
        hf = font("DejaVuSans-Bold.ttf", 17 if h >= 110 else 15)
        lines = wrap(d, headline, hf, twd)[:3]
        ly = y + 16
        for ln in lines:
            d.text((tx, ly), ln, font=hf, fill=INK)
            ly += 20
        tag = REGION_SHORT[region] + "  \u00b7  28 NOV 2026"
        tf = font("DejaVuSans-Bold.ttf", 10)
        d.text((tx, ly + 1), tag, font=tf, fill=color)
        bf = font("DejaVuSans.ttf", 11)
        bw = d.textlength(kicker, font=bf) + 16
        draw_bubble(d, x + 100, y + h - 26, min(bw, x + w - 12 - (x + 100)), 17, kicker, bf, color)
    elif h >= 90:
        # medium panel
        icon_cx, icon_cy, isz = x + 30, y + 36, 36
        draw_icon(d, icon, icon_cx, icon_cy, isz, color)
        tx = x + 52
        twd = x + w - 8 - tx
        hf = font("DejaVuSans-Bold.ttf", 12)
        lines = wrap(d, headline, hf, twd)[:3]
        ly = y + 13
        for ln in lines:
            d.text((tx, ly), ln, font=hf, fill=INK)
            ly += 15
        tag = REGION_SHORT[region] + " \u00b7 28 NOV"
        tf = font("DejaVuSans-Bold.ttf", 8)
        d.text((x + 8, y + h - 38), tag, font=tf, fill=color)
        bf = font("DejaVuSans.ttf", 10)
        bw = d.textlength(kicker, font=bf) + 14
        draw_bubble(d, x + 8, y + h - 20, min(bw, w - 16), 15, kicker, bf, color)
    else:
        # small panel (70px): icon left, headline right, bubble strip bottom
        icon_cx, icon_cy, isz = x + 26, y + 30, 30
        draw_icon(d, icon, icon_cx, icon_cy, isz, color)
        tx = x + 46
        twd = x + w - 7 - tx
        hf = font("DejaVuSans-Bold.ttf", 11)
        lines = wrap(d, headline, hf, twd)[:2]
        ly = y + 12
        for ln in lines:
            d.text((tx, ly), ln, font=hf, fill=INK)
            ly += 13
        bf = font("DejaVuSans.ttf", 9)
        tf = font("DejaVuSans-Bold.ttf", 7)
        tag = REGION_SHORT[region]
        tww = d.textlength(tag, font=tf)
        kick = kicker
        max_bw = w - 14 - tww - 10
        while d.textlength(kick, font=bf) + 12 > max_bw and len(kick) > 4:
            kick = kick[:-2] + "\u2026" if kick.endswith("\u2026") else kick[:-1] + "\u2026"
        bw = d.textlength(kick, font=bf) + 12
        draw_bubble(d, x + 7, y + h - 19, min(bw, max_bw), 14, kick, bf, color)
        d.text((x + w - 7 - tww, y + h - 18), tag, font=tf, fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # halftone dots in header corners
    for gx in range(0, W, 18):
        for gy in range(0, 84, 18):
            if gx < 130 or gx > W - 130:
                d.ellipse([gx + 7, gy + 7, gx + 10, gy + 10], fill=(232, 214, 178))
    # header
    d.rectangle([12, 12, W - 13, 86], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, 82], outline=INK, width=1)
    tf = font("DejaVuSans-Bold.ttf", 34)
    title = "THE DAY IN PANELS"
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 20), title, font=tf, fill=INK)
    sf = font("DejaVuSans-Bold.ttf", 13)
    sub = "SATURDAY 28 NOVEMBER 2026  \u00b7  40 STORIES  \u00b7  8 REGIONS  \u00b7  ONE DAY, ONE PAGE"
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 60), sub, font=sf, fill=(120, 40, 40))

    # storyboard grid
    margin, gap, col_gap = 12, 5, 6
    cols = 4
    col_w = (W - 2 * margin - (cols - 1) * col_gap) / cols
    y = 92
    for cells, rh in ROWS:
        x = margin
        for idx, span in cells:
            w = col_w * span + col_gap * (span - 1)
            draw_panel(d, int(round(x)), y, int(round(w)), rh, idx, span)
            x += w + col_gap
        y += rh + gap
    # footer
    fy = 998
    d.rectangle([12, fy, W - 13, 1012], fill=FOOTER_BG)
    ff = font("DejaVuSans.ttf", 10)
    foot = "Every panel dated 28 Nov 2026 \u00b7 Sources: AP, Reuters, AFP, WHO, UN, ESA \u00b7 make.fun news-image-20261128"
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 1001), foot, font=ff, fill=(255, 248, 231))
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
