#!/usr/bin/env python3
"""Copper Vale: Friday 4 December 2026 world-news front page, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
def B(size): return F("DejaVuSans-Bold.ttf", size)
def R(size): return F("DejaVuSans.ttf", size)
def S(size): return F("DejaVuSerif-Bold.ttf", size)

INK = (38, 22, 14); CREAM = (248, 236, 214); PAPER = (238, 220, 192)
COPPER = (184, 115, 51); COPPER_D = (122, 66, 28); COPPER_L = (222, 164, 102)
TEAL = (18, 74, 72); TEAL_L = (64, 145, 138); SAND = (233, 201, 152)
RED = (168, 38, 30); GOLD = (212, 160, 32); SKY = (168, 205, 214)
NIGHT = (30, 34, 58); GREEN = (74, 122, 62); GREY = (96, 86, 76)

img = Image.new("RGB", (W, H), (43, 22, 13))
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, width, fill, leading=None, max_lines=9):
    leading = leading or int(font.size * 1.18)
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += leading
    return y

def centre(cx, y, text, font, fill):
    d.text((cx - d.textlength(text, font=font) / 2, y), text, font=font, fill=fill)

def chip(x, y, text, bg, fg=CREAM, size=10):
    f = B(size); w = d.textlength(text, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 7], 4, fill=bg)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return x + w + 5

# ---------- scene painter: one small distinct illustration per story ----------
def scene(x, y, w, h, kind, accent):
    d.rectangle([x, y, x + w, y + h], fill=accent)
    cx, cy = x + w // 2, y + h // 2
    if kind == "mountain":  # Papua highlands + tents
        d.polygon([(x, y+h), (x+w*0.35, y+6), (x+w*0.62, y+h)], fill=(52, 84, 52))
        d.polygon([(x+w*0.4, y+h), (x+w*0.72, y+14), (x+w, y+h)], fill=(74, 110, 66))
        for tx in (0.18, 0.5, 0.8):
            px = x + w * tx
            d.polygon([(px-16, y+h-2), (px, y+h-24), (px+16, y+h-2)], fill=CREAM, outline=COPPER_D)
    elif kind == "atom":  # Sarov facility
        d.rectangle([x+18, y+h-14, x+w-18, y+h-3], fill=(70, 66, 78))
        d.rectangle([cx-8, y+8, cx+8, y+h-14], fill=(96, 92, 104))
        for a in (0, 60, 120):
            import math
            dx, dy = 34*math.cos(math.radians(a)), 15*math.sin(math.radians(a))
            d.ellipse([cx-dx-34, cy-dy-13, cx-dx+34, cy-dy+13], outline=GOLD, width=3)
        d.ellipse([cx-7, cy-7, cx+7, cy+7], fill=GOLD)
    elif kind == "plant":  # explosives plant hit
        d.rectangle([x+16, y+h-30, x+w-40, y+h-4], fill=(88, 80, 74))
        d.rectangle([x+w-52, y+12, x+w-38, y+h-4], fill=(110, 100, 92))
        for i in range(5):
            px = x + 30 + i * 26
            d.rectangle([px, y+h-22, px+12, y+h-12], fill=GOLD)
        d.polygon([(cx-8, y+4), (cx+14, y+26), (cx-2, y+24), (cx+16, y+46), (cx-20, y+30), (cx-6, y+28)], fill=(240, 140, 40))
    elif kind == "tents":  # Gaza flooded tents
        d.rectangle([x, y+h-16, x+w, y+h], fill=(70, 130, 160))
        for i, tx in enumerate((0.16, 0.42, 0.68, 0.9)):
            px = x + w * tx
            d.polygon([(px-22, y+h-12), (px, y+12+i*3), (px+22, y+h-12)], fill=CREAM if i % 2 else SAND, outline=COPPER_D)
        for i in range(6):
            d.line([x+14+i*36, y+h-8, x+34+i*36, y+h-8], fill=CREAM, width=2)
    elif kind == "tanker":  # Hormuz tankers + mine
        d.rectangle([x, y+h-18, x+w, y+h], fill=(36, 92, 120))
        for tx, sc in ((0.3, 1.0), (0.72, 0.8)):
            px = x + w * tx
            d.polygon([(px-42*sc, y+h-20), (px+42*sc, y+h-20), (px+30*sc, y+h-8), (px-30*sc, y+h-8)], fill=(52, 48, 54))
            d.rectangle([px-30*sc, y+h-34*sc, px+18*sc, y+h-20], fill=RED)
            d.polygon([(px+6, y+6), (px+22, y+28), (px+2, y+30)], fill=(240, 140, 40))
        d.ellipse([cx-11, y+h-16, cx+11, y+h+2], fill=INK)
        for a in range(0, 360, 45):
            import math
            d.line([cx, y+h-7, cx+17*math.cos(math.radians(a)), y+h-7+13*math.sin(math.radians(a))], fill=INK, width=3)
    elif kind == "phone":  # transcript dispute
        d.rounded_rectangle([cx-52, y+8, cx+6, y+h-8], 6, fill=CREAM, outline=INK, width=2)
        for i in range(4):
            d.line([cx-44, y+20+i*11, cx-6-(i % 2)*16, y+20+i*11], fill=GREY, width=3)
        d.line([cx+18, y+14, cx+58, y+h-14], fill=RED, width=7)
        d.line([cx+58, y+14, cx+18, y+h-14], fill=RED, width=7)
    elif kind == "chartdown":
        for i, bh in enumerate((34, 44, 30, 48, 22)):
            px = x + 26 + i * 40
            d.rectangle([px, y+h-6-bh, px+24, y+h-6], fill=TEAL_L if i < 4 else RED)
        d.line([x+18, y+16, x+w-24, y+h-26], fill=RED, width=4)
        d.polygon([(x+w-24, y+h-26), (x+w-44, y+h-30), (x+w-30, y+h-44)], fill=RED)
    elif kind == "bank":
        d.polygon([(x+16, y+22), (cx, y+4), (x+w-16, y+22)], fill=CREAM)
        for i in range(5):
            px = x + 30 + i * ((w - 60) // 4)
            d.rectangle([px-6, y+26, px+6, y+h-14], fill=CREAM)
        d.rectangle([x+14, y+h-12, x+w-14, y+h-4], fill=CREAM)
        centre(cx, y+8, "%", B(15), COPPER_D)
    elif kind == "coin":
        d.ellipse([cx-30, y+6, cx+30, y+h-6], fill=GOLD, outline=COPPER_D, width=3)
        centre(cx, y+16, "B", B(34), COPPER_D)
        d.line([x+14, y+14, cx-38, y+h-18], fill=RED, width=4)
        d.line([cx+38, y+h-18, x+w-14, y+h-30], fill=RED, width=4)
    elif kind == "chip":
        d.rounded_rectangle([cx-32, y+10, cx+32, y+h-10], 6, fill=NIGHT, outline=TEAL_L, width=3)
        centre(cx, y+24, "AI", B(24), CREAM)
        for i in range(4):
            px = cx - 24 + i * 16
            d.line([px, y+2, px, y+10], fill=TEAL_L, width=3)
            d.line([px, y+h-10, px, y+h-2], fill=TEAL_L, width=3)
    elif kind == "gavel":
        d.line([cx-44, y+h-12, cx+30, y+18], fill=COPPER_D, width=9)
        d.rounded_rectangle([cx+8, y+6, cx+58, y+30], 5, fill=(92, 54, 26))
        d.rectangle([x+22, y+h-10, x+w-22, y+h-3], fill=INK)
        centre(x+62, y+10, "23y", B(20), INK)
    elif kind == "sub":
        d.ellipse([x+18, cy-15, x+w-18, cy+17], fill=(44, 58, 74))
        d.rectangle([cx-26, cy-30, cx+16, cy-12], fill=(44, 58, 74))
        d.polygon([(x+w-24, cy), (x+w-6, cy-18), (x+w-6, cy+18)], fill=(44, 58, 74))
        for i in range(5):
            px = x + 44 + i * 34
            d.ellipse([px, cy-5, px+10, cy+5], fill=GOLD)
        for i in range(7):
            d.ellipse([x+20+i*30, y+8+(i % 3)*6, x+27+i*30, y+15+(i % 3)*6], outline=SKY, width=2)
    elif kind == "shield":
        d.polygon([(cx, y+4), (cx+40, y+16), (cx+40, cy+8), (cx, y+h-4), (cx-40, cy+8), (cx-40, y+16)], fill=TEAL, outline=CREAM, width=3)
        d.line([x+18, y+h-10, cx-16, cy+4], fill=GOLD, width=5)
        d.polygon([(cx-16, cy+4), (cx-34, cy+2), (cx-22, cy+18)], fill=GOLD)
        d.ellipse([cx-9, cy-16, cx+9, cy+2], outline=CREAM, width=3)

# ---------- timeline strip (very top) ----------
d.rectangle([0, 0, W, 34], fill=(24, 12, 7))
d.rectangle([0, 34, W, 37], fill=COPPER)
centre(512, 9, "TIMELINE FRI (UTC)  08:00 STOXX -0.25% · 12:47 M5.3 QUAKE · 14:30 BOLTON (09:30 EST) · PAPUA · SAROV · HORMUZ",
       B(13), SAND)

# ---------- Copper Vale masthead, centre-top between valley ridges ----------
for i, col in enumerate([(146, 82, 38), (168, 98, 46), (190, 116, 56)]):
    d.rectangle([0, 37 + i * 38, W, 75 + i * 38], fill=col)
d.polygon([(0, 151), (0, 52), (150, 96), (300, 128), (430, 151)], fill=(74, 40, 20))
d.polygon([(1024, 151), (1024, 52), (874, 96), (724, 128), (594, 151)], fill=(74, 40, 20))
d.polygon([(0, 151), (0, 104), (190, 132), (360, 151)], fill=(52, 28, 14))
d.polygon([(1024, 151), (1024, 104), (834, 132), (664, 151)], fill=(52, 28, 14))
centre(512, 44, "FRIDAY 4 DECEMBER 2026", S(47), CREAM)
centre(512, 100, "THE WORLD IN ONE DAY  ·  41 STORIES  ·  13 SCENES", B(17), (255, 232, 190))
centre(512, 124, "COPPER VALE EDITION — every story dated, sourced and status-tagged", R(13), CREAM)

# ---------- ticker strip ----------
d.rectangle([0, 151, W, 180], fill=(18, 10, 6))
centre(512, 157, "TICKER  BTC ~$51,100 tests $50k ▼ · RBI 5.50→6.00% · US PAYROLLS -6,000 · BRENT ~$93 · GOLD ~$3,735",
       B(14), GOLD)

# ---------- world map, left ----------
MX, MY, MW, MH = 8, 186, 322, 244
d.rounded_rectangle([MX, MY, MX+MW, MY+MH], 8, fill=(36, 104, 108), outline=COPPER, width=2)
d.text((MX+10, MY+6), "WORLD MAP — pins = story numbers", font=B(13), fill=CREAM)
land = (232, 192, 128)
# schematic continents (own rough polygons), offset into the map box
def land_poly(pts):
    d.polygon([(MX + px, MY + py) for px, py in pts], fill=land)
land_poly([(28,70),(86,52),(118,74),(104,112),(76,124),(58,104),(34,104)])   # N America
land_poly([(82,140),(112,142),(104,196),(88,214),(76,176)])                 # S America
land_poly([(150,58),(196,48),(214,72),(188,88),(158,84)])                   # Europe
land_poly([(158,96),(206,94),(216,140),(188,182),(164,150)])                # Africa
land_poly([(212,52),(292,44),(312,76),(282,104),(240,96),(216,78)])         # Asia
land_poly([(238,104),(262,104),(252,140),(240,126)])                        # India/SE
land_poly([(272,168),(310,164),(314,192),(280,196)])                        # Oceania
for gx in range(40, 322, 40):
    d.line([MX+gx, MY+28, MX+gx, MY+MH-22], fill=(28, 84, 88), width=1)
pins = {1:(300,182), 2:(202,58), 3:(186,68), 4:(192,98), 5:(222,104), 6:(156,60),
        7:(66,84), 8:(248,116), 9:(92,116), 10:(38,82), 11:(284,84), 12:(294,70), 13:(208,120)}
for n, (px, py) in pins.items():
    x, y = MX + px, MY + py
    d.ellipse([x-10, y-10, x+10, y+10], fill=RED if n in (1, 5) else COPPER, outline=CREAM, width=2)
    centre(x, y-7, str(n), B(12), CREAM)
d.text((MX+10, MY+MH-19), "1 Papua · 5 Hormuz CLAIM · 7 US jobs · 11–12 Koreas", font=R(11), fill=SAND)

# ---------- hero story 1 under the map ----------
HX, HY, HW, HH = 8, 436, 322, 204
d.rounded_rectangle([HX, HY, HX+HW, HY+HH], 8, fill=PAPER, outline=COPPER, width=2)
scene(HX+4, HY+4, HW-8, 62, "mountain", SKY)
d.ellipse([HX+8, HY+8, HX+40, HY+40], fill=RED, outline=CREAM, width=2)
centre(HX+24, HY+13, "1", B(20), CREAM)
yy = HY + 70
yy = para(HX+10, yy, "INDONESIA · PAPUA — OFFICIAL", B(12), HW-20, COPPER_D, 15, 1)
yy = para(HX+10, yy, "62 dead in Papua + 2 in Kendari = 64", B(21), HW-20, INK, 24, 2)
yy = para(HX+10, yy+2, "Police said Friday: 69 injured, 11,111 displaced; Wamena 39 dead. "
          "Riots mainly 1–2 Dec — not all deaths on Friday.",
          R(13), HW-20, INK, 16, 3)
d.text((HX+10, HY+HH-18), "Reuters · AP", font=B(11), fill=GREY)

# ---------- DATE CHECK box, bottom-left ----------
DX, DY, DW, DH = 8, 646, 322, 150
d.rounded_rectangle([DX, DY, DX+DW, DY+DH], 8, fill=(58, 20, 16), outline=GOLD, width=2)
d.text((DX+10, DY+7), "DATE CHECK — NOT FRIDAY NEWS", font=B(15), fill=GOLD)
para(DX+10, DY+30,
     "Thu 3 Dec, excluded: Kyiv mall attack (4 dead) · Kim Jong Un leaves China · "
     "WMO strongest El Niño warning · one-tanker Hormuz claim · Gaza 22,500 tents "
     "announced · Houthi debris injures 4 in Riyadh · UBS billionaires report. "
     "Wed 2 Dec: Gaza child drowned. Older claims are never dressed as Friday.",
     R(12), DW-20, CREAM, 15, 7)

# ---------- vale card strip, right: stories 2-13, 3 cols x 4 rows ----------
cards = [
 (2, "RUSSIA · NUCLEAR", "OFFICIAL", "atom", (206, 196, 214),
  "5 workers die at Sarov research centre",
  "Thu night 3 Dec, disclosed Fri. Powder self-detonated; fire out, radiation normal, no public threat.",
  "Reuters · AP"),
 (3, "UKRAINE · WAR", "REPORTED", "plant", (214, 196, 168),
  "Ukraine says it hit Sverdlov plant",
  "Dzerzhinsk overnight into Fri; 53rd GRAU Arsenal also targeted; 2 industrial sites drone-damaged.",
  "Reuters · Ukraine Gen. Staff"),
 (4, "GAZA · AID", "REPORTED", "tents", (188, 216, 222),
  "Displacement sites are \u201cdisaster zones\u201d",
  "Committee Fri urged higher ground. 22,500 tents flooded/damaged announced Thu; child, 5, drowned Wed.",
  "Anadolu · ANTARA"),
 (5, "IRAN · HORMUZ", "CLAIM", "tanker", (170, 208, 224),
  "IRGC CLAIM: 3 tankers hit mines, burned",
  "Claimed Fri: 2 N of Khasab, 1 near Musandam. No names; NOT verified, unlike 1/3 Dec.",
  "AP · Arab News"),
 (6, "RUSSIA · UK/FRANCE", "CONFIRMED", "phone", (226, 214, 190),
  "Burnham–Macron transcript row deepens",
  "Amb. Casey told Russia Fri: transcript fake. France summoned Russian official; call 16 Oct?",
  "Reuters · AP"),
 (7, "UNITED STATES · JOBS", "OFFICIAL", "chartdown", (210, 224, 200),
  "US payrolls -6,000 in November",
  "Vs Reuters forecast +90,000. Jobless 4.1% → 4.0%, labour force shrank. Oct revised +144,000.",
  "Reuters · BLS"),
 (8, "INDIA · RATES", "OFFICIAL", "bank", (240, 220, 176),
  "RBI hikes repo rate 50bp to 6.00%",
  "From 5.50% Fri, MPC 5–1. Oct inflation 6.09%, above 6% cap; \u201ccalibrated tightening\u201d.",
  "RBI · Reuters"),
 (9, "MARKETS · CRYPTO", "TODAY", "coin", (248, 230, 184),
  "Bitcoin tests $50,000, ~$51,100 Fri",
  "Lowest since Aug 2024. US spot BTC ETFs lost $715.6m Thu. Friday snapshot, not close.",
  "CoinDesk · Reuters"),
 (10, "TECH · OPENAI", "REPORTED", "chip", (196, 208, 232),
  "OpenAI revenue ~$50bn, flat 2 months",
  "WSJ Fri: year to Nov, ~20% below Q4 target. AI/chip shares pressured; Nvidia ~-4% early.",
  "WSJ · Investopedia"),
 (11, "S. KOREA · COURTS", "CONFIRMED", "gavel", (232, 210, 196),
  "Yoon sentence cut 30 → 23 years",
  "Seoul appeals court Fri; N.Korea drone / 2024 martial-law case. Kim Yong-hyun 23y, Yeo 10y.",
  "Reuters · Yonhap"),
 (12, "N. KOREA · SUBMARINE", "REPORTED", "sub", (176, 204, 220),
  "Nuclear-sub exterior near final stage",
  "S.Korean intel disclosed Fri: 8,700-ton boat. Working reactor fitted? Unclear; timing unknown.",
  "Reuters · Yonhap"),
 (13, "SAUDI ARABIA · HOUTHI", "REPORTED", "shield", (206, 226, 204),
  "Saudi intercepts Houthi cruise missile",
  "Toward Riyadh Fri, 2nd straight night. Debris injuring four was Thursday, not Friday.",
  "Al Jazeera · Gulf News/SPA"),
]
GX, GY, GW, GH, GAP = 338, 186, 222, 150, 6
for i, (n, tag, status, kind, accent, head, deck, src) in enumerate(cards):
    x = GX + (i % 3) * (GW + GAP); y = GY + (i // 3) * (GH + GAP)
    d.rounded_rectangle([x, y, x+GW, y+GH], 7, fill=PAPER, outline=COPPER, width=1)
    scene(x+3, y+3, GW-6, 40, kind, accent)
    d.ellipse([x+6, y+6, x+30, y+30], fill=RED if status == "CLAIM" else COPPER_D, outline=CREAM, width=2)
    centre(x+18, y+10, str(n), B(15), CREAM)
    if status == "CLAIM":
        chip(x+GW-64, y+7, "CLAIM", RED, CREAM, 12)
    yy = y + 46
    d.text((x+8, yy), tag, font=B(10), fill=COPPER_D)
    sw = d.textlength(status, font=B(10))
    d.text((x+GW-8-sw, yy), status, font=B(10), fill=RED if status == "CLAIM" else TEAL)
    yy = para(x+8, yy+13, head, B(15), GW-16, INK, 17, 2)
    yy = para(x+8, yy+1, deck, R(11), GW-16, INK, 13, 3)
    d.text((x+8, y+GH-15), src, font=B(10), fill=GREY)

# ---------- ALSO 14-41, bottom band, two columns ----------
also = [
 "14 OECD lifts world growth to 3.2% in 2026, 3.3% 2027–28 — OECD·Reuters",
 "15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5y — Reuters·MLex",
 "16 Mercosur leaders in Montevideo amid Milei–Lula tension — Reuters·CNA",
 "17 Abby Choi ex-husband + 2 ex-in-laws guilty, life jail — AP·BBC",
 "18 Ethiopia: amended constitution effective 8 Dec — Abay/Fana·EBC",
 "19 France+UK Paris talks (~40 states), Russian shadow fleet — Reuters",
 "20 Estonia FM: will close Baltic if Russia attacks EU / NATO — RND·DW",
 "21 Kyiv day of mourning; power sometimes 700 of 1,600 MW — Reuters·SRN",
 "22 Bodies of 4 Syrian officers reach Damascus; died Thu — SANA·MEE",
 "23 Trump: Putin not expected at Florida G20, 14–15 Dec — AP·NY Post",
 "24 Bolton sentencing Fri 09:30 EST; seek 5y+$2.25m, result TBC — Reuters·AP",
 "25 Japan weighs ¥70tn ($439bn) 5-yr defence budget vs ¥43tn — Reuters",
 "26 France to back EU authorisation of Tesla assisted driving — Reuters",
 "27 Six EU public banks plan ≥€500m defence-infrastructure funds — Reuters",
 "28 Tesla starts assisted-driving upgrade rollout in China — Reuters",
 "29 Kioxia files US listing; buyback up to 25% (¥2.2tn) — Reuters·Morningstar",
 "30 AirAsia carbon surcharge RM2–RM15 from 15 Jan — Reuters·AFP",
 "31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 — BusinessLine",
 "32 STOXX 600 opens -0.25% to 654.91 at 08:00 GMT Fri — Reuters",
 "33 Brent ~$93, gold ~$3,735/oz, Friday snapshot — Moneycontrol",
 "34 Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254 — BBC·F1i",
 "35 Real Madrid extend captain Fede Valverde to 30 June 2031 — Reuters",
 "36 Andhra chase 204/5, beat Punjab 203/8, first SMAT final — IANS",
 "37 KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters",
 "38 Capt. Amarinder Singh leaves BJP, returns to Congress — BusinessLine",
 "39 Esther Wanja Muthoni home in Kenya; lash sentence quashed 28 Nov — People Daily",
 "40 M5.3 quake 12:47 UTC, 113km NW of Lata, Solomon Is. — USGS",
 "41 Baroda beat Vidarbha by 7 wkts, 167/3 chase 162; final Sun — Hollywoodbets",
]
AY = 802
d.rectangle([0, AY, W, 994], fill=(22, 44, 46))
d.rectangle([0, AY, W, AY+3], fill=COPPER)
d.text((10, AY+6), "ALSO ON FRIDAY 4 DECEMBER — stories 14–41, each with its source", font=B(14), fill=GOLD)
for i, line in enumerate(also):
    col, row = i // 14, i % 14
    d.text((10 + col * 508, AY + 26 + row * 11), line, font=R(10), fill=CREAM)

# ---------- footer ----------
d.rectangle([0, 994, W, H], fill=(18, 10, 6))
centre(512, 1001, "41 stories checked against two sources each · Friday developments only; earlier events carry their real date · Sources named on every card",
       R(12), SAND)
img.save("entry.png", optimize=True)
print("entry.png", img.size)
