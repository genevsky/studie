"""Maakt frans/so-3/data.json (leer.js): Grandes Lignes 1, chapitre 2. Vocabulaire A, B en E (blz. 92-94) en
Grammaire D: het regelmatige werkwoord op -er (blz. 72-75, 95). Gebruik: python make_data.py <repo-map>"""
import json, re, sys
ROOT = sys.argv[1]
M = f"{ROOT}/frans/so-3"

# ---------- woordenlijsten, letterlijk blz. 92-93 ([Frans, Nederlands])
A = [["le restaurant", "het restaurant"], ["la carte", "de (menu)kaart"], ["l'addition", "de rekening"], ["je prends", "ik neem"], ["pour moi", "voor mij"],
     ["la glace", "het ijs(je)"], ["le thé", "de thee"], ["le coca", "de cola"], ["le sandwich", "het (belegde) broodje"], ["la salade", "de salade"],
     ["détester", "een hekel hebben aan"], ["commencer", "beginnen"], ["parler", "praten"], ["manger", "eten"], ["payer", "betalen"],
     ["après", "na, daarna"], ["dans", "in"], ["il fait chaud", "het is warm"], ["je comprends", "ik begrijp het"], ["les toilettes", "de wc"]]
A_Z = [["Monsieur, la carte s'il vous plait.", "Meneer, de (menu)kaart alstublieft."], ["Voilà.", "Alstublieft (als je iets geeft)."],
       ["Un coca et un thé, s'il vous plait.", "Een cola en een thee alstublieft."], ["Où sont les toilettes?", "Waar is de wc?"], ["C'est là-bas.", "Dat is daarginds."],
       ["Madame, l'addition s'il vous plait.", "Mevrouw, de rekening alstublieft."], ["Merci et au revoir.", "Bedankt en tot ziens."], ["De rien. Au revoir.", "Graag gedaan. Tot ziens."]]
B = [["la pizza", "de pizza"], ["le fromage", "de kaas"], ["le jambon", "de ham"], ["la viande", "het vlees"], ["le poisson", "de vis"],
     ["c'est bon", "het is lekker"], ["bon appétit", "eet smakelijk"], ["j'ai soif", "ik heb dorst"], ["il y a", "er is, er zijn"], ["encore", "nog (meer)"],
     ["adorer", "dol zijn op"], ["préférer", "liever hebben"], ["organiser", "organiseren"], ["inviter", "uitnodigen"], ["rentrer", "naar huis gaan"],
     ["l'ami, l'amie", "de vriend, de vriendin"], ["d'accord", "okee"], ["aussi", "ook"], ["c'est qui", "wie is dat"], ["je ne sais pas", "ik weet het niet"]]
B_Z = [["Tu aimes le kebab?", "Houd jij van kebab?"], ["Non, je déteste le kebab.", "Nee, ik heb een hekel aan kebab."], ["Je préfère les pizzas.", "Ik heb liever pizza."]]
E = [["l'enfant", "het kind"], ["le (super)marché", "de (super)markt"], ["la plage", "het strand"], ["le rendez-vous", "de afspraak"], ["le problème", "het probleem"],
     ["demain", "morgen"], ["célèbre", "beroemd"], ["important(e)", "belangrijk"], ["maintenant", "nu"], ["j'ai besoin de", "ik heb nodig"],
     ["aider", "helpen"], ["chercher", "zoeken"], ["trouver", "vinden"], ["regarder", "bekijken"], ["aimer", "houden van"],
     ["mais", "maar"], ["avec", "met"], ["beaucoup", "veel"], ["toujours", "altijd"], ["combien", "hoeveel"]]
E_Z = [["Je voudrais deux croissants.", "Ik wil graag twee croissants."], ["Oui, voilà.", "Ja, alstublieft."], ["Je ne comprends pas.", "Ik begrijp het niet."]]
LABEL = {"l'addition": "l'addition (v)", "les toilettes": "les toilettes (v mv)", "l'enfant": "l'enfant (v/m)"}

def paren(s):
    """'de (menu)kaart' -> met en zonder het deel tussen haakjes"""
    m = re.search(r"\(([^)]*)\)", s)
    if not m: return {s}
    return paren(s[:m.start()] + s[m.end():]) | paren(s[:m.start()] + m.group(1) + s[m.end():])

def fr_variants(fr):
    out = set(paren(fr))
    if fr == "important(e)": out = {"important", "importante", "important(e)"}
    if ", " in fr and fr[-1] not in ".?!": out |= set(fr.split(", ")) | {fr.replace(", ", " / ")}  # alleen woordparen (l'ami, l'amie), geen zinnen
    if "plait" in fr: out |= {x.replace("plait", "plaît") for x in out}
    return sorted({re.sub(r"\s+", " ", x).strip() for x in out})

def nl_variants(nl):
    base = re.sub(r"\s*\(als je iets geeft\)", "", nl)
    out = set()
    for v in paren(base) | {nl}:
        v = re.sub(r"\s+", " ", v).strip(); out.add(v)
        if v[-1] not in ".?!":  # alleen bij woorden (na, daarna), niet bij zinnen
            for part in re.split(r"\s*,\s*", v):
                if part: out.add(part)
    if nl == "okee": out |= {"oké", "oke", "goed"}
    if nl.startswith("Houd jij"): out.add("Hou jij van kebab?")
    return sorted(out)

def vocab_qs(words, zinnen, blz):
    qs = []
    for fr, nl in words + zinnen:
        z = [fr, nl] in zinnen
        qs.append({"k": "type", "q": ("Vertaal naar het Nederlands: " if z else "Wat betekent: ") + LABEL.get(fr, fr), "a": nl_variants(nl), "show": nl, "bk": blz})
        qs.append({"k": "type", "strict": True, "q": ("Vertaal naar het Frans: " if z else "Hoe zeg je in het Frans: ") + nl, "a": fr_variants(fr), "show": fr, "bk": blz})
    return qs

def vocab_topic(tid, letter, title, words, zinnen, blz, bron, let):
    return {"id": tid, "nav": f"Vocabulaire {letter}", "title": title, "pages": blz, "bron": bron, "n": 15,
            "doelen": [f"Je kent de woorden en zinnen van {letter} van Frans naar Nederlands én van Nederlands naar Frans.", "Je schrijft de Franse woorden goed, met accenten en met het lidwoord."],
            "kern": ["**" + LABEL.get(fr, fr) + "** – " + nl for fr, nl in words] + ["*Zin:* **" + fr + "** – " + nl for fr, nl in zinnen],
            "let": let, "qs": vocab_qs(words, zinnen, blz)}

topics = [
    vocab_topic("a", "A", "Au restaurant", A, A_Z, "blz. 92, 94", [92, 94],
                ["Leer elk zelfstandig naamwoord **mét lidwoord**: *la carte, l'addition (v), le thé, la glace*.",
                 "**les toilettes** is meervoud: *Où **sont** les toilettes?* (in het Nederlands: Waar **is** de wc?).",
                 "Twee keer *alstublieft*: iets **vragen** = *s'il vous plait*; iets **geven** = *voilà*. Accenten: **le thé, voilà, après, là-bas, détester**."]),
    vocab_topic("b", "B", "Manger et aimer", B, B_Z, "blz. 92, 94", [92, 94],
                ["**rentrer** = naar huis gaan (niet *rennen*).", "**j'ai soif** = ik heb dorst: het Frans gebruikt *avoir* (hebben), net als het Nederlands.",
                 "Accenten: **bon appétit, préférer, je préfère, je déteste**. *la viande* = **het** vlees, *le poisson* = **de** vis."]),
    vocab_topic("e", "E", "Au marché", E, E_Z, "blz. 93, 94", [93, 94],
                ["**chercher** = zoeken, **trouver** = vinden, **regarder** = bekijken, **aimer** = houden van.",
                 "**j'ai besoin de** = ik heb nodig (met *avoir*).", "Accenten: **le problème, célèbre, le (super)marché**. *l'enfant* kan v of m zijn."]),
]

# ---------- lidwoord per zelfstandig naamwoord uit A, B en E
NOUNS = [("restaurant", "m", "het restaurant"), ("carte", "v", "de kaart"), ("addition", "v", "de rekening"), ("glace", "v", "het ijs"), ("thé", "m", "de thee"),
         ("coca", "m", "de cola"), ("sandwich", "m", "het broodje"), ("salade", "v", "de salade"), ("pizza", "v", "de pizza"), ("fromage", "m", "de kaas"),
         ("jambon", "m", "de ham"), ("viande", "v", "het vlees"), ("poisson", "m", "de vis"), ("ami", "m", "de vriend"), ("amie", "v", "de vriendin"),
         ("enfant", "vm", "het kind"), ("supermarché", "m", "de supermarkt"), ("marché", "m", "de markt"), ("plage", "v", "het strand"),
         ("rendez-vous", "m", "de afspraak"), ("problème", "m", "het probleem")]
vowel = lambda w: w[0] in "aeiouéèêh"
lw = []
for w, g, nl in NOUNS:
    v = vowel(w); art = "l'" if v else ("le" if g == "m" else "la"); full = f"l'{w}" if v else f"{art} {w}"
    why = (f"**{w}** begint met een klinker → **l'**." if v else f"**{w}** is {'mannelijk → **le**' if g == 'm' else 'vrouwelijk → **la**'}. Leer het woord mét lidwoord.")
    lw.append({"k": "mc", "keep": True, "q": f"Kies het lidwoord: ___ {w} ({nl})", "opts": ["le", "la", "l'", "les"], "a": ["le", "la", "l'", "les"].index(art), "x": f"**{full}** = {nl}", "xw": why, "bk": "blz. 92-93"})
    if g in ("m", "v"):
        lw.append({"k": "mc", "keep": True, "q": f"Kies: ___ {w} (een {nl.split(' ', 1)[1]})", "opts": ["un", "une"], "a": 0 if g == "m" else 1, "x": f"**{'un' if g == 'm' else 'une'} {w}**",
                   "xw": f"**{w}** is {'mannelijk → **un**' if g == 'm' else 'vrouwelijk → **une**'}" + (" (bij l'-woorden moet je het geslacht apart onthouden)." if v else "."), "bk": "blz. 92-93"})
lw.append({"k": "mc", "keep": True, "q": "Kies het lidwoord: ___ toilettes (de wc)", "opts": ["le", "la", "l'", "les"], "a": 3, "x": "**les toilettes** (v mv) = de wc", "xw": "*toilettes* is in het Frans **meervoud** → **les**.", "bk": "blz. 92"})
lw.append({"k": "sort", "q": "Mannelijk of vrouwelijk?", "cats": ["mannelijk (le / un)", "vrouwelijk (la / une)"],
           "items": [[w, "mannelijk (le / un)" if g == "m" else "vrouwelijk (la / une)"] for w, g, _ in NOUNS if g in ("m", "v") and not vowel(w)][:12], "bk": "blz. 92-93"})
topics.append({"id": "lidw", "nav": "le, la, l'?", "title": "Lidwoord per woord", "pages": "blz. 92-93", "bron": [92, 93], "n": 15,
    "doelen": ["Je weet van elk zelfstandig naamwoord uit A, B en E of het le, la, l' of les krijgt, en of het un of une is."],
    "kern": ["Stap 1: **meervoud?** → **les** (*les toilettes*).", "Stap 2: begint het woord met een **klinker** of stomme **h**? → **l'** (*l'addition, l'ami, l'enfant*).",
             "Stap 3: anders **mannelijk → le / un**, **vrouwelijk → la / une**. Aan het woord zie je het niet: leer het lidwoord erbij.",
             "**Mannelijk:** " + ", ".join(("l'" + w) if vowel(w) else ("le " + w) for w, g, _ in NOUNS if g == "m"),
             "**Vrouwelijk:** " + ", ".join(("l'" + w) if vowel(w) else ("la " + w) for w, g, _ in NOUNS if g == "v"), "**v of m:** l'enfant · **meervoud:** les toilettes"],
    "let": ["Bij **l'**-woorden zie je het geslacht niet: **l'addition** is vrouwelijk (*une addition*).", "Een Nederlands het-woord is niet automatisch *le*: *het vlees* = **la** viande, *het ijs* = **la** glace, *het strand* = **la** plage.",
            "**le problème** is mannelijk, ook al eindigt het op -e."],
    "qs": lw})

# ---------- Grammaire D: het regelmatige werkwoord op -er
PR = [["je", "ik"], ["tu", "jij"], ["il / elle", "hij / zij"], ["on", "wij / men"], ["nous", "wij"], ["vous", "jullie / u"], ["ils / elles", "zij"]]
END = ["e", "es", "e", "e", "ons", "ez", "ent"]
def conj(v):
    st = v[:-2]
    return [st + e for e in END]
def full(pr, form):
    out = [form]
    for x in pr.split(" / "):
        out.append(("j'" + form) if x == "je" and vowel(form) else f"{x} {form}")
    return out
NLV = {"donner": ["geef", "geeft", "geeft", "geven", "geven", "geven / geeft", "geven"], "parler": ["praat", "praat", "praat", "praten", "praten", "praten / praat", "praten"],
       "aimer": ["houd van", "houdt van", "houdt van", "houden van", "houden van", "houden van / houdt van", "houden van"],
       "demander": ["vraag", "vraagt", "vraagt", "vragen", "vragen", "vragen / vraagt", "vragen"]}
TABLES = {"uitgang": {"title": "De uitgangen van -er-werkwoorden", "rows": [[p, f"-{e} | {e}", ""] for (p, _), e in zip(PR, END)]}}
for v, nls in NLV.items():
    TABLES[v] = {"title": v, "rows": [[("j'" if p == "je" and vowel(v) else p), f, f"{n} {nl}"] for (p, n), f, nl in zip(PR, conj(v), nls)]}
# de tabel van donner staat letterlijk in het boek; parler, aimer en demander volgen dezelfde regel
TABLES["donner"]["title"] = "donner (geven)"; TABLES["parler"]["title"] = "parler (praten)"; TABLES["aimer"]["title"] = "aimer (houden van)"; TABLES["demander"]["title"] = "demander (vragen)"

g = []
# opdr. 16a
for v, nl, ik in [("parler", "praten", "ik praat"), ("aider", "helpen", "ik help"), ("manger", "eten", "ik eet"), ("inviter", "uitnodigen", "ik nodig uit")]:
    f = conj(v)[0]
    g.append({"k": "type", "strict": True, "q": f"{nl} → {ik} · {v} → ?", "a": full("je", f), "show": ("j'" + f) if vowel(f) else "je " + f, "tab": "uitgang", "row": 0, "bk": "blz. 72, opdr. 16a",
              **({"xw": "Voor een klinker wordt **je** → **j'**: *j'aide, j'invite*."} if vowel(f) else {})})
# opdr. 17a: uitgang aanvullen
for s, v, pr, i in [("J'aim… la cuisine française.", "aimer", "je", 0), ("Nous habit… près d'un restaurant français.", "habiter", "nous", 4), ("Mes parents ador… aussi ce restaurant.", "adorer", "ils / elles", 6),
                    ("Le cuisinier prépar… toujours de grandes portions.", "préparer", "il / elle", 2), ("La serveuse aid… les clients avec enthousiasme.", "aider", "il / elle", 2), ("On mang… toujours dans ce restaurant.", "manger", "on", 3)]:
    f = conj(v)[i]
    g.append({"k": "type", "strict": True, "q": "Complète: " + s, "a": [f, END[i], "-" + END[i]] + full(pr, f)[1:], "show": f, "tab": "uitgang", "row": i, "bk": "blz. 73, opdr. 17a"})
# opdr. 17b
for s, v, pr, i in [("J'(organiser) … une fête ce soir.", "organiser", "je", 0), ("Tu (aimer) … la pizza?", "aimer", "tu", 1), ("Je (commander) … cinq pizzas différentes.", "commander", "je", 0),
                    ("Mes parents (rentrer) … à minuit, après un concert.", "rentrer", "ils / elles", 6), ("Vous (rester) … jusqu'à quelle heure?", "rester", "vous", 5), ("Nous (rentrer) … à onze heures.", "rentrer", "nous", 4)]:
    f = conj(v)[i]
    g.append({"k": "type", "strict": True, "q": "Remplis le verbe: " + s, "a": full(pr, f), "show": f, "tab": "uitgang", "row": i, "bk": "blz. 73, opdr. 17b"})
# opdr. 17d (keuze uit demander, rentrer, payer, manger, chercher) — antwoorden zelf afgeleid
STORY = "Jade et Max **adorent** les glaces. Il fait 30 degrés à Limoges et ils (2) … un restaurant avec une terrasse sympa. Jade: «Tu (3) … la carte Max? Je vais aux toilettes.» Jade (4) … sa glace préférée: la Dame Blanche. Aujourd'hui, Max (5) … l'addition. Max: «Nous (6) … après la glace. D'accord?»"
for n, a, x in [(2, ["cherchent", "ils cherchent"], "chercher, ils → -ent"), (3, ["demandes", "tu demandes"], "demander, tu → -es"), (4, ["mange", "Jade mange"], "manger, elle → -e"),
                (5, ["paye", "paie", "Max paye", "Max paie"], "payer, il → -e (paye of paie)"), (6, ["rentrons", "nous rentrons"], "rentrer, nous → -ons")]:
    g.append({"k": "type", "strict": True, "ctx": STORY, "q": f"Kies het goede werkwoord (demander, rentrer, payer, manger, chercher) en vul in bij ({n}).", "a": a, "show": a[0], "x": x, "bk": "blz. 74, opdr. 17d", "check": True})
# de vakjes van het ganzenbord (blz. 75)
for pr, v in [("je", "donner"), ("ils", "regarder"), ("nous", "parler"), ("tu", "écouter"), ("il", "aimer"), ("vous", "aider"), ("elle", "oublier"), ("on", "travailler"),
              ("tu", "demander"), ("je", "trouver"), ("nous", "préférer"), ("elle", "chercher"), ("vous", "détester"), ("elle", "aider"), ("je", "écouter"), ("tu", "adorer"), ("je", "oublier")]:
    i = {"je": 0, "tu": 1, "il": 2, "elle": 2, "on": 3, "nous": 4, "vous": 5, "ils": 6}[pr]; f = conj(v)[i]
    sh = ("j'" + f) if pr == "je" and vowel(f) else f"{pr} {f}"
    g.append({"k": "type", "strict": True, "q": f"Vervoeg: **{pr} – {v}**", "a": [f, sh], "show": sh, "tab": "uitgang", "row": i, "bk": "blz. 75 (ganzenbord)",
              **({"xw": "Voor een klinker of stomme h: **je → j'**."} if pr == "je" and vowel(f) else {})})
# vervoegingen met werkwoorden uit A, B en E (alleen werkwoorden die precies de regel volgen)
VERBS = [("parler", "praten"), ("détester", "een hekel hebben aan"), ("adorer", "dol zijn op"), ("organiser", "organiseren"), ("inviter", "uitnodigen"), ("rentrer", "naar huis gaan"),
         ("aider", "helpen"), ("chercher", "zoeken"), ("trouver", "vinden"), ("regarder", "bekijken"), ("aimer", "houden van")]
for v, nl in VERBS:
    for i, (p, pn) in enumerate(PR):
        f = conj(v)[i]; first = p.split(" / ")[0]
        sh = ("j'" + f) if first == "je" and vowel(f) else f"{first} {f}"
        g.append({"k": "type", "strict": True, "q": f"Vervoeg **{v}** ({nl}): **{p}** …", "a": full(p, f), "show": sh, "tab": "uitgang", "row": i, "bk": "blz. 72, 95"})
g += [
    {"k": "mc", "q": "Hoe vind je de stam van een werkwoord op -er?", "opts": ["Haal -er weg: parler → parl-", "Haal de eerste letter weg", "Haal -e weg: parler → parl-r"], "a": 0, "bk": "blz. 72"},
    {"k": "pick", "q": "Bij welke vormen hoor je de uitgang níet? (luister naar *donner*)", "opts": ["je donne", "tu donnes", "il donne", "nous donnons", "vous donnez", "ils donnent"], "ok": ["je donne", "tu donnes", "il donne", "ils donnent"],
     "x": "-e, -es en -ent spreek je niet uit: *je donne, tu donnes, il donne* en *ils donnent* klinken hetzelfde. -ons en -ez hoor je wel.", "bk": "blz. 72, opdr. 16c"},
    {"k": "mc", "q": "Wanneer schrijf je **j'** in plaats van **je**?", "opts": ["voor een werkwoord dat begint met een klinker of een stomme h (j'aime, j'habite)", "altijd bij werkwoorden op -er", "alleen in een vraag"], "a": 0, "bk": "blz. 72-73"},
    {"k": "mc", "q": "Welke uitgang hoort bij **vous**?", "opts": ["-ez", "-ons", "-ent"], "a": 0, "bk": "blz. 72"},
    {"k": "mc", "q": "Welke uitgang hoort bij **ils / elles**?", "opts": ["-ent", "-ons", "-es"], "a": 0, "bk": "blz. 72"},
    {"k": "mc", "q": "**on** krijgt dezelfde uitgang als …", "opts": ["il / elle: -e", "nous: -ons", "vous: -ez"], "a": 0, "x": "*on donne* = wij geven / men geeft.", "bk": "blz. 72"},
    {"k": "mc", "q": "Lucas ___ une glace. (commander)", "opts": ["commande", "commandes", "commandent"], "a": 0, "bk": "blz. 72"},
    {"k": "mc", "q": "Vous ___ les pizzas? (manger)", "opts": ["mangez", "mangent", "manges"], "a": 0, "bk": "blz. 72"},
]
CONJ = [{"k": "conj", "tab": "uitgang", "q": "Schrijf bij elk persoonlijk voornaamwoord de uitgang.", "bk": "blz. 72, 95"},
        {"k": "conj", "tab": "donner", "q": "Vervoeg **donner** (geven): vul de hele tabel in.", "bk": "blz. 72, 95"},
        {"k": "conj", "tab": "aimer", "q": "Vervoeg **aimer** (houden van): vul de hele tabel in.", "bk": "blz. 73, opdr. 16e"},
        {"k": "conj", "tab": "demander", "q": "Vervoeg **demander** (vragen): vul de hele tabel in.", "bk": "blz. 73, opdr. 16e"},
        {"k": "conj", "tab": "parler", "q": "Vervoeg **parler** (praten): vul de hele tabel in.", "bk": "blz. 72, 95"}]
KERN = ["De meeste werkwoorden eindigen in het Frans op de letters **-er**. Als je deze letters weghaalt, dan houd je de **stam** van het werkwoord over. Achter de stam komt dan een **uitgang**.",
        "*Lucas **commande** une glace.* – Lucas bestelt een ijsje. · *Vous **mangez** les pizzas?* – Eten jullie de pizza's op?",
        "**je** donn**e** – ik geef · **tu** donn**es** – jij geeft · **il/elle** donn**e** – hij/zij geeft · **on** donn**e** – wij geven · **nous** donn**ons** – wij geven · **vous** donn**ez** – jullie geven / u geeft · **ils/elles** donn**ent** – zij geven",
        "Begint het werkwoord met een klinker of een stomme h, dan wordt **je → j'**: *j'aime, j'aide, j'invite, j'organise, j'adore, j'écoute*."]
topics.append({"id": "gram", "nav": "Grammaire D", "title": "Het regelmatige werkwoord op -er", "pages": "blz. 72-75, 95", "bron": [72, 73, 74, 75, 95], "n": 15,
    "doelen": ["Je kunt de regelmatige werkwoorden op -er vervoegen en gebruiken."], "kern": KERN,
    "let": ["Vergeet de **-s** bij *tu* niet (*tu aimes*) en de **-nt** bij *ils/elles* (*ils parlent*): je hoort ze niet, maar je moet ze wel schrijven.",
            "**je → j'** voor een klinker of stomme h: *j'aime*, niet *je aime*.",
            "Een paar werkwoorden uit de woordenlijst hebben bij sommige vormen een kleine spellingsverandering: *nous mange**ons***, *nous commen**ç**ons*, *je préf**è**re* (maar *nous préférons*). Die oefen je apart bij **Let op: spelling**."],
    "qs": g})
topics.append({"id": "tabel", "nav": "Hele tabel", "title": "-er-werkwoorden: de hele vervoeging", "pages": "blz. 72-73, 95", "bron": [72, 95], "n": 2,
    "doelen": ["Je kunt de uitgangen en de hele vervoeging van een -er-werkwoord uit je hoofd opschrijven."], "kern": KERN[2:],
    "let": ["Schrijf eerst de **stam** (donn-, parl-, aim-, demand-) en zet er dan de uitgang achter.", "Bij **aimer**: *j'aime* (met j')."], "qs": CONJ})

# ---------- extra: drie werkwoorden uit de woordenlijst met een kleine spellingsverandering (niet de regel van D)
SPF = {"manger": ["mange", "manges", "mange", "mange", "mangeons", "mangez", "mangent"], "commencer": ["commence", "commences", "commence", "commence", "commençons", "commencez", "commencent"],
       "préférer": ["préfère", "préfères", "préfère", "préfère", "préférons", "préférez", "préfèrent"]}
for v, forms in SPF.items():
    TABLES[v] = {"title": v, "rows": [[p, f, ""] for (p, _), f in zip(PR, forms)]}
XW = {"manger": "Bij **nous** blijft de **e** staan, zodat de g zacht blijft: nous man**ge**ons.", "commencer": "Bij **nous** wordt c → **ç**, zodat je een s blijft horen: nous commen**ç**ons.",
      "préférer": "**è** als de uitgang stom is (je, tu, il, ils: préf**è**re, préf**è**rent); **é** bij nous en vous (préf**é**rons, préf**é**rez)."}
sp = []
for v, i in [("manger", 4), ("manger", 5), ("manger", 0), ("commencer", 4), ("commencer", 6), ("préférer", 0), ("préférer", 1), ("préférer", 6), ("préférer", 4), ("préférer", 5)]:
    f = SPF[v][i]; p = PR[i][0]; first = p.split(" / ")[0]
    sp.append({"k": "type", "strict": True, "q": f"Vervoeg **{v}**: **{p}** …", "a": full(p, f), "show": f"{first} {f}", "tab": v, "row": i, "xw": XW[v], "bk": "woordenlijst A en B"})
sp += [{"k": "mc", "q": "Welke vorm is goed?", "opts": ["nous mangeons", "nous mangons", "nous mangions"], "a": 0, "x": XW["manger"], "bk": "woordenlijst A"},
       {"k": "mc", "q": "Welke vorm is goed?", "opts": ["nous commençons", "nous commencons", "nous commenceons"], "a": 0, "x": XW["commencer"], "bk": "woordenlijst A"},
       {"k": "mc", "q": "Welke vorm is goed?", "opts": ["je préfère", "je préfére", "je prefere"], "a": 0, "x": XW["préférer"], "bk": "woordenlijst B"},
       {"k": "mc", "q": "Welke vorm is goed?", "opts": ["nous préférons", "nous préfèrons", "nous preferons"], "a": 0, "x": XW["préférer"], "bk": "woordenlijst B"},
       {"k": "mc", "q": "Max ___ l'addition. (payer)", "opts": ["paye of paie (allebei goed)", "alleen paye", "alleen paie"], "a": 0, "x": "Bij *payer* mag de y in je, tu, il en ils een i worden: je paye / je paie.", "bk": "woordenlijst A"}]
topics.append({"id": "spel", "nav": "Let op: spelling", "title": "Kleine spellingsveranderingen", "pages": "woordenlijst A en B", "bron": [92], "n": 10,
    "doelen": ["Je spelt de vormen van manger, commencer en préférer goed, ook waar ze een beetje van de regel afwijken."],
    "kern": ["De meeste vormen volgen gewoon de regel van D. Alleen hier verandert de spelling een beetje, zodat de **uitspraak** hetzelfde blijft:",
             "**manger** → nous man**ge**ons (de e houdt de g zacht). De rest is gewoon: je mange, vous mangez, ils mangent.",
             "**commencer** → nous commen**ç**ons (ç = s-klank). De rest is gewoon: je commence, ils commencent.",
             "**préférer** → je préf**è**re, tu préf**è**res, il préf**è**re, ils préf**è**rent, maar nous préf**é**rons, vous préf**é**rez.",
             "**payer** → je paye of je paie (allebei goed)."],
    "let": ["*nous mangons* en *nous commencons* zijn fout: de klank zou dan veranderen.", "Bij **préférer**: è bij je/tu/il/ils, é bij nous/vous."], "qs": sp})
ORDER = ["a", "b", "e", "lidw", "gram", "spel", "tabel"]
topics.sort(key=lambda t: ORDER.index(t["id"]))
data = {
    "meta": {"id": "frans-so3", "type": "leer", "brand": "Frans", "sub": "SO · Chapitre 2", "title": "Frans SO chapitre 2", "toets": "SO", "lidw": "de", "dateNote": "Uitgesteld: nieuwe datum nog niet bekend"},
    "instructie": "Vocabulaire A, B en E (Frans → Nederlands en Nederlands → Frans) en Grammaire D: het regelmatige werkwoord op -er.",
    "instructieVerbatim": "LEREN!!!\n\n* VOCABULAIRE: A, B en E.\n\n* GRAMMAIRE: D.",
    "C": "Dit antwoord is zelf afgeleid uit de regel; het boek geeft hier geen antwoord. Check het met je docent.",
    "extra": "Tip uit het boek: oefen ook met Slim stampen in Grandes Lignes en ligne.",
    "tables": TABLES,
    "bronnen": {"pages": [72, 73, 74, 75, 92, 93, 94, 95]},
    "topics": topics,
}
json.dump(data, open(f"{M}/data.json", "w"), ensure_ascii=False, indent=1)
print(len(topics), "onderwerpen", {t["id"]: len(t["qs"]) for t in topics})
