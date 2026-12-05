"""Maakt aardrijkskunde/so-topo/data.json (leer.js, kaartvragen) en de antwoordkaarten per gebied.
Eerst make_map.py draaien (kaart.jpg + punten.json).
Gebruik: python make_data.py <repo-map> <foto van de lijst> <foto van de kaart>"""
import json, sys, os, math, random
from PIL import Image, ImageOps, ImageDraw, ImageFont
ROOT, LIJST, KAARTFOTO = sys.argv[1], sys.argv[2], sys.argv[3]
MOD = f"{ROOT}/aardrijkskunde/so-topo"; HERE = os.path.dirname(__file__)
os.makedirs(f"{MOD}/bronnen", exist_ok=True); os.makedirs(f"{MOD}/fig", exist_ok=True)
K = json.load(open(f"{HERE}/punten.json")); PT = K['pts']
SOORT = {'p': 'plaats', 'v': 'provincie', 'w': 'water', 'g': 'gebied'}
MV = {'p': 'Plaatsen', 'v': 'Provincies', 'w': 'Wateren', 'g': 'Gebieden'}
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
random.seed(7)

R = [
 ("noord", "Noord", "Wadden, Friesland, Groningen en Drenthe",
  ["Texel", "Vlieland", "Terschelling", "Ameland", "Schiermonnikoog", "Waddenzee", "Afsluitdijk", "IJsselmeer", "Fryslân (Friesland)", "Leeuwarden", "Sneek", "Drachten", "Heerenveen", "Groningen (prov.)", "Groningen (stad)", "Delfzijl", "Veendam", "Drenthe", "Assen", "Emmen", "Hoogeveen", "Meppel"],
  ["De Waddeneilanden van west naar oost: **Texel, Vlieland, Terschelling, Ameland, Schiermonnikoog** (ezelsbruggetje: **TV TAS**).",
   "**Schiermonnikoog** staat op deze kaart in een **apart kadertje** bovenaan. Het kleine kadertje op de kaart laat zien waar het eiland echt ligt.",
   "**Groningen** is een provincie (driehoek) én een stad (punt). **Delfzijl** ligt aan de kust, Groningen-stad landinwaarts.",
   "Friesland: **Leeuwarden** in het noorden, **Sneek** in het westen, **Heerenveen** in het zuiden, **Drachten** in het oosten."]),
 ("west", "Noord-Holland en Utrecht", "Noord-Holland, Utrecht en de meren",
  ["Noord-Holland", "Den Helder", "Alkmaar", "Enkhuizen", "Purmerend", "Zaandam", "Haarlem", "Amsterdam", "Amstelveen", "Schiphol", "Haarlemmermeer", "Noordzeekanaal", "Markermeer", "Amsterdam-Rijnkanaal", "Hilversum", "Utrecht (prov.)", "Utrecht (stad)", "Amersfoort"],
  ["**Noordzeekanaal**: van de zee naar Amsterdam (west-oost). **Amsterdam-Rijnkanaal**: van Amsterdam naar het zuiden, naar Utrecht.",
   "**IJsselmeer** ligt ten noorden van de dijk Enkhuizen-Lelystad, het **Markermeer** ten zuiden ervan.",
   "**Schiphol** ligt in de **Haarlemmermeer**; Amstelveen ligt er vlak naast (punt, geen vierkant).",
   "**Utrecht** is een provincie (driehoek) én een stad (punt). **Hilversum** ligt ten noordwesten van **Amersfoort**."]),
 ("zh", "Zuid-Holland", "Zuid-Holland en de grote rivieren",
  ["Zuid-Holland", "Leiden", "Den Haag", "Zoetermeer", "Delft", "Alphen a.d. Rijn", "Gouda", "Rotterdam", "Dordrecht", "Randstad", "Rijnmond", "Biesbosch", "Nieuwe Waterweg", "Lek", "Waal"],
  ["Van noord naar zuid: **Leiden - Den Haag - Delft - Rotterdam - Dordrecht**. Zoetermeer ligt naast Den Haag, Gouda en Alphen a.d. Rijn liggen oostelijker.",
   "De **Nieuwe Waterweg** verbindt Rotterdam met de zee. **Rijnmond** is het gebied rond Rotterdam tot aan zee; de **Biesbosch** ligt bij Dordrecht.",
   "De **Lek** is de noordelijke rivier (onder Utrecht langs), de **Waal** de zuidelijke.",
   "De **Randstad**: de grote steden in het westen samen (Amsterdam, Den Haag, Rotterdam, Utrecht). Op de kaart is het gestreepte gebied."]),
 ("oost", "Oost", "Flevoland, Overijssel en Gelderland",
  ["Flevoland", "Emmeloord", "Lelystad", "Almere", "Overijssel", "Kampen", "Zwolle", "Deventer", "Almelo", "Hengelo", "Enschede", "Twente", "IJssel", "Gelderland", "Apeldoorn", "Zutphen", "Arnhem", "Wageningen", "Doetinchem", "Nijmegen", "Veluwe", "Neder-Rijn"],
  ["De **IJssel** stroomt van Arnhem naar het noorden, langs **Zutphen, Deventer, Zwolle en Kampen**, naar het IJsselmeer.",
   "**Twente** van west naar oost: **Almelo - Hengelo - Enschede**.",
   "**Wageningen** en **Arnhem** liggen aan de **Neder-Rijn**; **Nijmegen** ligt aan de **Waal**.",
   "Flevoland: **Emmeloord** in het noorden, **Lelystad** in het midden, **Almere** in het zuidwesten. De **Veluwe** is het gestippelde gebied met Apeldoorn."]),
 ("zuid", "Zeeland en Brabant", "Zeeland en Noord-Brabant",
  ["Zeeland", "Middelburg", "Vlissingen", "Terneuzen", "Zeeuws-Vlaanderen", "Oosterschelde", "Westerschelde", "Noord-Brabant", "Bergen op Zoom", "Roosendaal", "Breda", "Tilburg", "'s-Hertogenbosch", "Oss", "Eindhoven", "Helmond"],
  ["**Oosterschelde** in het noorden, **Westerschelde** in het zuiden. **Vlissingen** ligt aan de Westerschelde, **Middelburg** er vlak boven.",
   "**Terneuzen** ligt in **Zeeuws-Vlaanderen**, aan de overkant van de Westerschelde.",
   "Brabant van west naar oost: **Bergen op Zoom - Roosendaal - Breda - Tilburg - Eindhoven - Helmond**. **'s-Hertogenbosch** en **Oss** liggen in het noorden."]),
 ("limburg", "Limburg", "Limburg en de Maas",
  ["Limburg", "Venlo", "Roermond", "Maastricht", "Heerlen", "Maas", "Vaalserberg"],
  ["Langs de **Maas** van noord naar zuid: **Venlo - Roermond - Maastricht**.",
   "**Heerlen** ligt oostelijk van Maastricht; de **Vaalserberg** ligt helemaal in het zuidoosten."]),
]
assert sorted(n for r in R for n in r[3]) == sorted(PT), set(PT) ^ {n for r in R for n in r[3]}
W, H = K['w'], K['h']
def view_of(names, pad=95):
    xs = [PT[n]['x'] for n in names]; ys = [PT[n]['y'] for n in names]
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    if (x1 - x0) < 0.65 * (y1 - y0):  # niet te smal: anders wordt de kaart te klein op een telefoon
        c = (x0 + x1) / 2; w = 0.65 * (y1 - y0); x0, x1 = c - w / 2, c + w / 2
    return [max(0, round(x0)), max(0, round(y0)), min(W, round(x1)), min(H, round(y1))]
COUNTRY = [40, 160, 1840, 2630]
inview = lambda n, v: v[0] <= PT[n]['x'] <= v[2] and v[1] <= PT[n]['y'] <= v[3]
dist = lambda a, b: math.hypot(PT[a]['x'] - PT[b]['x'], PT[a]['y'] - PT[b]['y'])
def near(n, k=3):
    same = [m for m in PT if m != n and PT[m]['t'] == PT[n]['t']]
    return sorted(same, key=lambda m: dist(n, m))[:k]

TYPEQ = {'p': 'Welke plaats is dit?', 'v': 'Welke provincie is dit?', 'w': 'Welk water is dit?', 'g': 'Welk gebied is dit?'}
TAPQ = {'p': 'Waar ligt de plaats **{}**?', 'v': 'Waar ligt de provincie **{}**?', 'w': 'Waar ligt **{}**?', 'g': 'Waar ligt **{}**?'}
font = lambda s: ImageFont.truetype(FONT, s)
kaart = Image.open(f"{MOD}/kaart.jpg").convert("RGB")
T = []; VIEWS = {}
def build(rid, nav, title, names, let, extra={}):
    v = view_of(names); VIEWS[rid] = v
    qs = []
    for n in names:
        t = PT[n]['t']
        vv = COUNTRY if t == 'v' else v   # provincies: hele land, dan zie je alle driehoeken
        qs.append({"k": "map", "mode": "name", "view": vv, "q": TYPEQ[t], "opts": [n] + near(n), "a": n})
        cands = [m for m in PT if PT[m]['t'] == t and inview(m, vv)]
        if len(cands) < 3: vv = COUNTRY; cands = [m for m in PT if PT[m]['t'] == t]
        qs.append({"k": "map", "mode": "tap", "view": vv, "q": TAPQ[t].format(n), "a": n, "cands": cands})
    pl = [n for n in names if PT[n]['t'] == 'p']; rest = [n for n in names if PT[n]['t'] != 'p']
    for grp, lab in ((pl, 'plaatsen'), (rest, 'provincies, wateren en gebieden')):
        if len(grp) >= 3:
            grp = sorted(grp, key=lambda n: (PT[n]['y'], PT[n]['x']))
            qs.append({"k": "maplab", "view": v, "q": f"Hele kaart: zet bij elk nummer de goede naam ({lab}).", "ids": grp})
    # antwoordkaart met namen
    x0, y0, x1, y1 = v; sc = min(1100 / (x1 - x0), 1.7)
    img = kaart.crop((x0, y0, x1, y1)).resize((round((x1 - x0) * sc), round((y1 - y0) * sc)), Image.LANCZOS); d = ImageDraw.Draw(img)
    col = {'p': (200, 20, 20), 'v': (20, 110, 30), 'w': (20, 60, 200), 'g': (150, 80, 0)}
    rad = lambda m: (11 if PT[m]['t'] == 'p' else 28) * sc
    boxes = [((PT[m]['x'] - x0) * sc - rad(m), (PT[m]['y'] - y0) * sc - rad(m), (PT[m]['x'] - x0) * sc + rad(m), (PT[m]['y'] - y0) * sc + rad(m)) for m in PT if inview(m, v)]
    ov = lambda b: sum(max(0, min(b[2], o[2]) - max(b[0], o[0])) * max(0, min(b[3], o[3]) - max(b[1], o[1])) for o in boxes)
    f = font(24); TH = 26
    for n in sorted(names, key=lambda n: (PT[n]['t'] == 'p', PT[n]['y'])):
        px, py = (PT[n]['x'] - x0) * sc, (PT[n]['y'] - y0) * sc; r = rad(n) + 4
        tw = d.textlength(n, font=f)
        tries = [(px + r, py - TH / 2), (px - r - tw, py - TH / 2), (px - tw / 2, py + r), (px - tw / 2, py - r - TH),
                 (px + r * .7, py + r * .5), (px + r * .7, py - r * .5 - TH), (px - r * .7 - tw, py + r * .5), (px - r * .7 - tw, py - r * .5 - TH)]
        ok = [c for c in tries if 2 <= c[0] and c[0] + tw <= img.width - 2 and 2 <= c[1] and c[1] + TH <= img.height - 2] or tries
        tx, ty = min(ok, key=lambda c: (ov((c[0], c[1], c[0] + tw, c[1] + TH)) > 0, ov((c[0], c[1], c[0] + tw, c[1] + TH)), ok.index(c)))
        boxes.append((tx, ty, tx + tw, ty + TH))
        d.text((tx, ty), n, font=f, fill=col[PT[n]['t']], stroke_width=4, stroke_fill=(255, 255, 255))
    img.save(f"{MOD}/fig/{rid}.jpg", quality=80)
    by = {t: [n for n in names if PT[n]['t'] == t] for t in 'vpwg'}
    kern = [f"**{MV[t]}**: " + ", ".join(by[t]) + "." for t in 'vpwg' if by[t]]
    T.append({"id": rid, "nav": nav, "title": title, "pages": f"{len(names)} plekken", "n": 12,
              "doelen": [f"Je kunt alle {len(names)} plekken van {title} op de kaart aanwijzen en de goede naam erbij kiezen."],
              "kern": kern + ["Op de kaart: **punt** = plaats, **driehoek** = provincie, **rondje** = water, **vierkant** = gebied."],
              "fig": [[f"fig/{rid}.jpg", f"{title}: alle plekken met hun naam. Bedek de namen en zeg ze hardop."]],
              "let": let, "bron": [{"src": "kaart.jpg", "cap": "De kaart zonder namen"}], "bronTitle": "Lege kaart", "qs": qs, **extra})
for rid, nav, title, names, let in R: build(rid, nav, title, names, let)


# Typ de naam: elke plek omcirkeld op de kaart van zijn gebied, de naam zelf intypen (ook goed: gangbare andere schrijfwijzen)
ALTS = {"Groningen (stad)": ["Groningen", "Groningen stad", "stad Groningen"], "Groningen (prov.)": ["Groningen", "Groningen provincie", "provincie Groningen"],
        "Utrecht (stad)": ["Utrecht", "Utrecht stad", "stad Utrecht"], "Utrecht (prov.)": ["Utrecht", "Utrecht provincie", "provincie Utrecht"],
        "Fryslân (Friesland)": ["Fryslân", "Friesland"], "Alphen a.d. Rijn": ["Alphen aan den Rijn", "Alphen aan de Rijn", "Alphen ad Rijn", "Alphen"],
        "'s-Hertogenbosch": ["Den Bosch", "'s Hertogenbosch", "s-Hertogenbosch", "Hertogenbosch"], "Amsterdam-Rijnkanaal": ["Amsterdam Rijnkanaal", "Amsterdam-Rijn-kanaal"],
        "Neder-Rijn": ["Nederrijn", "Neder Rijn"], "Zeeuws-Vlaanderen": ["Zeeuws Vlaanderen"], "Den Haag": ["'s-Gravenhage", "s-Gravenhage"]}
tq = []
for rid, nav, title, names, let in R:
    for n in names:
        tq.append({"k": "map", "mode": "type", "view": COUNTRY if PT[n]['t'] == 'v' else VIEWS[rid], "q": TYPEQ[PT[n]['t']] + " Typ de naam.", "a": n, "alts": ALTS.get(n, []),
                   "xw": f"Het is een {SOORT[PT[n]['t']]} in {nav}."})
T.append({"id": "typ", "nav": "Typ de naam", "title": "Typ de naam", "pages": "alle 100 plekken", "n": 15,
          "doelen": ["Je weet van elke plek op de kaart de naam zelf, zonder keuzes."],
          "kern": ["Een plek op de kaart is omcirkeld: **typ zelf de naam**. Zo weet je het echt, en is de meerkeuze op de SO makkelijk.",
                   "Eén tikfout en accenten tellen niet. *Groningen*, *Utrecht* en *Den Bosch* mag je zo schrijven."],
          "let": ["Lukt het niet? Kijk dan eerst bij **Leren** naar de kaart van dat gebied, en oefen daarna opnieuw."],
          "bron": [{"src": "kaart.jpg", "cap": "De kaart zonder namen"}], "bronTitle": "Lege kaart", "qs": tq})

# per provincie: dezelfde oefeningen, ingezoomd op één provincie (niet in het oefen-SO: die plekken zitten al in de gebieden)
exec(open(os.path.join(HERE, 'provincies.py')).read())
SHORT = {"Groningen (prov.)": "Groningen", "Fryslân (Friesland)": "Friesland", "Utrecht (prov.)": "Utrecht"}
for pid, pv, own in PROV:
    names = [pv] + own; nm = SHORT.get(pv, pv)
    build("p-" + pid, nm, nm, names,
          ["Ook bij andere provincies, want ze liggen over de grens: " + "; ".join(f"**{n}** (ook {' en '.join(SHORT.get(q[1], q[1]) for q in PROV if q[0] != pid and n in q[2])})" for n in own if sum(n in q[2] for q in PROV) > 1) + "."]
          if any(sum(n in q[2] for q in PROV) > 1 for n in own) else [],
          {"group": "Per provincie", "pw": False, "n": 10})
    T[-1]["qs"] += [{"k": "map", "mode": "type", "view": COUNTRY if PT[n]['t'] == 'v' else VIEWS["p-" + pid], "q": TYPEQ[PT[n]['t']] + " Typ de naam.",
                     "a": n, "alts": ALTS.get(n, [])} for n in names]
assert {n for p in PROV for n in [p[1]] + p[2]} == set(PT)
# bronnen: lijst en de originele foto (rechtgedraaid)
for src, dst, rot in ((LIJST, "lijst", 0), (KAARTFOTO, "kaart-foto", 180)):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB").rotate(rot); im.thumbnail((1600, 1600)); im.save(f"{MOD}/bronnen/{dst}.jpg", quality=78, optimize=True)
INSTR = "Je krijgt een schriftelijke overhoring over de topografie van Nederland.\n\nEr worden 25 plaatsen, wateren en gebieden getoetst door middel van meerkeuzevragen.\n\nJe kunt dit oefenen op topografieindeklas.nl > cito100 > nederland"
data = {
 "meta": {"id": "aardrijkskunde-so-topo", "type": "leer", "brand": "Aardrijkskunde", "sub": "SO · Topografie Nederland", "title": "Topografie Nederland",
          "toets": "SO", "lidw": "de", "examDate": "2026-12-09", "acc": False, "pwN": 25, "pwKinds": ["map:name"]},
 "instructie": "Topografie van Nederland: 100 plaatsen, provincies, wateren en gebieden op de kaart. Op de SO: 25 meerkeuzevragen.",
 "instructieVerbatim": INSTR,
 "C": "", "extra": "Oefen ook op topografieindeklas.nl > cito100 > nederland.",
 "bronLabel": "Kaart, lijst en instructie",
 "map": {"src": "kaart.jpg", "w": W, "h": H, "pts": PT},
 "topics": T,
 "bronnen": {"pages": [{"src": "kaart.jpg", "cap": "De kaart zonder namen (zoals op de SO)"}, {"src": "bronnen/lijst.jpg", "cap": "De lijst met de 100 namen"}, {"src": "bronnen/kaart-foto.jpg", "cap": "Foto van de kaart van de docent"}],
             "files": [{"title": "Oefenen op topografieindeklas.nl", "href": "https://topografieindeklas.nl", "note": "Kies cito100 > nederland"}]},
}
json.dump(data, open(f"{MOD}/data.json", "w"), ensure_ascii=False, indent=0)
print("ok", sum(len(t["qs"]) for t in T), "vragen", [(t['id'], len(t['qs'])) for t in T])
