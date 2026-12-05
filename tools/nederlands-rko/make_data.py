"""Maakt nederlands/proefwerk-rko/data.json (leer.js): proefwerk grammatica, redekundig ontleden (H5, H20, H21.2, H22, H37.2 + reader).
Zinnen voor 'rko' (redekundig ontleden): zinsdelen gescheiden door ' / ', functies per zinsdeel: pv ow wg lv mv bwb (x = niet gevraagd).
Antwoorden bij boekopdrachten zijn zelf gemaakt (check: true); de wg/ng-antwoorden en peuterzinnen komen uit de PPT van de docent.
Gebruik: python make_data.py <repo-map>"""
import json, sys
ROOT = sys.argv[1]; MOD = f"{ROOT}/nederlands/proefwerk-rko"
FULL = ['split', 'pv', 'ow', 'wg', 'lv', 'mv', 'bwb']

def R(s, l, steps, bk=None, check=True, q=None, why=None):
    d = {"k": "rko", "s": s, "l": l.split(), "steps": steps, "q": q or ("Ontleed de zin." if steps == FULL else "Zoek in deze zin:")}
    if bk: d["bk"] = bk
    if check: d["check"] = True
    if why: d["why"] = why
    return d
def MC(q, opts, a=0, ctx=None, x=None, bk=None, check=False, keep=False):
    d = {"k": "mc", "q": q, "opts": opts, "a": a}
    for k, v in (("ctx", ctx), ("x", x), ("bk", bk)):
        if v: d[k] = v
    if check: d["check"] = True
    if keep: d["keep"] = True
    return d
def TF(q, a, x=None, ctx=None, check=False):
    d = {"k": "tf", "q": q, "a": a}
    if x: d["x"] = x
    if ctx: d["ctx"] = ctx
    if check: d["check"] = True
    return d
def PICK(q, opts, ok, x=None): return {"k": "pick", "q": q, "opts": opts, "ok": ok, **({"x": x} if x else {})}
def SORT(q, cats, items, check=False): return {"k": "sort", "q": q, "cats": cats, "items": items, **({"check": True} if check else {})}
sl = lambda *n: [{"src": f"slides/s{i:02d}.jpg", "cap": f"PPT dia {i}"} for i in n]
bp = lambda *n: [{"src": f"bronnen/b{i}.jpg", "cap": f"Lesboek blz. {i}"} for i in n]
rp = lambda *n: [{"src": f"bronnen/r{i}.jpg", "cap": f"Reader blz. {i}"} for i in n]

# ---------- zinnen (zinsdelen + functies), per bron ----------
H20_1 = [  # zin, functies, tijd, getal onderwerp, letter
 ("De nieuwe maaltijdservice / zag / het aantal bestellingen met 40 procent groeien.", "ow pv x", "vt", "ev", "a"),
 ("Je / valt / met je neus in de boter.", "ow pv x", "tt", "ev", "b"),
 ("In het Groningse gasbevingsgebied / moeten / alle tot nu toe 1.450 geïnspecteerde panden / worden versterkt.", "bwb pv ow wg", "tt", "mv", "c"),
 ("De brug / werd / gesloten / voor al het zware verkeer.", "ow pv wg x", "vt", "ev", "d"),
 ("Een portie vis per week / verlaagt / het risico op dementie.", "ow pv lv", "tt", "ev", "e"),
 ("Elk afzonderlijk / hebben / jullie / je eigen vragen.", "bwb pv ow lv", "tt", "mv", "f"),
 ("Ik / doe / onderzoek / naar het ontstaan van leven op aarde.", "ow pv x x", "tt", "ev", "g"),
 ("Een onderdeel van 60 euro / verpestte / de Formule-1 race van Ferrari.", "ow pv lv", "vt", "ev", "h"),
]
H20_6 = [
 ("De aarde / warmt / op / als gevolg van menselijk handelen.", "ow pv wg bwb", "tt", "ev", "a"),
 ("Gisteren / heeft / de politie / een inval / gedaan / in een hennepkwekerij.", "bwb pv ow lv wg bwb", "tt", "ev", "b"),
 ("De data / werden / razendsnel / geanalyseerd.", "ow pv bwb wg", "vt", "mv", "c"),
 ("De hersenen van dementerenden / zijn / in kaart gebracht / door artsen van het UMCG.", "ow pv wg x", "tt", "mv", "d"),
 ("Een groot deel van de vluchtelingen / maakt / weinig kans op asiel.", "ow pv x", "tt", "ev", "e"),
 ("Een massa voetbalsupporters / gooide / vuurwerkbommen / op het veld.", "ow pv lv bwb", "vt", "ev", "f"),
 ("Zijn verzameling oldtimers / is / een paar miljoen waard.", "ow pv x", "tt", "ev", "g"),
 ("In Afrika / is / het gemiddeld aantal kinderen per vrouw / enorm / gedaald.", "bwb pv ow bwb wg", "tt", "ev", "h"),
 ("De kleinere stenen van Stonehenge / blijken / afkomstig uit steengroeves in Wales.", "ow pv x", "tt", "mv", "i"),
 ("Op maandag / zijn / alle musea / gesloten.", "bwb pv ow x", "tt", "mv", "j"),
]
H20_2 = [
 ("In deze gemeente / rijdt / de helft van de bewoners / in een Volvo.", "bwb pv ow bwb", "a"),
 ("Zestig journalisten uit twaalf landen / onderzochten / maandenlang / het Europese voetbal.", "ow pv bwb lv", "b"),
 ("In totaal / bevat / dit pakket / twee kilo kaas.", "bwb pv ow lv", "c"),
 ("De Grieken / zijn / erg goed / in groenteschotels.", "ow pv x x", "d"),
 ("De populaire animatieserie Buurman en Buurman / viert / haar veertigste verjaardag.", "ow pv lv", "e"),
 ("De Nederlandse estafetteploeg / heeft / in Canada / zilver / gewonnen.", "ow pv bwb lv wg", "f"),
 ("Via een oproep op Facebook / hebben / we / onze vermiste kat / teruggevonden.", "bwb pv ow lv wg", "h"),
]
H21_6 = [
 ("Voor het eerst / is / een Nederlands huisdier / gekloond.", "bwb pv ow wg", "a"),
 ("Veel mensen / kopen / tegenwoordig / een elektrische auto.", "ow pv bwb lv", "b"),
 ("De oudste menselijke voetafdrukken / zijn / buiten Afrika / gevonden.", "ow pv bwb wg", "c"),
 ("Ik / zou / graag / op die functie / hebben willen solliciteren.", "ow pv bwb x wg", "d"),
 ("Waarom / zit / jij / altijd / zo / te zeuren / over de macht van Google?", "bwb pv ow bwb bwb wg x", "e"),
 ("Siri, de stem van mijn iPhone, / vergist / zich / nooit!", "ow pv wg bwb", "f"),
 ("Ik / zit / lekker in mijn vel.", "ow pv wg", "g"),
 ("De topman van Credit Suisse / ziet / bij nader inzien / af / van een deel van zijn bonus.", "ow pv bwb wg x", "h"),
 ("Het Glazen Huis / krijgt / te maken / met strenge beveiligingsmaatregelen.", "ow pv wg x", "i"),
 ("Door klimaatverandering / is / het ijs op de poolkappen / in rap tempo / aan het smelten.", "bwb pv ow bwb wg", "j"),
]
H21_7 = [
 ("Ik / moet / mijn broer / nodig / eens / aan de tand voelen / over zijn nieuwe vriendin.", "ow pv lv bwb bwb wg x", "a"),
 ("De gymleraar / kon / de klas / niet / in het gareel houden.", "ow pv lv bwb wg", "b"),
 ("De bokser / zag / sterretjes / na de rake klap van zijn tegenstander.", "ow pv wg bwb", "c"),
 ("Heb / jij / weleens / een blauwtje gelopen?", "pv ow bwb wg", "d"),
 ("De frauderende penningmeester / was / met de noorderzon vertrokken.", "ow pv wg", "e"),
 ("Ik / zal / maar / direct / met de deur in huis vallen.", "ow pv bwb bwb wg", "f"),
]
WG_BOEK = [  # voorbeelden lesboek blz. 88 en PPT
 ("Wij / hebben / hem / nooit meer / gezien.", "ow pv lv bwb wg", "Lesboek blz. 88"),
 ("Al Gore / maakt / een tweede klimaatfilm.", "ow pv lv", "Lesboek blz. 88"),
 ("Sam / belde / mij / gisteren / nog heel laat / op.", "ow pv lv bwb bwb wg", "Lesboek blz. 88"),
 ("Ik / vergiste / me / behoorlijk.", "ow pv wg bwb", "Lesboek blz. 88"),
 ("Kim / zit / al de hele avond / te appen.", "ow pv bwb wg", "Lesboek blz. 88"),
 ("Kim / is / al de hele avond / aan het appen.", "ow pv bwb wg", "Lesboek blz. 88"),
 ("Ik / ga / uit mijn dak!", "ow pv wg", "Lesboek blz. 88"),
 ("Hij / is / de kluts kwijt.", "ow pv wg", "Lesboek blz. 88"),
 ("Dit weekend / wil / ik / een spijkerbroek / gaan kopen.", "bwb pv ow lv wg", "PPT dia 22"),
 ("Mijn zusjes / zitten / hun huiswerk / te maken.", "ow pv lv wg", "PPT dia 22"),
 ("Ronald / zou / een brief / hebben willen schrijven.", "ow pv lv wg", "Lesboek blz. 86"),
]
H22_1 = [
 ("Een ontsnapte hond / heeft / korte tijd / het verkeer / ontregeld.", "ow pv bwb lv wg", "a"),
 ("Amsterdam / krijgt / het eerste mopshondencafé van Nederland.", "ow pv lv", "b"),
 ("Engelse baby met zeldzame hartafwijking / overleeft / drie zware operaties.", "ow pv lv", "c"),
 ("De gemeente / zal / extra vrouwentoiletten / op straat / plaatsen / tijdens carnaval.", "ow pv lv bwb wg bwb", "d"),
 ("Een Chinese miljonair / betaalt / bijna 9000 euro / voor een glas whisky.", "ow pv lv x", "e"),
 ("De visboer / wast / zijn handen / na het werken / altijd / grondig.", "ow pv lv bwb bwb bwb", "f"),
 ("De actievoerders / deelden / flyers / uit / aan voorbijgangers.", "ow pv lv wg mv", "g"),
 ("Een Australische tiener / heeft / ternauwernood / een aanval van een witte haai / overleefd.", "ow pv bwb lv wg", "h"),
 ("Archeologen / hebben / in de Noordzee / het wrak van een Duitse onderzeeër uit de Eerste Wereldoorlog / ontdekt.", "ow pv bwb lv wg", "i"),
 ("In Noorwegen / werd / vorige week / een zwaard uit de tijd van de Vikingen / gevonden / door twee jagers.", "bwb pv bwb ow wg x", "j"),
]
H22_2 = [
 ("Eindhoven / heeft / de carnavalsoptocht / afgezegd / vanwege exceptioneel harde windstoten.", "ow pv lv wg bwb", "a"),
 ("Coca-Cola / stelt / een nieuwe CEO / aan.", "ow pv lv wg", "c"),
 ("Je / hebt / je / enorm / vergist / in die calculatie.", "ow pv wg bwb wg x", "d"),
 ("De vrouw van Herman Brood / herinnerde / zich / een mooi moment uit haar leven.", "ow pv wg lv", "e"),
 ("De voor- en tegenstanders van het AZC / schelden / elkaar / uit / tijdens de inspraakavond.", "ow pv lv wg bwb", "f"),
 ("Soms / heb / je / 's ochtends / onder de douche / de beste ideeën.", "bwb pv ow bwb bwb lv", "g"),
 ("Wie van jullie / mag / ik / noteren / als teamleider?", "lv pv ow wg x", "h"),
]
LV_PPT = [
 ("Onder de douche / zingt / hij / altijd / keihard / Satisfaction.", "bwb pv ow bwb bwb lv", "PPT dia 34"),
 ("Pieter / heeft / Anna / gisteren nog / gezien.", "ow pv lv bwb wg", "PPT dia 34"),
 ("Pieter / heeft / haar / gisteren nog / gezien.", "ow pv lv bwb wg", "PPT dia 34"),
 ("Iedereen / verdient / liefde.", "ow pv lv", "PPT dia 34"),
 ("De piloot / hoorde / het gear-down signaal / op tijd.", "ow pv lv bwb", "Lesboek blz. 90"),
 ("Boris / eet / graag / knapperige, gerookte varkensoren.", "ow pv bwb lv", "Lesboek blz. 90"),
]
H22_4 = [
 ("De ober / serveerde / de gasten / een zevengangendiner.", "ow pv mv lv", "a"),
 ("Kinderen / lezen / boeken / voor / aan honden en katten in het asiel.", "ow pv lv wg mv", "b"),
 ("De gearresteerde man / probeerde / de politie / het misverstand / uit te leggen.", "ow pv mv lv wg", "c"),
 ("De oud-coureur / moet / 10 miljoen euro / terugbetalen / aan een voormalige sponsor.", "ow pv lv wg mv", "d"),
 ("Artsen in de VS / schrijven / hun patiënten / te snel / te zware pijnstillers / voor, / aldus experts.", "ow pv mv bwb lv wg x", "e"),
 ("Wil / je / mij / 5 euro / overmaken?", "pv ow mv lv wg", "g"),
 ("De schaatsbond / heeft / het Nederlands kampioenschap skeeleren / toegewezen / aan Heerde.", "ow pv lv wg mv", "h"),
 ("De oplichters / verkochten / voor honderden euro's / neptickets / aan nietsvermoedende klanten / op Marktplaats.", "ow pv bwb lv mv bwb", "i"),
 ("De techmagnaat / schenkt / ieder jaar / miljoenen dollars / aan goede doelen.", "ow pv bwb lv mv", "j"),
]
H22_5 = [
 ("Het publiek in de AFAS Live / geeft / André Hazes jr. / een daverend applaus.", "ow pv mv lv", "a"),
 ("Hillary Clinton / stuurde / Angela Merkel / een e-mail / vanaf haar privé-account.", "ow pv mv lv bwb", "b"),
 ("De nieuwe eigenaar van het restaurant / belooft / de werknemers / een contractverlenging.", "ow pv mv lv", "c"),
 ("Zoiets stoms / zal / mij / nooit meer / gebeuren.", "ow pv mv bwb wg", "d"),
 ("De schrijver Ottolenghi / heeft / een aantal succesvolle culinaire boeken / geschreven.", "ow pv lv wg", "e"),
 ("Daar / zit / een vlek / op je t-shirt.", "bwb pv ow bwb", "f"),
 ("De autoriteiten / weigeren / de vluchtelingen / toegang tot het land.", "ow pv mv lv", "g"),
 ("Voor de examenkandidaten / werd / een groot gala / georganiseerd.", "mv pv ow wg", "h"),
 ("Ik / doneer / af en toe / geld / aan Amnesty International.", "ow pv bwb lv mv", "i"),
 ("Een dieet / volg / je / nooit / zomaar.", "lv pv ow bwb bwb", "j"),
]
MV_PPT = [
 ("Julia en Kim / gaven / een cadeautje / aan hun moeder.", "ow pv lv mv", "PPT dia 35"),
 ("Mijn vriend / geeft / de poes en de hond / hun eten.", "ow pv mv lv", "PPT dia 35"),
 ("Hij / laat / al zijn geld / na / aan goede doelen.", "ow pv lv wg mv", "PPT dia 35"),
 ("Denise / showde / haar moeder / haar nieuwe kleren.", "ow pv mv lv", "PPT dia 34"),
 ("Zij / heeft / de kast / een lik verf / gegeven.", "ow pv mv lv wg", "PPT dia 35"),
 ("De makelaar / gaf / de koper / drie dagen bedenktijd.", "ow pv mv lv", "Lesboek blz. 92"),
 ("Hij / geeft / niemand / het voordeel van de twijfel.", "ow pv mv lv", "Lesboek blz. 92"),
 ("Je / bespaart / jezelf / heel wat werk / op die manier.", "ow pv mv lv bwb", "Lesboek H22 opdr. 7"),
]
H37_6 = [
 ("Je geluksmomenten / kun / je / delen / op Facebook of Instagram!", "lv pv ow wg bwb", "b"),
 ("In het weekend / hangt / kunstenaar Jasper Krabbé / op de bank / met dochter Lotus.", "bwb pv ow bwb bwb", "c"),
 ("Waarom / zegt / een kikker / 'kwak'?", "bwb pv ow lv", "d"),
 ("Mindfulness / helpt / niet / altijd.", "ow pv bwb bwb", "e"),
 ("De berg de Mont Blanc / is / in de afgelopen twee jaar / een centimeter / gekrompen.", "ow pv bwb bwb wg", "f"),
 ("Een Belgisch koppel / heeft / per ongeluk / al hun contante spaargeld / weggegooid / in een vuilnisbak.", "ow pv bwb lv wg bwb", "g"),
 ("Een wandelaar / is / dertig jaar na zijn dood / teruggevonden / in een Zwitserse gletsjer.", "ow pv bwb wg bwb", "h"),
 ("Vanwege een stroomstoring / was / 112 / korte tijd / niet / bereikbaar.", "bwb pv ow bwb bwb x", "i"),
]
H37_7 = [
 ("Met veel risico / remde / Max Verstappen / vlak voor de bocht / op het natte asfalt / achter zijn voorganger.", "bwb pv ow bwb bwb bwb", "a"),
 ("Schumacher / zou / het / nooit / op deze manier / hebben gedaan.", "ow pv lv bwb bwb wg", "b"),
 ("Melania / heeft / een steenrijke man / getrouwd.", "ow pv lv wg", "g"),
 ("Dankzij zijn goede mediatraining / liet / de premier / zich / niet / op de kast jagen.", "bwb pv ow wg bwb wg", "i"),
]
BWB_BOEK = [
 ("Netflix / gaat / wereldwijd / televisieseries / beoordelen.", "ow pv bwb lv wg", "Lesboek blz. 152"),
 ("Direct na afloop van de Gasterra Ladies Run / ontvingen / de deelnemers / een goodiebag.", "bwb pv ow lv", "Lesboek blz. 152"),
 ("Vanwege geldgebrek / stelde / hij / de reparatie / uit.", "bwb pv ow lv wg", "Lesboek blz. 152"),
 ("Henk / gaat / met Ingrid / op vakantie.", "ow pv bwb bwb", "Lesboek blz. 152"),
 ("Wanneer / krijg / je / die nieuwe smartphone?", "bwb pv ow lv", "Lesboek blz. 152"),
 ("Netflix / gaat / vanaf 1 oktober / wereldwijd / televisieseries / beoordelen.", "ow pv bwb bwb lv wg", "PPT dia 36"),
 ("Mindfulness / hielp / niet.", "ow pv bwb", "PPT dia 36"),
 ("Max / hakte / de boom / aan het einde van de werkdag / om.", "ow pv lv bwb wg", "PPT dia 38"),
]
PPT_ZD = [
 ("Ik / wil / met jou / wandelen / op vakantie.", "ow pv bwb wg bwb", "PPT dia 9"),
 ("Nadja / kocht / gisteren / een nieuwe broek / bij de H&M in Rotterdam.", "ow pv bwb lv bwb", "PPT dia 11"),
 ("De leerlingen / zijn / erg goed / in basketballen.", "ow pv x x", "PPT dia 11"),
 ("In Nederland / mag / je / bijna alles / zeggen.", "bwb pv ow lv wg", "Lesboek blz. 82"),
 ("De kleine man / stond / op de stoep.", "ow pv bwb", "PPT dia 5"),
]
bk = lambda h, o, L: f"Lesboek {h} opdr. {o}{L}"
WHY_PASSIEF = {"lv": "Dit is een lijdende (passieve) zin: wat gevonden wordt, is hier het **onderwerp**. Er is geen lijdend voorwerp."}
WHY_ZICH = {"lv": "*je* hoort bij het wederkerende werkwoord *zich vergissen*: het hoort bij het wg. Er is geen lijdend voorwerp."}

T = []
def topic(id, nav, title, pages, bron, doelen, kern, let, beg, qs, **kw):
    T.append({"id": id, "nav": nav, "title": title, "pages": pages, "bron": bron, "doelen": doelen, "kern": kern, "let": let, "beg": beg, "qs": qs, **kw})

# 1 Grammatica (H5 + reader inleiding)
topic("gram", "H5", "Grammatica en het nut ervan", "PPT + reader blz. 3", sl(3, 4, 5, 6) + rp(3),
 ["Je weet wat grammatica is en waarom grammatica nuttig is.", "Je kent het verschil tussen taalkundig en redekundig ontleden.", "Je weet wat metaconcepten zijn en welke je dit jaar leert."],
 ["De regels van een taal noem je **grammatica**. Alle talen hebben regels en dus grammatica. Dit zijn **afspraken** die we met elkaar gemaakt hebben over hoe je de taal gebruikt.",
  "Het Nederlands heeft bv. regels over de **volgorde** waarin je woorden moet gebruiken: *Hij geeft haar een boek.* (niet: *Hij geeft een boek haar*). *De moeder roept het kind.* heeft een andere betekenis dan *Het kind roept de moeder.*",
  "Het **nut** van grammatica: grammatica leert je hoe het hoort in de taal; grammatica leert je beter lezen, schrijven en spreken; grammatica vertelt je ook iets over de cultuur van een land en de taal in het algemeen.",
  "**Taalkundig ontleden (TKO)** = woordsoorten benoemen. **Redekundig ontleden (RKO)** = zinsontleding.",
  "Op de basisschool leer je vaak ontleedtrucjes zoals *wie/wat + onderwerp + gezegde = lijdend voorwerp*. Maar om een taal echt te snappen, moet je verder kijken: naar **metaconcepten**.",
  "**Metaconcepten** = begrippen op een hoger niveau die verbanden leggen, bijvoorbeeld tussen het onderwerp, het lijdend voorwerp en de persoonsvorm. Je leert: **predicatie, valentie, argumenten en adjuncten**.",
  "Met metaconcepten ga je de taal Nederlands beter begrijpen, en ook andere talen (Engels, Duits, Frans) beter begrijpen."],
 ["Een **zinsdeel** (RKO) is iets anders dan een **woordsoort** (TKO): *De kleine man* is één zinsdeel, maar het zijn drie woorden met elk een woordsoort (lidwoord, bijvoeglijk naamwoord, zelfstandig naamwoord).",
  "Grammaticaregels zijn **afspraken**, geen natuurwetten."],
 [["grammatica", "De regels van een taal."], ["taalkundig ontleden", "Woordsoorten benoemen (TKO)."], ["redekundig ontleden", "Zinsontleding: de zin verdelen in zinsdelen en die benoemen (RKO)."],
  ["metaconcepten", "Begrippen op een hoger niveau die verbanden leggen, bijvoorbeeld tussen het onderwerp, het lijdend voorwerp en de persoonsvorm."]],
 [MC("Wat is grammatica?", ["De regels van een taal", "Alle woorden van een taal", "De uitspraak van een taal", "De spelling van moeilijke woorden"], bk="PPT dia 3"),
  TF("Alle talen hebben grammatica.", True, "Alle talen hebben regels en dus grammatica."),
  TF("Grammaticaregels zijn natuurwetten: niemand heeft ze bedacht.", False, "Het zijn afspraken die we met elkaar gemaakt hebben over hoe je de taal gebruikt."),
  MC("Wat laat dit voorbeeld zien?", ["De volgorde van de woorden bepaalt de betekenis", "Beide zinnen betekenen hetzelfde", "De tweede zin is ongrammaticaal", "Het werkwoord staat in een andere tijd"], ctx="*De moeder roept het kind.* — *Het kind roept de moeder.*", bk="PPT dia 3"),
  MC("Welke zin volgt de regels van het Nederlands?", ["Hij geeft haar een boek.", "Hij geeft een boek haar."], keep=True, x="Het Nederlands heeft regels over de volgorde van de woorden.", bk="PPT dia 3"),
  PICK("Wat is het nut van grammatica? Kies er drie.", ["Je leert hoe het hoort in de taal", "Je leert beter lezen, schrijven en spreken", "Het vertelt iets over de cultuur van een land en de taal in het algemeen", "Je hoeft geen woordjes meer te leren", "Je spelt dan vanzelf alles goed"],
       ["Je leert hoe het hoort in de taal", "Je leert beter lezen, schrijven en spreken", "Het vertelt iets over de cultuur van een land en de taal in het algemeen"]),
  MC("Woordsoorten benoemen heet …", ["taalkundig ontleden (TKO)", "redekundig ontleden (RKO)", "predicatie", "valentie"], bk="PPT dia 5"),
  MC("Een zin verdelen in zinsdelen en die benoemen heet …", ["redekundig ontleden (RKO)", "taalkundig ontleden (TKO)", "congruentie", "valentie"], bk="PPT dia 5"),
  SORT("Hoort dit bij taalkundig ontleden (woordsoort) of redekundig ontleden (zinsdeel)?", ["TKO: woordsoort", "RKO: zinsdeel"],
       [["zelfstandig naamwoord", "TKO: woordsoort"], ["lidwoord", "TKO: woordsoort"], ["bijvoeglijk naamwoord", "TKO: woordsoort"], ["voorzetsel", "TKO: woordsoort"],
        ["onderwerp", "RKO: zinsdeel"], ["lijdend voorwerp", "RKO: zinsdeel"], ["meewerkend voorwerp", "RKO: zinsdeel"], ["bijwoordelijke bepaling", "RKO: zinsdeel"]], check=True),
  PICK("Welke metaconcepten leer je dit schooljaar? Kies er vier.", ["predicatie", "valentie", "argumenten", "adjuncten", "congruentie", "spelling"], ["predicatie", "valentie", "argumenten", "adjuncten"]),
  MC("Wat zijn metaconcepten?", ["Begrippen op een hoger niveau die verbanden leggen", "Ontleedtrucjes van de basisschool", "Regels voor de spelling van werkwoorden", "Woorden die uit een andere taal komen"], bk="PPT dia 6"),
  PICK("Waarom leer je met metaconcepten werken? Kies er twee.", ["Je gaat het Nederlands beter begrijpen", "Je gaat andere talen (Engels, Duits, Frans) beter begrijpen", "Je hoeft dan geen zinnen meer te ontleden", "Je hoeft geen regels meer te leren"],
       ["Je gaat het Nederlands beter begrijpen", "Je gaat andere talen (Engels, Duits, Frans) beter begrijpen"]),
  MC("*De kleine man stond op de stoep.* Hoeveel zinsdelen heeft deze zin?", ["3", "4", "6", "7"], x="*De kleine man / stond / op de stoep.* De zin heeft wel 7 woorden.", bk="PPT dia 5", check=True, keep=True)])

# 2 Persoonsvorm (H20)
pvq = [R(s, l, ['pv'], bk("H20", 1, L)) for s, l, t, g, L in H20_1] + [R(s, l, ['pv'], bk("H20", 6, L)) for s, l, t, g, L in H20_6]
pvq += [MC("In welke tijd staat de zin?", ["tegenwoordige tijd", "verleden tijd"], 0 if t == 'tt' else 1, ctx=s.replace(' / ', ' '), bk=bk("H20", 1, L), check=True, keep=True,
           x="De persoonsvorm is **" + s.split(' / ')[l.split().index('pv')] + "**.") for s, l, t, g, L in H20_1]
pvq += [R("Hoe laat / ga / je / morgen / naar het zwembad?", "bwb pv ow bwb bwb", ['pv'], "PPT dia 7", check=False, why={"pv": "Tijdproef: *Hoe laat **ging** je …?* Getalproef: *Hoe laat **gaan** jullie …?* De pv is **ga**."}),
        R("Een schone keuken / leidt / tot gezonder eten.", "ow pv x", ['pv'], "Lesboek blz. 82", check=False),
        R("Zitten / is / het nieuwe roken.", "ow pv x", ['pv'], "Lesboek blz. 82", check=False, why={"pv": "Vraagproef: ***Is** zitten het nieuwe roken?* Tijdproef: *Zitten **was** …* De pv is **is**; *zitten* is hier het onderwerp."})]
pvq += [MC("Welke proef kun je het best gebruiken om de persoonsvorm te vinden?", ["De tijdproef of de getalproef", "De vraagproef", "Het eerste werkwoord van de zin nemen", "Het laatste werkwoord van de zin nemen"], x="De vraagproef werkt niet altijd, bijvoorbeeld als een zin meer persoonsvormen heeft (samengestelde zin).", bk="PPT dia 8"),
        MC("Welke proef is dit?", ["tijdproef", "getalproef", "vraagproef"], ctx="Een schone keuken **leidt** tot gezonder eten. → Een schone keuken **leidde** tot gezonder eten.", keep=True, bk="Lesboek blz. 82"),
        MC("Welke proef is dit?", ["getalproef", "tijdproef", "vraagproef"], ctx="De directies **bespreken** de fusie. → De directie **bespreekt** de fusie.", bk="Lesboek blz. 82"),
        MC("Welke proef is dit?", ["vraagproef", "tijdproef", "getalproef"], ctx="Zitten **is** het nieuwe roken. → **Is** zitten het nieuwe roken?", bk="Lesboek blz. 82"),
        TF("Elke zin heeft een persoonsvorm.", False, "In spreektaal, slogans en reclame staat soms geen persoonsvorm: *Geen idee! Een beetje vreemd, maar wel lekker.*"),
        MC("Kies de goede persoonsvorm.", ["maakt", "maken"], ctx="Een groot deel van de vluchtelingen ___ weinig kans op asiel.", keep=True, x="Het onderwerp is *een groot deel* (enkelvoud), dus de pv is enkelvoud: congruentie.", bk=bk("H20", 6, "e"), check=True),
        MC("Kies de goede persoonsvorm.", ["werden", "werd"], ctx="De data ___ razendsnel geanalyseerd.", keep=True, x="*Data* is meervoud (de gegevens), dus de pv is meervoud.", bk=bk("H20", 6, "c"), check=True),
        MC("Wat betekent **congruentie**?", ["Het onderwerp en de persoonsvorm zijn allebei enkelvoud of allebei meervoud", "De persoonsvorm staat altijd vooraan", "Een zin heeft altijd een onderwerp", "Een zin staat in de verleden tijd"], bk="Lesboek blz. 82"),
        MC("Wat zie je aan de persoonsvorm?", ["De tijd (tt of vt) en het getal (ev of mv)", "Of er een lijdend voorwerp is", "Hoeveel zinsdelen de zin heeft", "Of het een doen- of zijn-zin is"], bk="PPT dia 7")]
topic("pv", "H20", "Persoonsvorm", "Lesboek blz. 82-83", bp(82, 83) + sl(7, 8),
 ["Je leert hoe je de persoonsvorm en het onderwerp herkent in een zin."],
 ["De persoonsvorm is een werkwoordsvorm die hoort bij de belangrijkste ‘persoon’ in een zin: het onderwerp. De persoonsvorm vertelt wat het onderwerp ‘doet’: ‘Urk *ligt* in Flevoland’.",
  "Als de ‘persoon’ (het onderwerp) verandert, verandert in het enkelvoud de uitgang van de persoonsvorm: ik *werk*, jij *werkt*, hij *werkt*; wij, jullie, zij *werken*.",
  "Aan de persoonsvorm zie je of de zin in de **tegenwoordige tijd** of **verleden tijd** staat: Ik *kijk* nooit tv. / Ik *keek* nooit tv.",
  "Als het onderwerp meervoud is, moet de persoonsvorm dat ook zijn. Dat noem je **congruentie**: De politie *patrouilleert* voortdurend. / De agenten *patrouilleren* voortdurend.",
  "**Zo herken je de persoonsvorm:** verander de zin van **tijd** (Een schone keuken *leidt* → *leidde* tot gezonder eten) of verander het onderwerp van **enkelvoud naar meervoud** of andersom (De directies *bespreken* → De directie *bespreekt* de fusie). Het werkwoord dat verandert, is de pv.",
  "Trucje: maak de zin **vragend**; de persoonsvorm staat dan vooraan (*Is* zitten het nieuwe roken?). Let op: de vraagproef werkt niet altijd. Een zin kan meerdere persoonsvormen hebben (samengestelde zinnen). Gebruik daarom altijd de **tijd- of getalproef**."],
 ["*Hoe laat ga je morgen naar het zwembad?* Tijdproef: *ga → ging*. De pv is **ga**.",
  "In spreektaal, slogans en reclame staat soms **geen persoonsvorm**: *Geen idee! Allemaal aan de kant!*",
  "Kijk bij congruentie naar het hele onderwerp: *Een groot deel van de vluchtelingen **maakt** …* (deel = enkelvoud), *De data **werden** …* (data = meervoud)."],
 [["persoonsvorm", "Een werkwoordsvorm die hoort bij de belangrijkste ‘persoon’ in een zin: het onderwerp."],
  ["congruentie", "Overeenstemming in vorm: als het onderwerp meervoud is, moet de persoonsvorm dat ook zijn."]], pvq, n=12)

# 3 Zinsdelen
zdq = [R(s, l, ['split'], bk("H20", 2, L)) for s, l, L in H20_2] + [R(s, l, ['split'], b, check=False) for s, l, b in PPT_ZD]
zdq += [R(s, l, ['split'], bk("H20", 6, L)) for s, l, t, g, L in H20_6 if 'x' not in l.split()]
zdq += [MC("Hoe vind je de grenzen van een zinsdeel?", ["Kijk wat je samen vóór de persoonsvorm kunt zetten", "Tel het aantal woorden", "Zoek alle zelfstandige naamwoorden", "Kijk waar een komma staat"], bk="Lesboek blz. 82"),
        TF("*Op vakantie wil ik wandelen met jou.* Hier staat *op vakantie* vóór de persoonsvorm, dus *op vakantie* is één zinsdeel.", True, "Elk zinsdeel kan voor de persoonsvorm staan."),
        TF("*Erg goed in basketballen* is één zinsdeel in *De leerlingen zijn erg goed in basketballen.*", False, "Het zijn twee zinsdelen met elk een eigen functie: *erg goed* (hoe?) en *in basketballen* (waarin?)."),
        MC("Wat is een zinsdeel?", ["Eén woord of een groepje woorden met een eigen functie in de zin", "Altijd precies één woord", "Een hele zin", "Een woordsoort, zoals een lidwoord"], bk="PPT dia 9"),
        MC("Welke vraag hoort bij *gisteren* in: *Nadja kocht gisteren een nieuwe broek bij de H&M in Rotterdam*?", ["wanneer?", "wie?", "wat?", "waar?"], keep=True, bk="PPT dia 11"),
        MC("Welke vraag hoort bij *bij de H&M in Rotterdam*?", ["waar?", "wanneer?", "wie?", "wat?"], keep=True, ctx="Nadja kocht gisteren een nieuwe broek bij de H&M in Rotterdam.", bk="PPT dia 11")]
topic("zd", "H20", "Zinsdelen", "Lesboek blz. 82 + PPT", bp(82) + sl(9, 10, 11),
 ["Je kunt een zin verdelen in zinsdelen."],
 ["**Redekundig ontleden** = ontleden met zinsdelen. **Zinsdeel** = één woord of een groepje woorden.",
  "Hoe vind je een zinsdeel? **Elk zinsdeel kan voor de persoonsvorm staan**: *Ik / wil / met jou / wandelen / op vakantie.* → *Met jou / wil / ik / wandelen / op vakantie.* → *Op vakantie / wil / ik / wandelen / met jou.*",
  "De persoonsvorm helpt je bij het bepalen van de grenzen van zinsdelen. Alles wat je in gedachten vóór de persoonsvorm kunt plaatsen, is één zinsdeel. Je moet dit stuk zo lang mogelijk maken, maar wel een correcte zin overhouden: *In Nederland / mag / je / bijna alles / zeggen.*",
  "Zinsdelen hebben een betekenis/functie en geven antwoord op een wwwwh-vraag: *Nadja* (wie?) / *kocht* (handeling) / *gisteren* (wanneer?) / *een nieuwe broek* (wat?) / *bij de H&M in Rotterdam* (waar?)."],
 ["*De leerlingen / zijn / erg goed / in basketballen.* *Erg goed in basketballen* niet als één zinsdeel aanstrepen, want het zijn twee betekenissen/functies (hoe? en waarin?).",
  "De persoonsvorm is altijd een zinsdeel op zichzelf. Woordjes als *niet*, *soms* en *altijd* zijn ook elk een apart zinsdeel."],
 [["zinsdeel", "Eén woord of een groepje woorden met een eigen functie in de zin; elk zinsdeel kan voor de persoonsvorm staan."]], zdq)

# 4 Onderwerp
owq = [R(s, l, ['pv', 'ow'], bk("H20", 6, L)) for s, l, t, g, L in H20_6] + [R(s, l, ['pv', 'ow'], bk("H20", 1, L)) for s, l, t, g, L in H20_1 if L in 'cefh']
owq += [MC("Is het onderwerp enkelvoud of meervoud?", ["enkelvoud", "meervoud"], 0 if g == 'ev' else 1, ctx=s.replace(' / ', ' '), keep=True, bk=bk("H20", 6, L), check=True,
           x="Het onderwerp is **" + s.split(' / ')[l.split().index('ow')] + "**.") for s, l, t, g, L in H20_6]
owq += [R("Die kat / spint / op je schoot / voor de gezelligheid.", "ow pv bwb bwb", ['pv', 'ow'], "PPT dia 12", check=False),
        R("Het KNMI / waarschuwt / voor extreem weer.", "ow pv x", ['pv', 'ow'], "PPT dia 12", check=False),
        R("Haar moeder / is / ontzettend blij.", "ow pv x", ['pv', 'ow'], "PPT dia 12", check=False),
        R("Rusland / schendt / het luchtruim van Turkije.", "ow pv lv", ['pv', 'ow'], "Lesboek blz. 84", check=False),
        R("De in Queens geboren 70-jarige Republikein / won / de verkiezingen.", "ow pv lv", ['pv', 'ow'], "Lesboek blz. 84", check=False),
        R("Mix / eerst / de ingrediënten.", "pv bwb lv", ['pv', 'ow'], "Lesboek blz. 84", check=False, why={"ow": "Dit is een zin in de **gebiedende wijs**: die heeft geen onderwerp."}),
        R("Gisteren / heeft / de politie / een inval / gedaan / in een hennepkwekerij.", "bwb pv ow lv wg bwb", ['ow'], bk("H20", 6, "b"))]
owq += [MC("Wat ontbreekt in deze zin?", ["de persoonsvorm", "het onderwerp", "allebei"], a, ctx=c, keep=True, bk=bk("H20", 7, L), check=True, x=x) for c, a, L, x in [
          ("Inleveren vóór 12 uur.", 2, "a", "*Inleveren* is geen persoonsvorm (het verandert niet bij de tijd- of getalproef) en er staat niet wie iets doet."),
          ("Nu ook vissticks in familiepak.", 2, "b", "Er staat geen werkwoord in, dus ook geen persoonsvorm en geen onderwerp."),
          ("Pas op, glad oppervlak.", 1, "c", "*Pas (op)* is een persoonsvorm in de gebiedende wijs. Zinnen in de gebiedende wijs hebben geen onderwerp."),
          ("Gelukkig maar!", 2, "d", "Er staat geen werkwoord in, dus ook geen persoonsvorm en geen onderwerp.")]]
owq += [MC("Welke vraag stel je om het onderwerp te vinden?", ["Wie of wat + persoonsvorm?", "Wie of wat + werkwoordelijk gezegde + onderwerp?", "Aan of voor wie + gezegde + onderwerp + lijdend voorwerp?", "Waar + onderwerp + gezegde?"], bk="Lesboek blz. 84"),
        TF("Een zin in de gebiedende wijs heeft geen onderwerp.", True, "*Mix eerst de ingrediënten.* Ook sommige reclamezinnen hebben geen onderwerp: *Lekker makkelijk!*"),
        MC("Welke rol (argument) is het onderwerp bij valentie?", ["de eerste rol", "de tweede rol", "de derde rol", "geen rol: het is een adjunct"], keep=True, bk="PPT dia 33")]
topic("ow", "H20", "Onderwerp", "Lesboek blz. 84-85", bp(84, 85) + sl(12, 33),
 ["Je leert hoe je de persoonsvorm en het onderwerp herkent in een zin."],
 ["Elke zin gaat over wat iets of iemand doet. Het onderwerp van een zin is het zinsdeel waarin staat wie of wat dat is.",
  "**Zo herken je het onderwerp:** stel de vraag **wie of wat + persoonsvorm?** Het antwoord is het onderwerp: *Rusland* schendt het luchtruim van Turkije. (Wie schendt?)",
  "Verander de persoonsvorm van enkelvoud naar meervoud, dan verandert het onderwerp mee: *Een auto* kost gemiddeld €600 per maand. / *Auto’s* kosten gemiddeld €600 per maand.",
  "Het onderwerp kan **één woord** zijn (*Hij* is de uncoolste artiest uit de popgeschiedenis) of een **woordgroep** (*De in Queens geboren 70-jarige Republikein* won de verkiezingen).",
  "Sommige zinnen hebben **geen onderwerp**: zinnen in de **gebiedende wijs** en sommige reclamezinnen: *Mix eerst de ingrediënten. Lekker makkelijk!*",
  "Het onderwerp is meestal de handelende ‘persoon’ in de zin (agens). Valentie: het is de **eerste rol (argument)** in de zin."],
 ["Het onderwerp staat niet altijd vooraan: *Gisteren heeft **de politie** een inval gedaan.*",
  "Neem het hele zinsdeel: het onderwerp is *Een groot deel van de vluchtelingen*, niet alleen *de vluchtelingen*."],
 [["onderwerp", "Het zinsdeel waarin staat wie of wat iets doet of is; vraag: wie of wat + persoonsvorm?"]], owq, n=12)

# 5 Werkwoordelijk gezegde
wgq = [R(s, l, ['pv', 'wg'], bk("H21", 6, L)) for s, l, L in H21_6] + [R(s, l, ['wg'], bk("H21", 7, L), q="Werkwoordelijke uitdrukking. Zoek in deze zin:") for s, l, L in H21_7]
wgq += [R(s, l, ['pv', 'wg'], b, check=False) for s, l, b in WG_BOEK]
wgq += [MC("Welk werkwoord is het **zelfstandig werkwoord**?", ["schrijven", "zou", "hebben", "willen"], ctx="Ronald zou een brief hebben willen schrijven.", x="Als er meer werkwoorden in de zin staan, is er slechts één het zelfstandig werkwoord.", bk="Lesboek blz. 86"),
        MC("Welk werkwoord is het **zelfstandig werkwoord**?", ["gezien", "hebben"], ctx="Wij hebben hem nooit meer gezien.", x="*hebben* = hulpwerkwoord, *gezien* = zelfstandig werkwoord.", bk="Lesboek blz. 88"),
        MC("Wat doet het hulpwerkwoord in deze zin?", ["Het zet de zin in een bepaalde tijd", "Het zet de zin in een bepaalde vorm (lijdend)", "Het is het zelfstandig werkwoord", "Het is het onderwerp"], ctx="Nienke **zal** een marathon lopen.", bk="Lesboek blz. 86"),
        MC("Wat doet het hulpwerkwoord in deze zin?", ["Het zet de zin in een bepaalde vorm (lijdend)", "Het zet de zin in een bepaalde tijd", "Het is het zelfstandig werkwoord", "Het is het onderwerp"], ctx="Chantal **is** door Wesley gebeld.", bk="Lesboek blz. 86"),
        TF("In een werkwoordelijk gezegde zit altijd maar één zelfstandig werkwoord.", True, "Soms aangevuld met één of meer hulpwerkwoorden."),
        TF("Als de persoonsvorm het enige werkwoord in de zin is, is de persoonsvorm ook het werkwoordelijk gezegde.", True, "*Al Gore **maakt** een tweede klimaatfilm.* (maakt = zww)"),
        MC("Wat hoort er bij een **scheidbaar werkwoord** bij het wg?", ["Beide delen: *belde … op*", "Alleen de persoonsvorm: *belde*", "Alleen het losse deel: *op*", "Niets: het is een bwb"], bk="Lesboek blz. 88"),
        MC("Wat hoort er bij een **wederkerend werkwoord** bij het wg?", ["Een vorm van *zich*: *vergiste me*", "Alleen het werkwoord: *vergiste*", "Het onderwerp: *ik vergiste*", "Niets extra"], bk="Lesboek blz. 88"),
        PICK("Welke woorden horen ook bij het werkwoordelijk gezegde? Kies er drie.", ["te (zit te appen)", "aan het (is aan het appen)", "zich/me bij een wederkerend werkwoord", "het lidwoord van het lijdend voorwerp", "niet"],
             ["te (zit te appen)", "aan het (is aan het appen)", "zich/me bij een wederkerend werkwoord"])]
topic("wg", "H21.2", "Werkwoordelijk gezegde", "Lesboek blz. 86-89", bp(86, 88, 89) + sl(21, 22, 28, 29),
 ["Je leert welke soorten werkwoorden er zijn en hoe je het werkwoordelijk gezegde kunt herkennen."],
 ["Elke zin bevat een gezegde. Het werkwoordelijk gezegde ‘zegt’ wat het onderwerp doet. Het **werkwoordelijk gezegde** bestaat uit de **persoonsvorm en alle andere werkwoorden** in de zin, in de volgorde waarin ze in de zin staan.",
  "In een werkwoordelijk gezegde zit altijd maar **één zelfstandig werkwoord**, soms aangevuld met één of meer **hulpwerkwoorden**.",
  "Een **zelfstandig werkwoord** kan ‘zelfstandig’ in een zin staan en kan niet worden weggelaten: Ronald *schrijft* een brief. **Hulpwerkwoorden** ‘helpen’ de zin in een bepaalde tijd of vorm te zetten en komen niet ‘zelfstandig’ voor: Nienke *zal* een marathon lopen. Wesley *heeft* Chantal gebeld.",
  "Zoek de persoonsvorm en alle andere werkwoorden in de zin: Wij *hebben* hem nooit meer *gezien* (hebben = hww; gezien = zww). Als de persoonsvorm het enige werkwoord is, is de persoonsvorm óók het wg: Al Gore *maakt* een tweede klimaatfilm.",
  "Let op **scheidbare werkwoorden**: beide delen horen bij het wg: Sam *belde* mij gisteren nog heel laat *op*. Let op **wederkerende werkwoorden**: daar hoort een vorm van ‘zich’ bij: Ik *vergiste me* behoorlijk.",
  "De woorden **‘te’ en ‘aan het’** horen ook bij het wg: Kim *zit* al de hele avond *te appen*. Kim *is* al de hele avond *aan het appen*.",
  "Een vaste uitdrukking met een werkwoord (een **werkwoordelijke uitdrukking**) is in zijn geheel het wg: Ik *ga uit mijn dak*! Hij *is de kluts kwijt*."],
 ["Neem alle werkwoorden, in de volgorde van de zin: *Dit weekend wil ik een spijkerbroek gaan kopen* → wg = **wil gaan kopen**.",
  "Vergeet het losse deel van een scheidbaar werkwoord (*op*, *uit*, *aan*, *af*) en *zich/me* niet: die staan vaak ver van de persoonsvorm.",
  "Bij een uitdrukking horen ook de andere woorden bij het wg: *De gymleraar kon de klas niet **in het gareel houden**.*"],
 [["werkwoordelijk gezegde", "De persoonsvorm en alle andere werkwoorden in de zin; het ‘zegt’ wat het onderwerp doet."],
  ["zelfstandig werkwoord", "Een werkwoord dat ‘zelfstandig’ in een zin kan staan en niet kan worden weggelaten."],
  ["hulpwerkwoord", "Een werkwoord dat de zin ‘helpt’ in een bepaalde tijd of vorm te zetten en niet ‘zelfstandig’ voorkomt."],
  ["werkwoordelijke uitdrukking", "Een vaste uitdrukking met een werkwoord; die is in zijn geheel het werkwoordelijk gezegde."]], wgq, n=12)

# 6 Predicatie: wg of ng
PEUTER = [("mama lief", "zijn"), ("papa slapen", "doen"), ("popje stout", "zijn"), ("meloen bah", "zijn"), ("oma breien", "doen"), ("tante zingen", "doen"),
          ("broertje boos", "zijn"), ("treintje tsjoektsjoek", "doen"), ("auto rood", "zijn"), ("Tommie lachen", "doen"), ("hondje blaffen", "doen"), ("snoepje lekker", "zijn")]
VOLW = [("Mama is heel erg lief.", "zijn"), ("Papa gaat lekker slapen.", "doen"), ("De pop was stout.", "zijn"), ("De meloen is vies geworden.", "zijn"), ("Oma zit te breien in haar stoel.", "doen"),
        ("Mijn tante is aan het zingen.", "doen"), ("Mijn broertje wordt al een grote jongen.", "zijn"), ("De trein rijdt over het spoor.", "doen"), ("Onze auto is een wrak.", "zijn"),
        ("Tommie moet lachen.", "doen"), ("Dat hondje zal toch niet gaan blaffen?", "doen"), ("Dat snoepje lijkt mij heel lekker.", "zijn")]
GEZ = [  # PPT dia 23-27: zin, goed antwoord, afleiders
 ("Linda rent hard door het bos.", "wg = rent", ["ng = rent hard", "wg = rent hard door het bos", "ng = is hard"], 25),
 ("Bij de bakker koop ik lekkere gebakjes.", "wg = koop", ["ng = koop lekkere gebakjes", "wg = koop ik", "ng = lekkere"], 25),
 ("Remco is voor altijd mijn vriend.", "ng = is mijn vriend", ["wg = is", "ng = is voor altijd", "wg = is mijn vriend"], 25),
 ("Mascha was eergisteren de hele avond een boek aan het lezen.", "wg = was aan het lezen", ["wg = was lezen", "ng = was een boek", "wg = aan het lezen"], 25),
 ("Tom bleek toch architect te zijn geworden.", "ng = bleek architect te zijn geworden", ["wg = bleek te zijn geworden", "ng = architect", "wg = bleek"], 25),
 ("Mijn broertje zal een heerlijke appeltaart gaan bakken.", "wg = zal gaan bakken", ["wg = zal bakken", "ng = zal een heerlijke appeltaart", "wg = gaan bakken"], 27),
 ("Volgende week gaan we hardlopen in het park.", "wg = gaan hardlopen", ["wg = gaan", "ng = gaan hardlopen", "wg = hardlopen"], 27),
 ("Die nieuwe leraar muziek schijnt heel aardig te zijn.", "ng = schijnt heel aardig te zijn", ["wg = schijnt te zijn", "ng = is aardig", "wg = schijnt"], 27),
 ("Mijn oom is sinds gisteren arts geworden.", "ng = is arts geworden", ["wg = is geworden", "ng = is sinds gisteren", "wg = is arts geworden"], 27),
 ("Hij leert altijd heel goed voor zijn proefwerk.", "wg = leert", ["ng = leert heel goed", "wg = leert altijd", "ng = goed"], 27),
 ("Zullen we vandaag gaan fietsen?", "wg = zullen gaan fietsen", ["wg = gaan fietsen", "ng = zullen fietsen", "wg = zullen"], 27),
 ("Het stoere meisje is autocoureur geworden.", "ng = is autocoureur geworden", ["wg = is geworden", "ng = is stoer", "wg = is autocoureur geworden"], 23),
 ("Mijn pa is de allerliefste vader van de hele wereld.", "ng = is de allerliefste vader van de hele wereld", ["wg = is", "ng = is mijn pa", "wg = is de allerliefste vader"], 23),
 ("Die vrouw was een beroemde dokter.", "ng = was een beroemde dokter", ["wg = was", "ng = was beroemd", "wg = was een beroemde dokter"], 21),
]
predq = [SORT("Peuterzinnetjes: zit er tussen de twee woorden een doen-betekenis of een zijn-betekenis?", ["doen", "zijn"], [[a, b] for a, b in PEUTER]),
         SORT("Doen-predicatie (wg) of zijn-predicatie (ng)?", ["doen (wg)", "zijn (ng)"], [[a, b + (" (wg)" if b == "doen" else " (ng)")] for a, b in VOLW])]
predq += [MC("Wat is het gezegde?", [a] + d, ctx=s, bk=f"PPT dia {n}", x=("Doen-predicatie: alle werkwoorden in de zin." if a.startswith("wg") else "Zijn-predicatie: alle werkwoorden + het naamwoordelijk deel.")) for s, a, d, n in GEZ]
predq += [MC("Is dit een doen-predicatie of een zijn-predicatie?", ["doen-predicatie", "zijn-predicatie"], 0 if a.startswith("wg") else 1, ctx=s, keep=True, bk=f"PPT dia {n}") for s, a, d, n in GEZ]
predq += [MC("Uit welke twee delen bestaat een **naamwoordelijk gezegde**?", ["Alle werkwoorden + het naamwoordelijk deel (bn of zn)", "De persoonsvorm + het onderwerp", "Het zelfstandig werkwoord + de hulpwerkwoorden", "Het onderwerp + het lijdend voorwerp"], bk="Reader blz. 4"),
          MC("Welke soort predicatie hoort bij het **werkwoordelijk** gezegde?", ["doen-predicatie", "zijn-predicatie"], keep=True, bk="Reader blz. 4"),
          MC("Welke woordsoort is het kernwoord bij een zin met een **zijn-kern**?", ["een naamwoord (bijvoeglijk of zelfstandig naamwoord)", "een zelfstandig werkwoord", "een hulpwerkwoord", "een voorzetsel"], bk="PPT dia 19"),
          MC("Welke woordsoort is het kernwoord bij een zin met een **doen-kern**?", ["een werkwoord (zelfstandig werkwoord)", "een naamwoord", "een lidwoord", "een voorzetsel"], bk="PPT dia 19"),
          TF("*Mijn tante is aan het zingen.* Dit is een zijn-predicatie, want er staat *is* in.", False, "De tante **doet** iets: zingen. wg = is aan het zingen. Kijk naar de betekenis van de hele zin.", check=True),
          MC("Wat wordt er in iedere zin uitgedrukt?", ["Iemand of iets doet iets, of iemand of iets is iets", "Wie of wat de persoonsvorm is", "Hoeveel zinsdelen er zijn", "In welke tijd de zin staat"], bk="Reader blz. 4")]
topic("pred", "Reader", "Predicatie: wg of ng?", "Reader blz. 4-5 + PPT", rp(4, 5) + sl(14, 16, 18, 19, 20, 21, 23, 25, 27),
 ["Je kent de twee soorten predicatie: doen-predicatie en zijn-predicatie.", "Je weet het verschil tussen het werkwoordelijk gezegde (wg) en het naamwoordelijk gezegde (ng)."],
 ["Predicatie klinkt als een moeilijk woord, maar het komt op het volgende neer. In iedere zin wordt iets uitgedrukt, namelijk: iemand of iets **doet iets**, of iemand of iets **is iets**. Deze twee soorten noemen we predicatie.",
  "Er zijn dus twee soorten predicatie: **doen-predicatie**: *Papa gaat slapen.* (Papa doet iets, namelijk gaan slapen.) **zijn-predicatie**: *Mama is lief.* (Mama is iets, namelijk lief.)",
  "Voordat je gaat ontleden, kijk je eerst naar dit verschil: is het een ‘doen’ of een ‘zijn’? Daarna kun je volgende stappen zetten voor het ontleden.",
  "**Werkwoordelijk gezegde = doen-predicatie** (actie, handeling): alle werkwoorden in de zin. *Papa gaat slapen.* wg = gaat slapen",
  "**Naamwoordelijk gezegde = zijn-predicatie** (toestand, eigenschap): alle werkwoorden in de zin + **naamwoordelijk deel** (bijvoeglijk of zelfstandig naamwoord). *Mama is lief.* ng = is lief. *Die vrouw was een beroemde dokter.* ng = was een beroemde dokter",
  "Bij zinnen met een doen-kern is het kernwoord een **werkwoord** (zelfstandig werkwoord), dus wg. Bij zinnen met een zijn-kern is het kernwoord een **naamwoord** (bn of zn), dus ng.",
  "Zinnen met een ng hoef je niet helemaal te ontleden, maar je moet wel het verschil tussen wg en ng weten."],
 ["Kijk naar de betekenis van de hele zin, niet alleen naar één woord: *Mijn tante **is aan het zingen*** is doen (wg), *Mijn oom **is arts geworden*** is zijn (ng).",
  "Bij een ng hoort het naamwoordelijk deel bij het gezegde: *Remco is voor altijd mijn vriend* → ng = **is mijn vriend** (*voor altijd* hoort er niet bij)."],
 [["predicatie", "Datgene dat wordt uitgedrukt in een zin, namelijk: iemand of iets doet iets, of iemand of iets is iets. Bij zinnen heb je te maken met een ‘doen-predicatie’ of een ‘zijn-predicatie’."],
  ["naamwoordelijk gezegde", "Het gezegde bij een zijn-predicatie: alle werkwoorden in de zin + het naamwoordelijk deel (bijvoeglijk of zelfstandig naamwoord)."]],
 predq, fig=[["slides/s18.jpg", "De kinderzinnetjes uitgewerkt tot volwassen zinnen: doen-kern of zijn-kern? (PPT dia 18)"]])

# 7 Lijdend voorwerp
lvq = [R(s, l, ['wg', 'ow', 'lv'], bk("H22", 1, L), why=WHY_PASSIEF if L == 'j' else None) for s, l, L in H22_1]
lvq += [R(s, l, ['wg', 'ow', 'lv'], bk("H22", 2, L), why=WHY_ZICH if L == 'd' else None) for s, l, L in H22_2]
lvq += [R(s, l, ['lv'], b, check=False) for s, l, b in LV_PPT]
lvq += [R("Gisteren / wandelde / Sylvia / langs het strand.", "bwb pv ow bwb", ['lv'], "Reader blz. 6", check=False, why={"lv": "*wandelen* heeft valentie 1: iemand wandelt. Er is geen lijdend voorwerp."})]
lvq += [MC("Wat gebeurt er met het lijdend voorwerp als je van een actieve zin een passieve zin maakt?", ["Het wordt het onderwerp", "Het verdwijnt", "Het wordt het meewerkend voorwerp", "Het wordt een bijwoordelijke bepaling"], ctx="Ik eet *een appel*. → *Een appel* wordt door mij gegeten.", bk="Lesboek blz. 90"),
        TF("Een lijdend voorwerp kan met een voorzetsel beginnen.", False, "Een lijdend voorwerp begint nooit met een voorzetsel!"),
        MC("Welke vraag stel je om het lijdend voorwerp te vinden?", ["Wie of wat + werkwoordelijk gezegde + onderwerp?", "Wie of wat + persoonsvorm?", "Aan of voor wie + gezegde + onderwerp + lijdend voorwerp?", "Wanneer + onderwerp + gezegde?"], bk="Lesboek blz. 90"),
        PICK("Wat kan een lijdend voorwerp zijn? Kies er drie.", ["een zelfstandig naamwoord", "een woordgroep met een zelfstandig naamwoord als kern", "een persoonlijk voornaamwoord (hem, haar)", "een woordgroep die met een voorzetsel begint"],
             ["een zelfstandig naamwoord", "een woordgroep met een zelfstandig naamwoord als kern", "een persoonlijk voornaamwoord (hem, haar)"]),
        MC("Welke rol (argument) is het lijdend voorwerp bij valentie?", ["de tweede rol", "de eerste rol", "de derde rol", "geen rol: het is een adjunct"], keep=True, bk="PPT dia 34")]
topic("lv", "H22", "Lijdend voorwerp", "Lesboek blz. 90-91", bp(90, 91) + sl(34),
 ["Je leert hoe je het lijdend voorwerp en het meewerkend voorwerp herkent in een zin."],
 ["In sommige zinnen ondergaat iets of iemand de ‘werking’ van het gezegde. Dit zinsdeel wordt het **lijdend voorwerp** genoemd. ‘Lijden’ is een ouderwets woord voor ‘ondergaan’.",
  "**Zo herken je het lijdend voorwerp:** stel de vraag **wie of wat + werkwoordelijk gezegde + onderwerp?** De piloot hoorde *het gear-down signaal* op tijd. (Wat hoorde de piloot?)",
  "Het lijdend voorwerp kan één woord zijn of een woordgroep en **begint nooit met een voorzetsel**: Zij ziet *hem*. Máxima doet *iets* voor het kunstonderwijs. Boris eet graag *knapperige, gerookte varkensoren*.",
  "Als je van een actieve zin een passieve zin maakt, wordt het lijdend voorwerp het **onderwerp**: Ik eet *een appel*. → *Een appel* wordt door mij gegeten.",
  "Het lv is meestal de **patiëns**: de ‘persoon’ die de handeling ondergaat. Valentie: het is de **tweede rol (argument)** in de zin."],
 ["Niet elke zin heeft een lijdend voorwerp: *Gisteren wandelde Sylvia langs het strand.*",
  "In een lijdende (passieve) zin is er geen lv: *In Noorwegen werd een zwaard gevonden.* Daar is *een zwaard* het onderwerp.",
  "Het lv kan vooraan staan: ***Een dieet** volg je nooit zomaar.* En *zich/je/me* bij een wederkerend werkwoord is geen lv, dat hoort bij het wg."],
 [["lijdend voorwerp", "Het zinsdeel dat de ‘werking’ van het gezegde ondergaat; vraag: wie of wat + werkwoordelijk gezegde + onderwerp?"]], lvq)

# 8 Meewerkend voorwerp
mvq = [R(s, l, ['lv', 'mv'], bk("H22", 4, L)) for s, l, L in H22_4] + [R(s, l, ['lv', 'mv'], bk("H22", 5, L)) for s, l, L in H22_5]
mvq += [R(s, l, ['lv', 'mv'], b, check=b.startswith("Lesboek H22")) for s, l, b in MV_PPT]
mvq += [MC("In welke zin krijgt **het meisje** iets beloofd?", ["De jongen belooft het meisje gouden bergen.", "Het meisje belooft de jongen gouden bergen."], keep=True, x="Zonder *aan* staat het meewerkend voorwerp vóór het lijdend voorwerp: *het meisje* is het mv in de eerste zin.", bk=bk("H22", 6, "a"), check=True),
        MC("Hoe controleer je of een zinsdeel een meewerkend voorwerp is?", ["Je kunt er *aan* of *voor* bij denken, of het weglaten", "Het begint altijd met een lidwoord", "Het staat altijd aan het eind van de zin", "Het is altijd een persoon"], bk="Lesboek blz. 92"),
        MC("Wat is het meewerkend voorwerp?", ["haar", "Sanne", "€100", "er is geen"], ctx="Sanne is (aan) haar €100 schuldig.", keep=True, bk="Lesboek blz. 92"),
        MC("Wat is het meewerkend voorwerp?", ["tegen haar", "niets", "Hij", "er is geen"], ctx="Hij zei niets tegen haar.", keep=True, x="Je kunt ook zeggen: *Hij zei (aan) haar niets.* Zij krijgt (niets) te horen.", bk="Lesboek blz. 93", check=True),
        TF("Een meewerkend voorwerp is altijd een persoon.", False, "Meestal een levend wezen of een instantie, maar soms een ding of iets abstracts: *Zij heeft **de kast** een lik verf gegeven.*"),
        MC("Welke rol (argument) is het meewerkend voorwerp bij valentie?", ["de derde rol", "de eerste rol", "de tweede rol", "geen rol: het is een adjunct"], keep=True, bk="PPT dia 35")]
topic("mv", "H22", "Meewerkend voorwerp", "Lesboek blz. 92-93", bp(92, 93) + sl(35),
 ["Je leert hoe je het lijdend voorwerp en het meewerkend voorwerp herkent in een zin."],
 ["In sommige zinnen is er naast een onderwerp en lijdend voorwerp ook nog een derde partij. Dit is iemand die iets krijgt of verneemt of iemand voor wie iets wordt gedaan. Dit zinsdeel wordt het **meewerkend voorwerp** genoemd, omdat het ‘meewerkt’ aan wat het onderwerp ‘doet’.",
  "**Zo herken je het meewerkend voorwerp:** noteer eerst het ow, wg en lv. Stel dan de vraag **aan of voor wie of wat + gezegde + onderwerp + lijdend voorwerp?** De makelaar gaf *de koper* drie dagen bedenktijd. Zal ik een kopje koffie *voor je* zetten?",
  "Het meewerkend voorwerp kan één woord zijn of een woordgroep: De Rijdende Rechter zegt *hun* de waarheid. Hij geeft *niemand* het voordeel van de twijfel.",
  "Trucje: als er geen ‘aan’ of ‘voor’ in het zinsdeel staat, moet je het erbij kunnen denken: Sanne is (aan) *mij* €100 schuldig. Hij schenkt (voor) *haar* een glas wijn in.",
  "Het mv is meestal een levend wezen of een instantie (de **recipiëns** = de ontvangende ‘persoon’), maar soms ook een ding of iets abstracts: Zij heeft *de kast* een lik verf gegeven. Zij geven prioriteit *aan samenwerking*.",
  "Valentie: het mv is de **derde rol (argument)** in de zin."],
 ["Zonder *aan/voor* staat het mv vóór het lv: *De ober serveerde **de gasten** een zevengangendiner.* Draai je ze om, dan verandert de betekenis.",
  "Niet elk zinsdeel met *voor* is een mv: in *De oplichters verkochten **voor honderden euro's** neptickets* gaat het om hoeveel (bwb). Vraag: aan/voor **wie**?",
  "Ook *jezelf* kan mv zijn: *Je bespaart **jezelf** heel wat werk op die manier.*"],
 [["meewerkend voorwerp", "Iemand die iets krijgt of verneemt of iemand voor wie iets wordt gedaan; vraag: aan of voor wie + gezegde + onderwerp + lijdend voorwerp?"]], mvq)

# 9 Bijwoordelijke bepaling
bwbq = [R(s, l, ['bwb'], bk("H37", 6, L)) for s, l, L in H37_6] + [R(s, l, ['bwb'], b, check=False) for s, l, b in BWB_BOEK]
bwbq += [PICK("Welke vragen horen bij een bijwoordelijke bepaling? Kies er vier.", ["waar?", "wanneer?", "waarom?", "hoe?", "wie of wat + persoonsvorm?", "aan of voor wie?"], ["waar?", "wanneer?", "waarom?", "hoe?"]),
         TF("*niet* is een aparte bijwoordelijke bepaling.", True, "Woorden als *niet, soms, al, zelfs, misschien, toch, ook* zijn altijd afzonderlijke bijwoordelijke bepalingen."),
         TF("In een zin kan maar één bijwoordelijke bepaling staan.", False, "In een zin kunnen verschillende bijwoordelijke bepalingen voorkomen."),
         TF("In *Wanneer krijg je die nieuwe smartphone?* is *Wanneer* een bijwoordelijke bepaling.", True, "Ook het vraagwoord zelf kan een bijwoordelijke bepaling zijn."),
         MC("Welk vraagwoord is **géén** bijwoordelijke bepaling?", ["wie", "waar", "wanneer", "waarom"], keep=True, x="Vragende voornaamwoorden als *wie/wat*, *welke* en *wat voor een* zijn geen bwb.", bk="PPT dia 37"),
         MC("Wat is de bijwoordelijke bepaling volgens de metaconcepten?", ["een adjunct: een extra rol, niet essentieel", "een argument: een rol die nodig is", "het onderwerp", "het gezegde"], bk="PPT dia 36")]
topic("bwb", "H37.2", "Bijwoordelijke bepaling", "Lesboek blz. 152-153", bp(152, 153) + sl(36, 37),
 ["Je leert hoe je de bijwoordelijke bepaling herkent in een zin."],
 ["De **bijwoordelijke bepaling** geeft extra informatie bij het gezegde, bijvoorbeeld wanneer (tijd), waar (plaats) of waarom (reden) iets gebeurt. In een zin kunnen verschillende bijwoordelijke bepalingen voorkomen.",
  "**Zo herken je de bwb:** stel de vraag **waar(heen) / wanneer / waarom / met wie of wat + onderwerp + gezegde?** Netflix gaat *wereldwijd* televisieseries beoordelen. *Direct na afloop van de Gasterra Ladies Run* ontvingen de deelnemers een goodiebag. *Vanwege geldgebrek* stelde hij de reparatie uit. Henk gaat *met Ingrid* op vakantie.",
  "Er zijn nog meer vragen te bedenken: waardoor? waarmee? hoe? hoeveel? Ook het **vraagwoord** zelf kan een bwb zijn: *Wanneer* krijg je die nieuwe smartphone?",
  "Sommige woorden zijn altijd **afzonderlijke** bijwoordelijke bepalingen, bijvoorbeeld: *niet, soms, al, zelfs, misschien, toch, ook*.",
  "Bwb = meestal de zinsdelen die overblijven. Zoek dus eerst: pv, ow, wg, lv en mv.",
  "Metaconcept: de bwb is een **adjunct**: een extra rol, niet essentieel."],
 ["*niet*, *nooit*, *soms*, *altijd* zijn elk een **aparte** bwb: *Mindfulness / helpt / niet / altijd.*",
  "*wie/wat*, *welke* en *wat voor een* zijn geen bwb (dat zijn vragende voornaamwoorden). *Waar, wanneer, waarom, hoe* wel.",
  "Kun je vragen *aan/voor wie?*, dan is het een meewerkend voorwerp, geen bwb."],
 [["bijwoordelijke bepaling", "Een zinsdeel dat extra informatie geeft bij het gezegde, bijvoorbeeld wanneer (tijd), waar (plaats) of waarom (reden) iets gebeurt."]], bwbq)

# 10 Valentie, argumenten en adjuncten
VAL = [("lopen", 1, False), ("wandelen", 1, False), ("maken", 2, False), ("kopen", 2, False), ("geven", 3, False), ("slapen", 1, True), ("lachen", 1, True), ("vernielen", 2, True), ("ontdekken", 2, True)]
valq = [MC(f"Welke valentie heeft het werkwoord *{w}*?", ["1", "2", "3"], v - 1, keep=True, check=c, x={1: "Iemand (1) " + w + ".", 2: "Iemand (1) … iets (2).", 3: "Iemand (1) geeft iets (2) aan iemand (3)."}[v], bk=None if c else "Reader blz. 7") for w, v, c in VAL]
valq += [TF("Is dit een grammaticaal kloppende zin?", a, ctx=c, x=x) for c, a, x in [
          ("Karel koopt.", False, "*kopen* heeft twee argumenten nodig: iemand koopt iets."), ("Koopt een krant.", False, "Het eerste argument ontbreekt: wie koopt?"),
          ("Sylvia wandelde.", True, "*wandelen* heeft valentie 1: Sylvia is genoeg."), ("Gisteren wandelde langs het strand.", False, "Zonder het argument *Sylvia* wordt de zin ongrammaticaal.")]]
valq += [R(s, l, st, b, check=c) for s, l, st, b, c in [
          ("Gisteren / wandelde / Sylvia / langs het strand.", "bwb pv ow bwb", ['arg', 'adj'], "Reader blz. 6", False),
          ("Max / hakte / de boom / aan het einde van de werkdag / om.", "ow pv lv bwb wg", ['arg', 'adj'], "PPT dia 38", False),
          ("Mohammed / geeft / een bos bloemen / aan zijn moeder.", "ow pv lv mv", ['arg'], "Reader blz. 7", False),
          ("Desi / maakt / een tekening.", "ow pv lv", ['arg'], "Reader blz. 7", False),
          ("Karel / koopt / een krant.", "ow pv lv", ['arg'], "Reader blz. 7", False),
          ("De ober / serveerde / de gasten / een zevengangendiner.", "ow pv mv lv", ['arg'], bk("H22", 4, "a"), True),
          ("Mindfulness / helpt / niet / altijd.", "ow pv bwb bwb", ['adj'], bk("H37", 6, "e"), True),
          ("Vanwege geldgebrek / stelde / hij / de reparatie / uit.", "bwb pv ow lv wg", ['arg', 'adj'], "Lesboek blz. 152", True),
          ("Soms / heb / je / 's ochtends / onder de douche / de beste ideeën.", "bwb pv ow bwb bwb lv", ['arg', 'adj'], bk("H22", 2, "g"), True),
          ("Een Belgisch koppel / heeft / per ongeluk / al hun contante spaargeld / weggegooid / in een vuilnisbak.", "ow pv bwb lv wg bwb", ['arg', 'adj'], bk("H37", 6, "g"), True)]]
valq += [MC("Welk zinsdeel is een **adjunct**?", ["de bijwoordelijke bepaling", "het onderwerp", "het lijdend voorwerp", "het meewerkend voorwerp"], bk="PPT dia 36"),
         MC("Hoe zie je of een woordgroep een adjunct is?", ["Je kunt hem weglaten en de zin klopt nog", "Hij staat altijd vooraan", "Hij begint altijd met een voorzetsel", "Het is altijd een werkwoord"], bk="Reader blz. 6"),
         MC("Wat is **valentie**?", ["Het aantal argumenten dat een werkwoord bij zich heeft", "Het aantal woorden in een zin", "Het aantal werkwoorden in het gezegde", "Het aantal bijwoordelijke bepalingen"], bk="Reader blz. 7"),
         MC("*Iemand (1) maakt iets (2).* Welke zinsdelen zijn hier de argumenten (1) en (2)?", ["(1) onderwerp, (2) lijdend voorwerp", "(1) lijdend voorwerp, (2) onderwerp", "(1) onderwerp, (2) bijwoordelijke bepaling", "(1) meewerkend voorwerp, (2) lijdend voorwerp"], bk="PPT dia 33-35", check=True)]
topic("val", "Reader", "Valentie, argumenten en adjuncten", "Reader blz. 6-8 + PPT", rp(6, 7, 8) + sl(31, 32, 38),
 ["Je weet wat valentie, argumenten en adjuncten zijn.", "Je kunt zeggen hoeveel argumenten een werkwoord nodig heeft.", "Je kunt in een zin de argumenten en de adjuncten aanwijzen."],
 ["In een zin staat een werkwoord. Bij een werkwoord hoort een woordgroep of horen woordgroepen om een grammaticaal kloppende zin te kunnen maken. Zulke vereiste woordgroepen noemen we **argumenten**.",
  "*Gisteren wandelde Sylvia langs het strand.* Bij het werkwoord *wandelen* hoort minimaal één deelnemer, want *iemand wandelt*. Zonder dit argument wordt de zin ongrammaticaal: ✗ *Gisteren wandelde langs het strand.*",
  "De woordgroepen *gisteren* en *langs het strand* zijn niet per se nodig. Ze geven extra informatie maar zijn niet vereist voor een juiste zin. Zulke woordgroepen noemen we **adjuncten**. Die kun je dus eventueel weglaten: *Sylvia wandelde.*",
  "Ieder werkwoord heeft een bepaald aantal argumenten bij zich. Bij *kopen* zijn er twee argumenten vereist, want iemand koopt iets: *Karel koopt een krant.* (✗ *Karel koopt.* ✗ *Koopt een krant.*) Het aantal argumenten dat hoort bij een werkwoord noemen we **valentie**.",
  "**Valentie 1:** *lopen*: Patrica loopt. Iemand (1) loopt. **Valentie 2:** *maken*: Desi maakt een tekening. Iemand (1) maakt iets (2). **Valentie 3:** *geven*: Mohammed geeft een bos bloemen aan zijn moeder. Iemand (1) geeft iets (2) aan iemand (3).",
  "Koppeling met de zinsdelen: het **onderwerp** is de eerste rol (argument), het **lijdend voorwerp** de tweede rol, het **meewerkend voorwerp** de derde rol. De **bijwoordelijke bepaling** is een **adjunct**: een extra rol, niet essentieel."],
 ["Valentie telt alleen de **argumenten**, niet alle zinsdelen: *Gisteren wandelde Sylvia langs het strand* heeft vier zinsdelen, maar *wandelen* heeft valentie 1.",
  "Twijfel je? Laat het zinsdeel weg. Klopt de zin nog, dan is het een adjunct; klopt hij niet meer, dan is het een argument."],
 [["argumenten", "Vereiste woordgroepen in een zin voor een grammaticaal kloppende zin."], ["adjuncten", "Woordgroepen in een zin voor extra informatie maar niet vereist voor een grammaticaal kloppende zin."],
  ["valentie", "Het aantal argumenten dat een werkwoord bij zich heeft om een grammaticaal kloppende zin te kunnen vormen."]], valq)

# 11 Hele zinnen ontleden (zinnen zonder ng, zonder vzv en zonder 'x')
POOL = ([(s, l, bk("H20", 2, L)) for s, l, L in H20_2] + [(s, l, bk("H20", 6, L)) for s, l, t, g, L in H20_6] + [(s, l, bk("H21", 6, L)) for s, l, L in H21_6]
        + [(s, l, bk("H22", 1, L)) for s, l, L in H22_1] + [(s, l, bk("H22", 2, L)) for s, l, L in H22_2] + [(s, l, bk("H22", 4, L)) for s, l, L in H22_4]
        + [(s, l, bk("H22", 5, L)) for s, l, L in H22_5] + [(s, l, bk("H37", 6, L)) for s, l, L in H37_6] + [(s, l, bk("H37", 7, L)) for s, l, L in H37_7]
        + [(s, l, b) for s, l, b in WG_BOEK + LV_PPT + MV_PPT + BWB_BOEK + PPT_ZD])
seen, zinq = set(), []
for s, l, b in POOL:
    if 'x' in l.split() or s in seen or any(w in s for w in ('Kim /', 'Sam /', 'gisteren nog', 'Dankzij')): continue  # zinsdeelgrenzen daar niet eenduidig
    seen.add(s); zinq.append(R(s, l, FULL, b, why=WHY_PASSIEF if 'Noorwegen' in s else None))
topic("zin", "Alles", "Hele zinnen ontleden", "alle zinsdelen", sl(37),
 ["Je kunt een zin verdelen in zinsdelen en elk zinsdeel benoemen: pv, ow, wg, lv, mv en bwb."],
 ["Werk altijd in deze **volgorde**: 1. zet strepen tussen de **zinsdelen** (wat kan vóór de pv staan?); 2. zoek de **persoonsvorm** (tijd- of getalproef); 3. zoek het **onderwerp** (wie/wat + pv?); 4. zoek het **werkwoordelijk gezegde** (pv + alle andere werkwoorden);",
  "5. zoek het **lijdend voorwerp** (wie/wat + wg + ow?); 6. zoek het **meewerkend voorwerp** (aan/voor wie + wg + ow + lv?); 7. wat overblijft, is meestal een **bijwoordelijke bepaling** (waar? wanneer? waarom? hoe?).",
  "Niet elke zin heeft een lijdend voorwerp, meewerkend voorwerp of bijwoordelijke bepaling. Is er geen, kies dan **Er is geen …**."],
 ["Het wg kan uit losse stukjes bestaan: *Dit weekend **wil** ik een spijkerbroek **gaan kopen**.*",
  "Een lv of mv kan ook vooraan staan: ***Een dieet** volg je nooit zomaar.* / ***Voor de examenkandidaten** werd een groot gala georganiseerd.*"],
 [], zinq, n=5, bronTitle="PPT dia 37")

# ---------- module ----------
INSTR = """Toets grammatica (RKO):H5 H20  H21.2 H22 H37.2 + reader



Deze toets gaat over:

(H5) grammatica en het nut van grammatica (lezen)
H20: persoonsvorm en onderwerp
H21.2: werkwoordelijk gezegde
H22: lijdend voorwerp en meewerkend voorwerp
H37.2: bijwoordelijke bepaling
Reader: predicatie, werkwoordelijk en naamwoordelijk gezegde, valentie, argumenten, adjuncten
Leer de stof via je lesboek, de reader, je eigen aantekeningen en de PPT!

Zorg er ook voor dat je voldoende geoefend hebt via de opdrachten die in de lessen zijn gemaakt en besproken."""
data = {
 "meta": {"id": "nederlands-pw-rko", "type": "leer", "brand": "Nederlands", "sub": "Proefwerk · Redekundig ontleden", "title": "Proefwerk grammatica",
          "toets": "proefwerk", "lidw": "het", "examDate": "2026-12-11", "acc": False},
 "instructie": "Redekundig ontleden: persoonsvorm, onderwerp, werkwoordelijk gezegde, lijdend en meewerkend voorwerp, bijwoordelijke bepaling, plus predicatie, valentie, argumenten en adjuncten.",
 "instructieVerbatim": "\n".join(x.rstrip() for x in INSTR.splitlines()),
 "C": "Dit antwoord komt niet uit een antwoordenboek. Twijfel je? Vraag het je docent.",
 "extra": "Maak ook de opdrachten uit de les nog eens, en de oefenbladen of de oefentoets als je die hebt.",
 "bkLabel": "Bron", "bronLabel": "Boek, reader, PPT en instructie",
 "topics": T,
 "bronnen": {"pages": bp(82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 150, 151, 152, 153) + rp(3, 4, 5, 6, 7, 8),
             "files": [{"title": "PowerPoint Grammatica redekundig ontleden (PDF)", "href": "bronnen/grammatica-rko.pdf", "note": "43 dia's"}]},
}
json.dump(data, open(f"{MOD}/data.json", "w"), ensure_ascii=False, indent=0)
print("ok", [(t['id'], len(t['qs'])) for t in T], sum(len(t['qs']) for t in T))
