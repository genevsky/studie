"""Maakt geschiedenis/proefwerk-2/data.json (leer.js): Geschiedeniswerkplaats 1, H2 Het oude Egypte (blz. 68-125),
de PowerPoint van de docent (18 dia's, foto's van de hand-out), begrippen (blz. 11, 124-125) en de tien tijdvakken (blz. 376-379).
Gebruik: python make_data.py <repo-map>"""
import json, sys
ROOT = sys.argv[1]
M = f"{ROOT}/geschiedenis/proefwerk-2"
S = lambda n, cap: {"src": f"slides/s-{n:02d}.jpg", "cap": f"PPT · {cap}"}
CHK = {"check": True}

# ---------- begrippen, letterlijk blz. 11, 124 en 125
B0 = [["bron", "iets waar je informatie over het verleden uit haalt"], ["geschiedenis", "1 wat in het verleden is gebeurd; 2 onderzoek en kennis van wat in het verleden is gebeurd"],
      ["historisch", "iets wat met het verleden te maken heeft"], ["jaartelling", "manier waarop mensen jaren tellen"],
      ["periode", "een bepaalde hoeveelheid tijd (de geschiedenis wordt ingedeeld in vijf perioden)"], ["tijdvak", "een bepaalde hoeveelheid tijd (de geschiedenis wordt ingedeeld in tien tijdvakken)"],
      ["verklaring", "uitleg waardoor of waarom iets gebeurt"]]
B1 = [["ambacht", "beroep waarbij iemand producten maakt"], ["bloeiend", "als het heel goed gaat met iets"], ["handel", "kopen en verkopen"],
      ["irrigatielandbouw", "landbouw waarbij met behulp van kanalen en dammen water naar akkers wordt geleid"], ["landbouwoverschot", "oogst die een boer zelf niet nodig heeft"],
      ["landbouwstedelijke samenleving", "samenleving met steden waarin de meeste mensen op het platteland leven van landbouw en een minderheid in de stad woont en leeft van ambachten en handel"],
      ["markt", "plaats waar mensen handelen"], ["welvaart", "wanneer mensen genoeg middelen hebben om in hun belangrijkste behoeften te voorzien"]]
B2 = [["ambtenaar", "iemand in dienst van een bestuur"], ["belasting", "wat mensen moeten betalen aan het bestuur"], ["koninkrijk", "een staat met een koning"],
      ["onderdaan", "persoon die moet gehoorzamen aan een regering"], ["oudheid", "(tijd van Grieken en Romeinen) 2e periode (3000 v.C. – 500 n.C.)"], ["rijk", "grondgebied van een staat"],
      ["staat", "gebied met een eigen regering"], ["volk", "grote groep mensen met een gezamenlijke taal en/of cultuur"], ["vorst", "heerser over een staat of gebied"],
      ["wet", "regel waaraan mensen zich moeten houden"]]
B3 = [["beschaving", "ontwikkelde cultuur"], ["offer", "iets wat iemand aan een god geeft"], ["priester/priesteres", "mannen en vrouwen met godsdienstige taken"],
      ["reliëf", "beeldhouwwerk op een vlakke ondergrond"], ["techniek", "kennis en vaardigheid om iets te maken en te laten werken"], ["tempel", "gebouw waarin een God wordt vereerd"],
      ["traditie", "oud gebruik"], ["zuil", "pilaar, paal van steen of hout"]]
B4 = [["adel (edelen)", "groep aanzienlijke personen met voorrechten in de samenleving"], ["krijgsgevangene", "iemand die in een oorlog gevangen is genomen"],
      ["migrant", "iemand die in een ander gebied of andere staat gaat wonen"], ["slaaf/slaafgemaakte", "persoon die het bezit is van iemand anders en niet over zijn eigen leven mag beslissen"],
      ["slavernij", "systeem waarin mensen niet vrij zijn omdat ze het bezit zijn van iemand anders"]]
B5 = [["christendom", "godsdienst van christenen"], ["feit", "iets dat werkelijk zo is, iets waarvoor bewijs bestaat"], ["islam", "godsdienst van moslims"], ["jodendom", "godsdienst van joden"],
      ["Koran", "heilig boek van moslims"], ["mening", "wat je ergens van vindt"], ["monotheïstisch", "geloof in één god"], ["overlevering", "doorverteld verhaal"],
      ["polytheïstisch", "geloof in meer goden"], ["Tenach", "heilig boek van joden"]]

topics = []
# ================= 2.1
q1 = [
    {"k": "order", "q": "Zet de feiten in de goede volgorde (oorzaak → gevolg).", "items": ["Elke zomer overstroomt de Nijl.", "Boeren bewerken het land, Egypte is een landbouwsamenleving.", "Irrigatie zorgt voor voedseloverschotten.", "Ambachten ontstaan.", "Producten worden geruild op markten.", "Steden ontstaan.", "In Egypte ontstaat een landbouwstedelijke samenleving."], "bk": "blz. 80, opdr. 11a"},
    {"k": "order", "q": "Zet de ontwikkelingen in de goede volgorde (samenvattingsopdracht A).", "items": ["het milieu langs de Nijl is geschikt voor landbouw", "bloeiende landbouw", "landbouwoverschot", "specialisatie", "ontstaan ambachten", "ontstaan handel", "toename handel", "ontstaan steden"], "bk": "blz. 122, opdr. A", **CHK},
    {"k": "sort", "q": "Bij welke samenleving hoort het?", "cats": ["jager-verzamelaars", "landbouwsamenleving", "landbouwstedelijke samenleving"],
     "items": [["Mensen woonden niet op één plek, ze trokken rond.", "jager-verzamelaars"], ["Mensen hadden weinig bezit.", "jager-verzamelaars"], ["Mensen gingen voor het eerst op een vaste plek wonen.", "landbouwsamenleving"],
               ["Voor het eerst hadden sommige mensen meer bezit dan anderen.", "landbouwsamenleving"], ["Opkomst van de eerste steden.", "landbouwstedelijke samenleving"],
               ["Grote sociale verschillen en verschillen in bezit waren heel gewoon.", "landbouwstedelijke samenleving"]], "bk": "blz. 101, opdr. 13d"},
    {"k": "mc", "q": "Waarom was het Nijldal heel geschikt voor landbouw?", "opts": ["Als het water na de overstroming zakte, bleef er een laag vruchtbare zwarte modder achter.", "Het regende er het hele jaar veel.", "De Nijl stroomde nooit over."], "a": 0, "bk": "blz. 73"},
    {"k": "mc", "q": "Wat betekende Herodotus met ‘Egypte is een geschenk van de Nijl’?", "opts": ["Zonder de Nijl zou Egypte een dorre woestijn zijn.", "De Nijl was een cadeau van de farao.", "De Nijl bracht goud uit Nubië."], "a": 0, "bk": "blz. 72"},
    {"k": "mc", "q": "Waardoor ontstonden de overstromingen van de Nijl?", "opts": ["door langdurige regenbuien in Ethiopië", "door smeltende sneeuw in de bergen", "door de goden (dat is de echte oorzaak)"], "a": 0, "x": "De Egyptenaren wisten dat niet; zij geloofden dat goden voor de overstromingen zorgden.", "bk": "blz. 73"},
    {"k": "mc", "q": "Waarom groeven boeren kanalen en vijvers en legden ze dammen aan? (twee redenen)", "opts": ["om rivierwater naar verder gelegen akkers te leiden en om water te bewaren voor drogere maanden", "om de Nijl kleiner te maken en vis te kweken", "om te kunnen varen en om de woestijn tegen te houden"], "a": 0, "bk": "blz. 73"},
    {"k": "mc", "q": "Het landbouwoverschot was een … oorzaak van het ontstaan van ambachten.", "opts": ["indirecte", "directe"], "a": 0, "x": "Door het overschot hoefde niet meer iedereen zich met voedselproductie bezig te houden; dáárdoor konden mensen ambachten uitoefenen.", "bk": "blz. 78, opdr. 7b"},
    {"k": "mc", "q": "Hoe betaalden mensen op de markt in het oude Egypte?", "opts": ["Ze ruilden: geld bestond nog niet.", "Met munten van de farao.", "Met papyrus."], "a": 0, "bk": "blz. 74"},
    {"k": "mc", "q": "Waarom ontstonden de markten in de dorpen langs de Nijl?", "opts": ["Het was het makkelijkst om producten met roei- of zeilboten te vervoeren.", "Daar woonde de farao.", "In de woestijn was geen ruimte."], "a": 0, "bk": "blz. 74"},
    {"k": "mc", "q": "Waarom lag Thebe op een gunstige plek voor de handel?", "opts": ["dicht bij Nubië en bij karavaanroutes door de Sahara naar havenplaatsen aan de Rode Zee", "aan de Middellandse Zee", "midden in de woestijn, ver van vijanden"], "a": 0, "bk": "blz. 75"},
    {"k": "sort", "q": "Verandering of continuïteit? (van landbouwsamenleving naar landbouwstedelijke samenleving, rond 3500 v.C.)", "cats": ["verandering", "continuïteit"],
     "items": [["Een minderheid van de mensen woonde na 3500 v.C. in steden.", "verandering"], ["Landbouw is het belangrijkste middel van bestaan.", "continuïteit"]], "bk": "blz. 79, opdr. 10a"},
    {"k": "tf", "q": "In een landbouwstedelijke samenleving woonden de meeste mensen in de stad.", "a": False, "x": "De meeste mensen leefden op het platteland van landbouw; een minderheid woonde in de stad en leefde van ambachten en handel.", "bk": "blz. 75"},
    {"k": "tf", "q": "Boven-Egypte ligt in het zuiden, Beneden-Egypte (de Nijldelta) in het noorden.", "a": True, "x": "De Nijl stroomt van het zuiden naar het noorden, naar de Middellandse Zee.", "bk": "blz. 72"},
    {"k": "open", "q": "Leg uit hoe in Egypte steden ontstonden. Gebruik: landbouwoverschot, ambachten, handel, markt.", "need": 4, "pts": ["irrigatie / bloeiende landbouw → landbouwoverschot", "niet iedereen hoefde meer voedsel te maken → ambachten (specialisatie)", "producten werden geruild op markten → handel", "mensen gingen bij markten wonen → marktplaatsen groeiden uit tot steden"], "bk": "blz. 73-75", **CHK},
    {"k": "open", "q": "Leg uit dat het ‘geschenk van de Nijl’ niet altijd fijn was voor de Egyptenaren.", "need": 1, "pts": ["een te grote of te kleine overstroming kon schade, misoogst of honger geven"], "bk": "blz. 77, opdr. 4b", **CHK},
    {"k": "open", "q": "Leg uit wat een bloeiende landbouw en bevolkingsgroei met elkaar te maken hebben.", "need": 2, "pts": ["door de bloeiende economie ontstond welvaart", "mensen bleven langer gezond en werden ouder, dus de bevolking groeide"], "bk": "blz. 79, opdr. 10b", **CHK},
]
topics.append({"id": "p1", "nav": "2.1", "title": "Een samenleving met steden", "pages": "blz. 72-81", "n": 12,
    "bron": [72, 73, 74, 75, S(1, "Een samenleving met steden"), S(2, "Landbouwoverschot"), S(3, "Schema"), S(4, "Welvaart"), S(6, "Sjadoef")],
    "doelen": ["Je kunt uitleggen hoe in Egypte een succesvolle landbouw ontstond.", "Je kunt uitleggen hoe in Egypte nieuwe middelen van bestaan opkwamen.", "Je kunt beschrijven waar en hoe mensen producten kochten en verkochten.", "Je kunt uitleggen hoe steden ontstonden."],
    "kern": ["Door Egypte stroomt de langste rivier van de wereld: de **Nijl**. Dankzij deze rivier ging het heel goed met het oude Egypte. Er ontstond een **landbouwstedelijke samenleving**. De meeste mensen leefden van de landbouw. Een kleiner deel van de bevolking woonde en werkte in de steden.",
             "Rond 450 v.C. noemde de Griekse schrijver **Herodotus** Egypte ‘een geschenk van de Nijl’: zonder de Nijl zou Egypte een dorre woestijn zijn. De Nijl stroomt van het zuiden naar de Middellandse Zee in het noorden. De delta heet **Beneden-Egypte**, het land ten zuiden daarvan **Boven-Egypte**.",
             "Omstreeks **5500 v.C.** ontstond in het Nijldal een **landbouwsamenleving**. De Nijl overstroomde iedere zomer; daarna bleef er een laag **vruchtbare zwarte modder** achter. De overstromingen ontstonden door regenbuien in Ethiopië, maar de Egyptenaren geloofden dat goden ervoor zorgden.",
             "Boeren groeven **kanalen en vijvers** en legden **dammen** aan om water naar verder gelegen akkers te leiden en water te bewaren voor drogere maanden (o.a. met een **sjadoef**): **irrigatielandbouw**. Er was een **bloeiende** landbouw.",
             "Door het **landbouwoverschot** hoefde niet meer iedereen zich met voedsel bezig te houden: mensen gingen **ambachten** uitoefenen (specialiseren). PPT: niet iedereen is meer nodig in de landbouw (**arbeidsoverschot**).",
             "Op de **markt** werd **geruild** (geld bestond nog niet). Markten ontstonden in dorpen langs de Nijl (vervoer per boot). Handelaren dreven ook **handel** buiten Egypte (goud, ivoor en ebbenhout uit Nubië).",
             "Door de bloeiende economie ontstond **welvaart**; de bevolking groeide. Sommige marktplaatsen groeiden uit tot **steden**. Zo ontstond rond **3500 v.C.** in Egypte een **landbouwstedelijke samenleving**. Thebe (nu Luxor) lag gunstig voor de handel."],
    "fig": [["fig/nijl.jpg", "De Nijl voor, tijdens en na de overstroming"], ["fig/kaart.jpg", "Bron 2: het Egyptische rijk"]],
    "let": ["**Landbouwsamenleving** (ca. 5500 v.C.) ≠ **landbouwstedelijke samenleving** (ca. 3500 v.C.). In de tweede zijn er steden, maar de meeste mensen zijn nog steeds boer. (In je PPT-aantekening staat ±3000 v.C.; het boek zegt **3500 v.C.**)",
            "Het landbouwoverschot is een **indirecte** oorzaak van de ambachten: eerst komt er tijd vrij, daardoor kunnen mensen een ambacht uitoefenen.",
            "**Boven**-Egypte ligt in het **zuiden**; de Nijl stroomt naar het noorden."],
    "beg": B1, "qs": q1})

# ================= 2.2
q2 = [
    {"k": "mc", "q": "Waarom moesten de Egyptenaren goed samenwerken, zodat er leiders opstonden?", "opts": ["Na iedere overstroming moest het irrigatiesysteem gerepareerd worden en moesten de grenzen van de akkers opnieuw bepaald worden.", "Ze moesten samen tegen de Romeinen vechten.", "Ze moesten samen de piramides bouwen voordat er een farao was."], "a": 0, "bk": "blz. 82; PPT"},
    {"k": "mc", "q": "Hoe werd Egypte rond 3100 v.C. één staat?", "opts": ["Narmer, de koning van Boven-Egypte, won de oorlog tussen de twee koninkrijken en verenigde ze.", "De koning van Beneden-Egypte trouwde met een prinses uit Boven-Egypte.", "De Romeinen veroverden Egypte."], "a": 0, "x": "Narmer stichtte op de grens van Boven- en Beneden-Egypte de nieuwe hoofdstad **Memphis**.", "bk": "blz. 82-83"},
    {"k": "mc", "q": "Waarom droegen farao's vanaf Narmer twee in elkaar geschoven kronen?", "opts": ["Om te laten zien dat ze heersten over Boven-Egypte (witte kroon) én Beneden-Egypte (rode kroon).", "Omdat één kroon te licht was.", "Omdat er twee farao's tegelijk regeerden."], "a": 0, "bk": "blz. 83, opdr. 3b"},
    {"k": "pick", "q": "Welke voorwerpen waren tekens van de macht van een farao? Kies alle goede.", "opts": ["staf", "dubbele kroon", "hoofdband met gier en cobra", "hoofddoek", "dorsvlegel", "valse baard", "zwaard van Narmer", "gouden munt"], "ok": ["staf", "dubbele kroon", "hoofdband met gier en cobra", "hoofddoek", "dorsvlegel", "valse baard"], "img": "fig/toetanchamon.jpg", "bk": "blz. 83, opdr. 4"},
    {"k": "sort", "q": "Juist of onjuist? (over de taken van de farao)", "cats": ["juist", "onjuist"], "items": [["De farao nam alle beslissingen in Egypte.", "juist"], ["De farao was verantwoordelijk voor het innen van belastingen.", "juist"], ["De koningin was verantwoordelijk voor de uitvoering van wetten.", "onjuist"], ["De farao moest Egypte beschermen tegen vijanden.", "juist"], ["Gewone Egyptenaren moesten de ambtenaren gehoorzamen.", "juist"]], "bk": "blz. 87, opdr. 5a"},
    {"k": "sort", "q": "Wie hielp de farao bij deze taak? (samenvattingsopdracht B)", "cats": ["bestuurders in de provincies", "priesters en priesteressen", "generaals in het leger", "ambtenaren", "belastinginners"],
     "items": [["rijk besturen", "bestuurders in de provincies"], ["goden tevreden houden", "priesters en priesteressen"], ["rijk beschermen tegen vijanden", "generaals in het leger"], ["wetten en regels maken", "ambtenaren"], ["toezicht houden op de belasting", "belastinginners"], ["voedselvoorraad aanleggen", "ambtenaren"]], "bk": "blz. 122, opdr. B"},
    {"k": "mc", "q": "Waarom betaalde een boer niet elk jaar evenveel belasting?", "opts": ["Ambtenaren bepaalden na de groeitijd de omvang van de oogst en berekenden daaruit de belasting; de oogst hing af van de overstroming.", "De farao koos elk jaar een ander bedrag.", "Rijke boeren hoefden geen belasting te betalen."], "a": 0, "bk": "blz. 84, opdr. 6d"},
    {"k": "mc", "q": "Hoe konden boeren óók belasting betalen tijdens de overstroming?", "opts": ["door mee te bouwen aan koninklijke bouwwerken, zoals de piramides", "met geld", "door soldaat te worden in Nubië"], "a": 0, "bk": "blz. 84"},
    {"k": "mc", "q": "Waarom was de uitvinding van het schrift belangrijk voor het bestuur van de staat?", "opts": ["Ambtenaren konden wetten vastleggen; schrijvers hielden het innen van belasting en de voedselvoorraden bij.", "De farao kon zo brieven aan zijn familie schrijven.", "Boeren konden zo de overstroming voorspellen."], "a": 0, "bk": "blz. 85"},
    {"k": "mc", "q": "Wat heeft het schrift te maken met het begin van de oudheid?", "opts": ["Door het schrift kwamen er geschreven bronnen; met deze uitvinding eindigde de prehistorie en begon de oudheid (ca. 3000 v.C.).", "De oudheid begon toen de piramides klaar waren.", "De oudheid begon toen Egypte één staat werd."], "a": 0, "bk": "blz. 85"},
    {"k": "pick", "q": "Waardoor ontstond het schrift volgens de PPT? Kies alle goede.", "opts": ["de staat noteert belastingen", "de handelaar heeft een boekhouding", "de staat schrijft wetten op", "priesters noteren heilige teksten", "kinderen moeten leren lezen op school", "boeren schrijven brieven"], "ok": ["de staat noteert belastingen", "de handelaar heeft een boekhouding", "de staat schrijft wetten op", "priesters noteren heilige teksten"], "bk": "PPT dia 9"},
    {"k": "mc", "q": "Waarom is de steen van Rosetta zo belangrijk?", "opts": ["Er stond drie keer dezelfde tekst op (hiërogliefen, eenvoudig Egyptisch en Grieks); via het Grieks kon Champollion de hiërogliefen ontcijferen.", "Het is de oudste steen van Egypte.", "Er staat een kaart van het Egyptische rijk op."], "a": 0, "img": "fig/rosetta.jpg", "bk": "blz. 84"},
    {"k": "sort", "q": "Vriendelijk of vijandig contact met buurvolken?", "cats": ["vriendelijk", "vijandig"], "items": [["Farao Amenhotep III trouwde met een prinses uit Mitanni.", "vriendelijk"], ["Koningin Nefertari schreef brieven aan de koningin van het Hettitische rijk.", "vriendelijk"], ["Thoetmosis I sloeg in Nubië een opstand neer.", "vijandig"], ["Rond 1650 v.C. vielen de Hyksos binnen.", "vijandig"]], "bk": "blz. 90, opdr. 12"},
    {"k": "mc", "q": "Hoe zorgden de oorlogen met buurvolken voor rijkdom in Egypte?", "opts": ["Overwonnen volken moesten jaarlijks goederen aan de farao leveren, zoals goud, ivoor en dierenhuiden.", "Egyptische soldaten kregen een hoog salaris.", "De buurvolken kochten Egyptisch graan."], "a": 0, "bk": "blz. 85, bron 18"},
    {"k": "fill", "q": "Vul in (eindopdracht 2.2).", "opts": ["farao", "beschermen", "wetten", "ambtenaren", "belasting", "3000 v.C.", "hiërogliefen", "bestuur", "oudheid", "volk", "30 v.C."],
     "items": [["De Egyptische vorst werd … genoemd.", "farao"], ["Zijn taak was om Egypte te … tegen vijanden.", "beschermen"], ["Hij nam alle beslissingen en maakte de … .", "wetten"], ["Bij zijn taken werd hij geholpen door … die hij in dienst had.", "ambtenaren"], ["Omstreeks … ontwikkelden de Egyptenaren een eigen schrift.", "3000 v.C."], ["Dat schrift noemen wij … .", "hiërogliefen"], ["Het schrift was belangrijk voor het … van de staat.", "bestuur"], ["Met deze uitvinding begon de … .", "oudheid"], ["De Egyptenaren waren een … met een gezamenlijke taal en cultuur.", "volk"], ["Egypte werd in … onderdeel van het Romeinse Rijk.", "30 v.C."]], "bk": "blz. 91, opdr. 14"},
    {"k": "open", "q": "Leg uit hoe Egypte rond 3100 v.C. één staat werd. Gebruik het begrip ‘koninkrijk’.", "need": 3, "pts": ["er waren twee koninkrijken: Boven-Egypte en Beneden-Egypte", "omstreeks 3100 v.C. brak er oorlog uit, gewonnen door Narmer (koning van Boven-Egypte)", "Narmer verenigde de twee koninkrijken tot één staat (hoofdstad Memphis)"], "bk": "blz. 86, opdr. 2b", **CHK},
]
q2 += [
    {"k": "mc", "q": "Het Egyptische rijk ontstond rond 3100 v.C. In welke twee tijdvakken valt de geschiedenis van het oude Egypte?", "opts": ["Tijd van jagers en boeren en Tijd van Grieken en Romeinen", "Tijd van Grieken en Romeinen en Tijd van monniken en ridders", "alleen Tijd van Grieken en Romeinen"], "a": 0, "x": "De grens ligt rond 3000 v.C., bij de uitvinding van het schrift.", "bk": "blz. 70, 124"},
    {"k": "num", "q": "Rond 3100 v.C. werd Egypte één rijk; rond 3000 v.C. ontstond het schrift. Hoeveel jaar zit daartussen?", "a": 100, "tol": 0, "bk": "blz. 70, opdr. 4b"},
    {"k": "num", "q": "Het Egyptische rijk ontstond rond 3100 v.C. en kwam in 30 v.C. ten einde. Hoeveel jaar bestond het ongeveer?", "a": 3070, "tol": 70, "x": "3100 − 30 = 3070, dus ongeveer 3000 jaar.", "bk": "blz. 70, opdr. 4c"},
]
topics.append({"id": "p2", "nav": "2.2", "title": "Het land van de farao", "pages": "blz. 82-91", "n": 12,
    "bron": [82, 83, 84, 85, S(5, "Staat en belastingen"), S(7, "Land, volk, staat, regering"), S(8, "De staat"), S(9, "Zo ontstaat het schrift")],
    "doelen": ["Je kunt uitleggen hoe Egypte een staat werd.", "Je kunt de positie van de Egyptische koning (farao) en koningin beschrijven.", "Je kunt uitleggen hoe farao's Egypte bestuurden.", "Je kunt benoemen waarom de uitvinding van het schrift belangrijk was.", "Je kunt beschrijven welk contact er was tussen Egypte en de buurvolken."],
    "kern": ["Vanaf omstreeks **3100 v.C.** vormden de gebieden aan de Nijl één **staat** onder leiding van één goddelijke koning, de **farao**. Hij bestuurde zijn rijk met hulp van **ambtenaren** en soldaten.",
             "Voor een goede oogst was **samenwerking en overleg** nodig (irrigatie repareren, akkergrenzen bepalen). Zo kwamen er leiders. Een heerser over een staat heet een **vorst**. Betalingen aan het bestuur heten **belasting**; daarmee werden ambtenaren betaald.",
             "Er bleven twee **koninkrijken** over: Boven- en Beneden-Egypte. Rond 3100 v.C. won **Narmer**, koning van Boven-Egypte, de oorlog en verenigde ze tot één staat met hoofdstad **Memphis**.",
             "Volgens de Egyptenaren was de farao goddelijk (zoon van zonnegod Ra; Horus nam de gedaante van de farao aan). Tekens van zijn macht: staf, **dubbele kroon** (wit = Boven-, rood = Beneden-Egypte), hoofdband met gier en cobra, hoofddoek, dorsvlegel, valse baard.",
             "Taken van de farao: Egypte **beschermen** tegen vijanden, de **eenheid** van de staat verdedigen, toezicht op **belasting**, landbouw en **voedselvoorraden**; hij nam alle beslissingen en maakte de **wetten**. Gewone Egyptenaren moesten als **onderdanen** gehoorzamen. Een koningin (zoals Nefertari) kon veel invloed hebben.",
             "Omstreeks **3000 v.C.** ontwikkelden de Egyptenaren een eigen schrift: **hiërogliefen** (‘heilige inkervingen’). Belangrijk voor het **bestuur** (wetten, belasting, voorraden). Door het schrift kwamen er **geschreven bronnen**: de prehistorie eindigde en de **oudheid** begon (tot 500 n.C.).",
             "De Egyptenaren waren een **volk**. Er was veel contact met buurvolken: handel, brieven en huwelijken, maar ook oorlog. Thoetmosis III breidde het **rijk** uit; overwonnen volken leverden goederen. Rond 1650 v.C. vielen de **Hyksos** binnen; in **30 v.C.** werd Egypte onderdeel van het Romeinse Rijk."],
    "fig": [["fig/palet.jpg", "Bron 21: het Palet van Narmer"], ["fig/toetanchamon.jpg", "Bron 15: Toetanchamon met tekens van macht"]],
    "let": ["**staat** = gebied met een eigen regering · **rijk** = grondgebied van een staat · **koninkrijk** = staat met een koning · **volk** = groep met gezamenlijke taal en/of cultuur. De PPT omschrijft *staat* en *volk* anders (staat = de manier waarop een land bestuurd wordt; volk = de mensen die in een staat/land wonen): leer de begrippen van het boek, en ken de PPT-uitleg erbij.",
            "De **oudheid** begint door het **schrift** (ca. 3000 v.C.), niet door de piramides of door de eenwording.",
            "**Vorst** = algemene naam voor een heerser; **farao** = de Egyptische vorst."],
    "beg": B2, "qs": q2})

# ================= 2.3
q3 = [
    {"k": "order", "q": "Zet de stappen van het mummificeren in de goede volgorde.", "items": ["Alle ingewanden (behalve het hart) werden uit de dode verwijderd en in kruiken gestopt.", "De hersenen werden uit het hoofd verwijderd.", "Het lichaam werd gedroogd in zout.", "De dode werd ingewreven met hars en geurende oliën.", "Het lichaam werd gewikkeld in linnen doeken."], "img": "fig/mummie.jpg", "bk": "blz. 97, opdr. 4"},
    {"k": "mc", "q": "Waarom mocht het lichaam van een dode niet vergaan?", "opts": ["De ziel leefde voort in het dodenrijk en keerde regelmatig terug in het lichaam.", "Zo konden archeologen het later vinden.", "Anders werd de farao boos."], "a": 0, "bk": "blz. 94"},
    {"k": "mc", "q": "Waarom lieten mummiemakers het hart in het lichaam zitten?", "opts": ["Ze dachten dat het het belangrijkste orgaan was: daarin zaten de emoties, het geheugen en de wijsheid.", "Het hart was te groot om eruit te halen.", "Het hart werd apart begraven."], "a": 0, "bk": "blz. 94"},
    {"k": "mc", "q": "Hoe werden gewone Egyptenaren begraven?", "opts": ["in een eenvoudig graf in de woestijn; het hete zand droogde het lichaam snel uit", "in een piramide", "in de tempel"], "a": 0, "bk": "blz. 94"},
    {"k": "mc", "q": "Wat is polytheïstisch?", "opts": ["geloof in meer goden", "geloof in één god", "geloof in de farao alleen"], "a": 0, "x": "De Egyptische godsdienst was polytheïstisch: honderden goden, zoals zonnegod Ra en Osiris, de god van het dodenrijk.", "bk": "blz. 92, 125"},
    {"k": "mc", "q": "Waarom brachten Egyptenaren offers naar de tempel?", "opts": ["Ze geloofden dat goden door verering en offers tevreden bleven en voor voorspoed zorgden.", "Om belasting te betalen aan de farao.", "Om de priesters te betalen voor hun school."], "a": 0, "x": "Als de Nijlgod Hapy boos was, veroorzaakte hij een te grote of te kleine overstroming.", "bk": "blz. 93"},
    {"k": "pick", "q": "Wat deden priesters en priesteressen? Kies alle goede.", "opts": ["de god 's morgens wakker maken met muziek en gebeden", "het godenbeeld wassen en aankleden", "eten voor het beeld neerzetten", "offers voor het godenbeeld neerzetten", "het beeld op feestdagen in een optocht meedragen", "de belasting innen bij de boeren", "het leger aanvoeren"], "ok": ["de god 's morgens wakker maken met muziek en gebeden", "het godenbeeld wassen en aankleden", "eten voor het beeld neerzetten", "offers voor het godenbeeld neerzetten", "het beeld op feestdagen in een optocht meedragen"], "bk": "blz. 92-93"},
    {"k": "mc", "q": "Hoe ontstond de oppergod Amon-Ra?", "opts": ["Toen Thebe rond 2000 v.C. hoofdstad werd, voegden de Egyptenaren de Thebaanse god Amon samen met Ra.", "Achnaton bedacht hem.", "Narmer maakte hem tot god van Memphis."], "a": 0, "bk": "blz. 92"},
    {"k": "pick", "q": "Welke tradities hoorden bij Egyptische kunst? Kies alle goede.", "opts": ["mensen van voren en van opzij tegelijk afbeelden", "mensen jong en fit afbeelden", "belangrijke mensen groter afbeelden", "mannen roodbruin en vrouwen lichtgeel", "diepte (perspectief) in de tekening", "mensen zo echt mogelijk, met ziektes en gebreken"], "ok": ["mensen van voren en van opzij tegelijk afbeelden", "mensen jong en fit afbeelden", "belangrijke mensen groter afbeelden", "mannen roodbruin en vrouwen lichtgeel"], "bk": "blz. 95, 104-105"},
    {"k": "mc", "q": "Waarom maakten Egyptenaren afbeeldingen op de wanden van grafkamers?", "opts": ["Ze lieten het leven zien dat de dode in het dodenrijk zou krijgen.", "Om de grafrovers af te schrikken.", "Als reclame voor de kunstenaar."], "a": 0, "bk": "blz. 95"},
    {"k": "sort", "q": "Waarvoor gebruikten de Egyptenaren deze kennis?", "cats": ["bouwen", "verf maken", "tijd indelen", "akkergrenzen vaststellen"], "items": [["kennis van gesteenten", "bouwen"], ["kennis van natuurlijke stoffen", "verf maken"], ["sterrenkunde", "tijd indelen"], ["wiskunde", "akkergrenzen vaststellen"]], "bk": "blz. 100, opdr. 11a"},
    {"k": "mc", "q": "Waarop was de Egyptische wetenschap vooral gericht?", "opts": ["op het oplossen van praktische problemen in de landbouw en de bouwkunst", "op het ontdekken van andere werelddelen", "op filosofie over de mens"], "a": 0, "bk": "blz. 95; PPT"},
    {"k": "mc", "q": "Waarom hadden de Egyptenaren maar drie seizoenen?", "opts": ["Hun jaar volgde de Nijl: de overstroming, de groei en de droogte.", "Omdat er in Egypte geen winter is, alleen zomer.", "Omdat de farao dat zo besliste."], "a": 0, "bk": "blz. 95, opdr. 12b"},
    {"k": "sort", "q": "Vergelijk de kalender (vroeger in Egypte – nu in Nederland).", "cats": ["Egypte", "Nederland nu"], "items": [["3 seizoenen", "Egypte"], ["4 seizoenen", "Nederland nu"], ["12 maanden van 30 dagen + 1 maand van 5 dagen", "Egypte"], ["12 maanden van 28 tot 31 dagen", "Nederland nu"]], "bk": "blz. 100, opdr. 12a"},
    {"k": "mc", "q": "Hoe ontdekten de Egyptenaren wanneer de overstroming begon?", "opts": ["De overstroming begon altijd als de ster Sirius samen met de zon aan de horizon verscheen.", "Ze keken naar de maan.", "Priesters droomden het."], "a": 0, "bk": "blz. 95"},
    {"k": "mc", "q": "Waarom was de vondst van het graf van Toetanchamon zo spectaculair?", "opts": ["De meeste graven waren in de oudheid al leeggeroofd, maar dit graf was bijna compleet.", "Het was het grootste graf van Egypte.", "Toetanchamon was de belangrijkste farao ooit."], "a": 0, "bk": "blz. 94"},
    {"k": "pick", "q": "Welke vier verschijnselen horen volgens de PPT bij een hoogontwikkelde cultuur?", "opts": ["staat", "godsdienst", "wetenschap", "schrift", "geld", "fabrieken"], "ok": ["staat", "godsdienst", "wetenschap", "schrift"], "x": "In je aantekening heb je er ook **kunst** bij gezet.", "bk": "PPT dia 14"},
    {"k": "mc", "q": "Wat is cultuur volgens de PPT?", "opts": ["aangeleerd gedrag", "alles wat de natuur maakt", "alleen kunst en muziek"], "a": 0, "bk": "PPT dia 12-13"},
    {"k": "open", "q": "Leg uit waarom de bouw van een piramide zo belangrijk was voor een farao.", "need": 2, "pts": ["de piramide was het graf / grafmonument van de farao", "zijn lichaam en ziel moesten bewaard blijven voor het leven in het dodenrijk (graf ingericht als woning voor de ziel)"], "bk": "blz. 97, opdr. 5b", **CHK},
]
q3 += [
    {"k": "order", "q": "Zet de gebeurtenissen uit de tijdbalk in de goede volgorde.", "items": ["begin landbouwstedelijke samenleving", "Narmer maakt één staat van Egypte", "Egyptenaren ontwikkelen een schrift", "bouw van de drie piramides op de vlakte van Gizeh", "overlijden farao Toetanchamon", "Egypte wordt onderdeel van het Romeinse Rijk"], "x": "3500 v.C. · 3100 v.C. · 3000 v.C. · 2550-2510 v.C. · 1323 v.C. · 30 v.C.", "bk": "blz. 124-125"},
    {"k": "num", "q": "Toetanchamon overleed in 1323 v.C. Zijn graf werd gevonden in 1922. Hoeveel jaar zit daartussen?", "a": 3244, "tol": 1, "x": "1323 + 1922 − 1 = 3244 (er is geen jaar 0; 3245 telt ook goed).", "bk": "blz. 101, opdr. 13c"},
    {"k": "num", "q": "Cheops overleed rond 2525 v.C., Toetanchamon in 1323 v.C. Hoeveel jaar zit daartussen?", "a": 1202, "tol": 0, "x": "Allebei vóór Christus: aftrekken. 2525 − 1323 = 1202.", "bk": "blz. 101, opdr. 13c"},
    {"k": "num", "q": "De piramide van Cheops werd voltooid in 2570 v.C. (tijdbalk blz. 70). Hoe oud is de piramide in het jaar 2030?", "a": 4599, "tol": 1, "x": "2570 + 2030 − 1 = 4599 (geen jaar 0; 4600 telt ook goed).", "bk": "blz. 70, opdr. 3a"},
]
topics.append({"id": "p3", "nav": "2.3", "title": "Een ontwikkelde cultuur", "pages": "blz. 92-101", "n": 12,
    "bron": [92, 93, 94, 95, S(12, "Wat is cultuur?"), S(14, "Hoogontwikkelde cultuur"), S(15, "Staat"), S(16, "Godsdienst"), S(17, "Wetenschap"), S(18, "Schrift")],
    "doelen": ["Je kunt kenmerken van de Egyptische godsdienst noemen.", "Je kunt uitleggen hoe Egyptenaren voor hun doden zorgden.", "Je kunt beschrijven met welk doel Egyptenaren kunst maakten.", "Je kunt een beschrijving geven van de Egyptische wetenschap."],
    "kern": ["Egyptenaren hadden een godsdienst met **veel goden en godinnen** (**polytheïstisch**). De belangrijkste god was zonnegod **Ra**; door alle Egyptenaren vereerd werden ook Osiris (god van het dodenrijk). Rond 2000 v.C. werden Amon en Ra samen de oppergod **Amon-Ra**.",
             "In **tempels** woonde de god in het godenbeeld. **Priesters en priesteressen** maakten de god 's morgens wakker met muziek en gebeden, wasten en kleedden het beeld en zetten eten neer; op feestdagen droegen ze het beeld in een optocht. Mensen brachten **offers**: goden bleven zo tevreden en zorgden voor voorspoed. Op tempelterreinen waren ook graanschuren, werkplaatsen, een schrijversschool en een bibliotheek. Een ontwikkelde cultuur heet een **beschaving**.",
             "**Zorgen voor de doden:** de ziel leefde voort in het dodenrijk en keerde terug in het lichaam, dus het lichaam mocht niet vergaan. Gewone mensen: eenvoudig graf in het hete zand. Farao's en rijken werden **gemummificeerd**: ingewanden in kruiken (het **hart** bleef zitten), hersenen via de neus eruit, drogen in zout, insmeren met hars en oliën, wikkelen in linnen; na **70 dagen** klaar. Grafkamers waren ingericht als woning voor de ziel. Vanaf ca. 2650 v.C. **piramides** bij Memphis; later graven in het Dal der Koningen.",
             "In **1922** ontdekte Howard Carter het graf van **Toetanchamon** (overleden ca. 1323 v.C.): bijna compleet, terwijl de meeste graven al leeggeroofd waren.",
             "**Kunst** had te maken met het geloof in het hiernamaals: afbeeldingen van het leven dat de dode in het dodenrijk zou krijgen. **Tradities**: mensen jong en fit, tegelijk van voren en van opzij afgebeeld. Ook beeldhouwkunst: obelisken en **reliëf**.",
             "**Wetenschap** was praktisch (landbouw en bouwkunst): gesteenten (bouwen), natuurlijke stoffen (verf), wiskunde (akkergrenzen, piramides), sterrenkunde (tijd indelen, **kalender**: 12 maanden van 30 dagen + 5 dagen = 365; drie seizoenen: overstroming, groei, droogte; de ster **Sirius** voorspelde de overstroming). Goed organiseren en bouwen = **techniek**.",
             "**Rekenen met jaartallen:** er is **geen jaar 0** (na 1 v.C. komt 1 n.C.). Van een jaar v.C. naar een jaar n.C.: optellen en 1 aftrekken. Twee jaren v.C.: aftrekken.",
             "**PPT:** cultuur is **aangeleerd gedrag**. Een hoogontwikkelde cultuur heeft: 1 een **staat** (farao/regering, belastingen, ambtenaren, soldaten), 2 een **godsdienst** (verhalen, tempels, priesters, kunst), 3 **wetenschap** (sterrenkunde, meetkunde), 4 **schrift**."],
    "fig": [["fig/mummie.jpg", "Bron 31: mummiemakers aan het werk"], ["fig/dodenboek.jpg", "Bron 27: het hart wordt gewogen tegen een veer"]],
    "let": ["**Polytheïstisch** = veel goden (Egypte); **monotheïstisch** = één god (jodendom, christendom, islam).", "Bij het mummificeren bleef het **hart** in het lichaam: daarin zaten volgens de Egyptenaren emoties, geheugen en wijsheid.",
            "Jaartallen Cheops verschillen in het boek: piramide voltooid **2570 v.C.** (blz. 70), Cheops overleden rond **2525 v.C.** (blz. 94), bouw van de drie piramides van Gizeh **2550-2510 v.C.** (blz. 124). Vraag je docent welke je moet kennen."],
    "beg": B3, "qs": q3})

# ================= 2.4
q4 = [
    {"k": "sort", "q": "Zet iedereen in de goede laag van de sociale piramide.", "cats": ["1 farao", "2 priesters en edelen", "3 ambachtslieden, handelaren, lage ambtenaren", "4 boeren, landarbeiders en slaven"],
     "items": [["troonopvolger", "1 farao"], ["priesteres", "2 priesters en edelen"], ["man van adel", "2 priesters en edelen"], ["generaal in het leger", "2 priesters en edelen"], ["schrijver", "3 ambachtslieden, handelaren, lage ambtenaren"], ["schoenmaker", "3 ambachtslieden, handelaren, lage ambtenaren"], ["belastinginner", "3 ambachtslieden, handelaren, lage ambtenaren"], ["landbouwopzichter", "3 ambachtslieden, handelaren, lage ambtenaren"], ["boer", "4 boeren, landarbeiders en slaven"], ["slaafgemaakte", "4 boeren, landarbeiders en slaven"]], "bk": "blz. 123, opdr. C", **CHK},
    {"k": "mc", "q": "Hoe kwamen de Egyptenaren aan hun slaven?", "opts": ["Ze werden als krijgsgevangenen meegenomen naar Egypte.", "Handelaren kochten ze in Nubië.", "Bij een huwelijk hoorden ze bij de bruidsschat."], "a": 0, "bk": "blz. 106, opdr. 2b"},
    {"k": "mc", "q": "Welke voorrechten hadden edelen?", "opts": ["Alleen edelen konden een hoge ambtenaar worden, en ze profiteerden mee van de goederen die boeren aan de farao leverden.", "Ze hoefden nooit te werken en mochten de farao kiezen.", "Ze mochten als enigen in een tempel komen."], "a": 0, "bk": "blz. 102"},
    {"k": "mc", "q": "Hoe kon een Egyptenaar hogerop komen?", "opts": ["door schrijver te worden (opleiding aan een tempelschool)", "door veel kinderen te krijgen", "door naar Nubië te verhuizen"], "a": 0, "x": "Schrijvers waren belangrijk voor de staat en de landbouw, en maar weinig mensen konden lezen en schrijven. Imhotep begon als vazenmaker en werd vizier (hoogste ambtenaar) en architect. In de PPT heet hogerop komen **sociale mobiliteit**.", "bk": "blz. 103-104; PPT dia 11"},
    {"k": "pick", "q": "Waaraan kon je sociale verschillen zien? Kies alle goede.", "opts": ["hoe groot iemand werd afgebeeld", "het huis", "het eten", "de manier van begraven", "de pruik", "de taal die iemand sprak"], "ok": ["hoe groot iemand werd afgebeeld", "het huis", "het eten", "de manier van begraven", "de pruik"], "bk": "blz. 103-105"},
    {"k": "mc", "q": "In bron 38 lijkt Seneb even groot als zijn vrouw, maar in werkelijkheid was hij klein. Waarom beeldde de beeldhouwer hem zo af?", "opts": ["Seneb was een hoge ambtenaar met veel aanzien: wie belangrijk was, werd groot afgebeeld.", "De beeldhouwer kon niet goed meten.", "Mannen moesten altijd groter dan vrouwen worden afgebeeld."], "a": 0, "bk": "blz. 104-105"},
    {"k": "mc", "q": "Wat was bijzonder aan de rechten van Egyptische vrouwen?", "opts": ["Mannen en vrouwen waren gelijk voor de wet: vrouwen mochten erven, bezit hebben, zakendoen en naar de rechter stappen.", "Vrouwen mochten geen bezit hebben.", "Alleen vrouwen mochten farao worden."], "a": 0, "x": "In Griekenland waren vrouwen ondergeschikt aan hun man en hadden ze weinig rechten.", "bk": "blz. 105"},
    {"k": "tf", "q": "Rijke vrouwen kregen meestal een eigen groot graf.", "a": False, "x": "Rijke vrouwen kregen zelden een eigen graf; ze werden in een familiegraf of in het graf van hun man gelegd.", "bk": "blz. 105"},
    {"k": "mc", "q": "Hoe gingen de Egyptenaren om met migranten?", "opts": ["Ze werden snel opgenomen: wie leefde en sprak als een Egyptenaar, werd gezien als Egyptenaar.", "Ze werden allemaal slaaf.", "Ze mochten niet in de steden wonen."], "a": 0, "bk": "blz. 105"},
    {"k": "mc", "q": "Wat namen de Egyptenaren over van de Hyksos?", "opts": ["nieuwe technieken om brons te maken (en waarschijnlijk de strijdwagens)", "het schrift", "de piramides"], "a": 0, "bk": "blz. 105"},
    {"k": "fill", "q": "Vul in (eindopdracht 2.4).", "opts": ["vier", "farao", "boeren", "slaven", "schrijver", "huis", "rechten", "migranten", "snel", "sprak", "cultuur"],
     "items": [["De Egyptische samenleving was verdeeld in … sociale lagen.", "vier"], ["De hoogste positie was voor de … .", "farao"], ["Onderaan stonden de … en landarbeiders.", "boeren"], ["In deze groep waren ook de … opgenomen.", "slaven"], ["Sommige beroepen zoals dat van … hadden meer aanzien dan andere.", "schrijver"], ["Mensen met meer aanzien hadden vaak een groter … .", "huis"], ["Mannen en vrouwen hadden veel gelijke … .", "rechten"], ["Mensen die naar Egypte kwamen om daar te gaan wonen, worden … genoemd.", "migranten"], ["Zij werden … opgenomen in de bevolking.", "snel"], ["Als iemand leefde en … als een Egyptenaar, werd hij ook zo gezien.", "sprak"], ["Door contact met andere volken hadden zij invloed op elkaars … .", "cultuur"]], "bk": "blz. 111, opdr. 14"},
]
topics.append({"id": "p4", "nav": "2.4", "title": "Gelijkheid en ongelijkheid", "pages": "blz. 102-111", "n": 12,
    "bron": [102, 103, 104, 105, S(10, "Rangen en standen"), S(11, "Sociale verschillen en sociale mobiliteit")],
    "doelen": ["Je kunt benoemen welke sociale lagen er in Egypte waren.", "Je kunt beschrijven hoe mensen meer aanzien konden krijgen.", "Je kunt uitleggen hoe de sociale verschillen tot uiting kwamen.", "Je kunt een beschrijving geven van de rechten van Egyptische vrouwen en mannen.", "Je kunt beschrijven hoe Egyptenaren omgingen met andere culturen."],
    "kern": ["In het oude Egypte ontstond een ingewikkelde samenleving met **grote sociale verschillen**, opgebouwd als een **piramide met vier lagen**:",
             "1 de **farao** en zijn familie · 2 **priesters** en **edelen** (de **adel**: aanzienlijke personen met voorrechten, zoals hoge ambtenaren) · 3 **ambachtslieden, handelaren en lage ambtenaren** · 4 de grootste groep: **boeren en landarbeiders**, en ook **slaven/slaafgemaakten** (vaak **krijgsgevangenen**). Dat systeem heet **slavernij**.",
             "Meestal namen kinderen het beroep van hun ouders over. Hogerop komen kon door **schrijver** te worden (tempelschool, soms vanaf je vijfde). Imhotep begon als vazenmaker en werd vizier (hoogste ambtenaar). Vrouwen konden hoge posities hebben, bijvoorbeeld als priesteres of zangeres in een tempel.",
             "**Verschillen kon je zien:** belangrijke mensen werden **groter** afgebeeld, aan de **huizen**, het **eten** (rijken: vlees en wijn, ze werden ouder), de manier van **begraven** en de **haardracht** (pruiken). PPT: verschillen in huizen, kleding en juwelen; **sociale mobiliteit** = hogerop komen door talent, hard werken of door te leren schrijven.",
             "**Mannen en vrouwen** waren in Egypte **gelijk voor de wet**: vrouwen mochten erven, bezit hebben, zakendoen en naar de rechter stappen. In Griekenland hadden vrouwen weinig rechten.",
             "**Migranten** uit West-Azië en Noord-Afrika werden snel opgenomen: wie leefde en sprak als een Egyptenaar, werd gezien als Egyptenaar. Ook vreemde overheersers (de Hyksos) namen Egyptische gewoonten over; de Egyptenaren leerden van hen brons maken."],
    "fig": [["slides/s-10.jpg", "PPT: de sociale piramide"]],
    "let": ["De **adel** staat in laag 2, samen met de priesters; **boeren** zijn de grootste groep en staan onderaan, samen met de slaven.",
            "**Gelijk voor de wet** betekent niet dat mannen en vrouwen hetzelfde werk deden of evenveel aanzien hadden: rijke vrouwen kregen zelden een eigen graf.",
            "Een **migrant** gaat vrijwillig ergens anders wonen; een **krijgsgevangene** is in een oorlog gevangen genomen (en werd vaak slaaf)."],
    "beg": B4, "qs": q4})

# ================= 2.5
q5 = [
    {"k": "order", "q": "Zet het verhaal van Mozes in de goede volgorde.", "items": ["De farao vindt dat er te veel Israëlieten zijn.", "De farao laat de Israëlieten zwaar werk doen en geeft opdracht pasgeboren jongens te doden.", "De dochter van de farao vindt Mozes in de Nijl en voedt hem op als haar eigen zoon.", "Mozes krijgt een boodschap van God.", "Mozes leidt de Israëlieten uit Egypte naar Kanaän.", "Israël en Juda ontstaan."], "bk": "blz. 115, opdr. 2"},
    {"k": "pick", "q": "In welke heilige boeken staat het verhaal over Abraham en Mozes? Kies alle goede.", "opts": ["Tenach", "Bijbel", "Koran", "dodenboek"], "ok": ["Tenach", "Bijbel", "Koran"], "bk": "blz. 113, 116"},
    {"k": "mc", "q": "Waarom noemen joden Israël nog altijd ‘het beloofde land’?", "opts": ["Volgens de Tenach sloot God een verbond met Abraham en gaf hij Kanaän aan Abraham en zijn nakomelingen.", "Omdat Mozes er als farao regeerde.", "Omdat de farao het land aan de Israëlieten beloofde."], "a": 0, "bk": "blz. 113, 116"},
    {"k": "mc", "q": "Wat was bijzonder aan de godsdienst van Abraham?", "opts": ["Hij was monotheïstisch: hij geloofde in één god, terwijl de mensen om hem heen in meer goden geloofden.", "Hij geloofde in de farao als god.", "Hij aanbad de zonneschijf Aton."], "a": 0, "bk": "blz. 113"},
    {"k": "sort", "q": "Wie is de voorvader van welk volk?", "cats": ["de Arabieren", "het Joodse volk"], "items": [["Ismaël (zoon van Abraham en Hagar)", "de Arabieren"], ["Isaak (zoon van Abraham en Sara)", "het Joodse volk"]], "bk": "blz. 113"},
    {"k": "sort", "q": "Juist of onjuist?", "cats": ["juist", "onjuist"], "items": [["In de Bijbel, het heilige boek van de christenen, staan verhalen over Abraham.", "juist"], ["Joden, christenen en moslims geloven in de god van Abraham.", "juist"], ["Volgens de Tenach kreeg Abraham drie zonen: Ismaël, Isaak en Mozes.", "onjuist"], ["Volgens de Tenach sloot God een verbond met Abraham.", "juist"], ["Volgens de Tenach verhuisden nakomelingen van Abraham van Kanaän naar Egypte.", "juist"], ["Volgens de Tenach was Abraham een migrant die reisde van Kanaän naar Irak.", "onjuist"]], "bk": "blz. 116, opdr. 7"},
    {"k": "sort", "q": "Feit of overlevering?", "cats": ["feit", "overlevering"], "items": [["In Egypte zijn piramides gebouwd.", "feit"], ["Verhalen over Abraham staan in de Tenach, Bijbel en Koran.", "feit"], ["In de Tenach staan tien leefregels opgeschreven.", "feit"], ["Mozes leidde de Israëlieten uit Egypte naar Kanaän.", "overlevering"], ["Farao Ramses II liet in de delta de stad Pi-Ramesse bouwen.", "feit"]], "bk": "blz. 117, opdr. 9d; blz. 114"},
    {"k": "mc", "q": "Wat is het verschil tussen een overlevering en een verzinsel?", "opts": ["Een overlevering is een eeuwenlang doorverteld verhaal dat deels historische waarheid kan bevatten; een verzinsel is helemaal bedacht.", "Een overlevering is altijd waar, een verzinsel nooit.", "Er is geen verschil."], "a": 0, "bk": "blz. 114, opdr. 9c"},
    {"k": "mc", "q": "Waarom weten we niet of het verhaal van Mozes echt gebeurd is?", "opts": ["Er is geen hard bewijs gevonden voor Mozes en de Israëlieten in Egypte, en in Egyptische bronnen staat niets over de mensen die Pi-Ramesse bouwden.", "Omdat de Koran iets anders zegt dan de Tenach.", "Omdat Mozes na de farao leefde."], "a": 0, "bk": "blz. 114"},
    {"k": "mc", "q": "Wat waren de tien geboden?", "opts": ["tien leefregels op twee stenen platen die Mozes volgens de Tenach van God kreeg; regel één: maar in één God geloven", "tien wetten van de farao", "tien plagen voor Egypte"], "a": 0, "bk": "blz. 113"},
    {"k": "mc", "q": "Wat deed farao Amenhotep IV rond 1350 v.C.?", "opts": ["Hij aanbad nog maar één god, de zonneschijf Aton, en noemde zich Achnaton (‘hij die Aton dient’).", "Hij verenigde Boven- en Beneden-Egypte.", "Hij liet de piramide van Gizeh bouwen."], "a": 0, "bk": "blz. 114"},
    {"k": "mc", "q": "Hoe liep de godsdienstige revolutie van Achnaton af?", "opts": ["Na zijn dood (rond 1335 v.C.) werd elke herinnering aan hem uitgewist en herstelde de nieuwe farao Toetanchamon met de Amonpriesters het polytheïsme.", "Alle Egyptenaren gingen voortaan in één god geloven.", "De Israëlieten namen zijn geloof mee naar Kanaän."], "a": 0, "x": "Volgens Egyptische teksten hadden de goden zich vanwege Achnaton van Egypte afgekeerd. Toetanchaton veranderde zijn naam in Toetanchamon: ‘levend evenbeeld van Amon’.", "bk": "blz. 114"},
    {"k": "fill", "q": "Vul in (eindopdracht 2.5).", "opts": ["Abraham", "Kanaän", "bewijs", "overlevering", "feit", "monotheïstische", "polytheïstische", "Amenhotep IV", "Aton", "Achnaton", "uitgewist"],
     "items": [["Joden, islamieten en christenen hebben dezelfde voorvader … .", "Abraham"], ["In drie heilige boeken staat dat Mozes zijn volk uit Egypte naar … leidde.", "Kanaän"], ["Voor de echtheid van dit verhaal is nooit … gevonden.", "bewijs"], ["De verhalen zijn eeuwenlang doorverteld. Dat noemen we een … .", "overlevering"], ["Een gebeurtenis waar bewijs voor is, noemen we een … .", "feit"], ["Het jodendom, het christendom en de islam zijn … godsdiensten.", "monotheïstische"], ["Egyptenaren hadden een … godsdienst.", "polytheïstische"], ["Rond 1350 v.C. werd … farao van Egypte.", "Amenhotep IV"], ["Hij besloot nog maar in één god te geloven: … .", "Aton"], ["Hij veranderde zijn naam in … .", "Achnaton"], ["Na zijn dood moest elke herinnering aan deze farao … worden.", "uitgewist"]], "bk": "blz. 119, opdr. 15"},
    {"k": "sort", "q": "Geloof van de Egyptenaren of jodendom? (samenvattingsopdracht D)", "cats": ["geloof van Egyptenaren", "jodendom"], "items": [["polytheïstisch", "geloof van Egyptenaren"], ["monotheïstisch", "jodendom"], ["tempels, offers, priesters, mummificeren", "geloof van Egyptenaren"], ["Pesach, de tien geboden", "jodendom"], ["verhalen in de Tenach", "jodendom"], ["de ziel leeft voort in het dodenrijk", "geloof van Egyptenaren"]], "bk": "blz. 123, opdr. D", **CHK},
]
topics.append({"id": "p5", "nav": "2.5", "title": "Israëlieten in Egypte", "pages": "blz. 112-119", "n": 12, "bron": [112, 113, 114],
    "doelen": ["Je kunt vertellen waar het verhaal van Mozes over gaat.", "Je kunt beschrijven wat in heilige boeken staat over de vroegste geschiedenis van het jodendom.", "Je kunt uitleggen waarom we niet weten of het verhaal van Mozes echt gebeurd is.", "Je kunt een beschrijving geven van de godsdienstige revolutie van farao Achnaton."],
    "kern": ["Mozes is een belangrijk persoon in de joodse, christelijke en islamitische godsdienst. Volgens de verhalen groeide hij op in het oude Egypte en leidde hij de **Israëlieten** uit Egypte terug naar **Kanaän**.",
             "**Het verhaal:** de farao vond dat er te veel Israëlieten waren (een **mening**) → zwaar werk en pasgeboren jongens doden → een moeder zette haar baby in een mand bij de Nijl; de dochter van de farao vond hem en noemde hem Mozes → Mozes kreeg een boodschap van God → hij leidde de Israëlieten naar Kanaän → later de koninkrijken **Israël en Juda** (van Juda komt het woord Joden).",
             "Het verhaal staat in de **Tenach**, het heilige boek van de joden. Die geschiedenis begint bij **Abraham**, een nomade uit Mesopotamië met een **monotheïstische** godsdienst (één god), terwijl de mensen om hem heen een **polytheïstische** godsdienst hadden. God sloot een **verbond** met Abraham: Kanaän voor hem en zijn nakomelingen; in ruil geen andere goden. Dat is het begin van het **jodendom**. Later ontstonden het **christendom** en de **islam**; de verhalen over Abraham staan ook in de **Bijbel** en de **Koran**.",
             "Abraham kreeg met Hagar een zoon **Ismaël** (voorvader van de Arabieren) en met Sara een zoon **Isaak** (het Joodse volk). Na de uittocht (exodus) volgde een tocht van 40 jaar door de woestijn; Mozes kreeg de **tien geboden**.",
             "**Feit of verzinsel?** Een **feit** is iets waarvoor bewijs bestaat. Voor Mozes en de Israëlieten in Egypte is geen hard bewijs gevonden. De verhalen zijn eeuwenlang doorverteld: **overlevering**. Ze kunnen deels historische waarheid bevatten. Feit: Ramses II liet de stad Pi-Ramesse bouwen.",
             "**Achnaton:** Amenhotep IV werd rond 1350 v.C. farao en aanbad nog maar één god, de zonneschijf **Aton**; hij noemde zich Achnaton. Na zijn dood (rond 1335 v.C.) werd elke herinnering aan hem uitgewist en herstelde de jonge farao **Toetanchamon** het polytheïsme."],
    "let": ["**Ismaël** (met Hagar) → Arabieren; **Isaak** (met Sara) → Joodse volk. Mozes is géén zoon van Abraham.",
            "Abraham reisde **van Mesopotamië naar Kanaän**; zijn nakomelingen trokken later door een hongersnood **van Kanaän naar Egypte**.",
            "**Achnaton** (alleen Aton) ≠ **Toetanchamon** (herstelde het geloof in veel goden)."],
    "beg": B5, "qs": q5})

# ================= alle begrippen (blz. 124-125): elk begrip één keer per ronde, definitie → begrip
def term_alts(t):
    import re
    out = {t}
    if "/" in t: out |= set(x.strip() for x in t.split("/"))
    m = re.match(r"^(.*) \((.*)\)$", t)
    if m: out |= {m.group(1), m.group(2)}
    return sorted(out)
ALLB = [("2.1", B1), ("2.2", B2), ("2.3", B3), ("2.4", B4), ("2.5", B5)]
qb = [{"k": "type", "q": "Welk begrip hoort bij deze omschrijving?", "ctx": d[0].upper() + d[1:], "a": term_alts(t), "show": t, "bk": f"blz. {124 if par in ('2.1', '2.2') else 125}, {par}"}
      for par, L in ALLB for t, d in L]
topics.append({"id": "begr", "nav": "Begrippen", "title": "Alle begrippen van hoofdstuk 2", "pages": "blz. 124-125", "n": len(qb), "bron": [124, 125],
    "doelen": ["Je kent alle begrippen van hoofdstuk 2 en kunt bij elke omschrijving het juiste begrip noemen."],
    "kern": [f"**{par}:** " + " · ".join(f"**{t}** – {d}" for t, d in L) for par, L in ALLB],
    "let": ["Lijken op elkaar: **staat** (gebied met een eigen regering) · **rijk** (grondgebied van een staat) · **koninkrijk** (staat met een koning) · **volk** (groep met gezamenlijke taal en/of cultuur).",
            "**polytheïstisch** = geloof in meer goden · **monotheïstisch** = geloof in één god.", "**feit** (bewijs) · **overlevering** (doorverteld verhaal) · **mening** (wat je ergens van vindt)."],
    "beg": [], "qs": qb})

# ================= begrip → omschrijving: zelf de omschrijving schrijven en nakijken met het boek
qo = [{"k": "open", "q": f"Wat betekent **{t}**? Schrijf de omschrijving op.", "need": 1, "pts": [f"{t}: {d}"], "bk": f"blz. {124 if par in ('2.1', '2.2') else 125}, {par}"}
      for par, L in ALLB for t, d in L]
topics.append({"id": "begr2", "nav": "Begrip → uitleg", "title": "Begrippen omschrijven", "pages": "blz. 124-125", "n": len(qo), "bron": [124, 125],
    "doelen": ["Je kunt bij elk begrip van hoofdstuk 2 in je eigen woorden de omschrijving geven."],
    "kern": ["Je krijgt het **begrip** en schrijft zelf de **omschrijving** op. Daarna zie je de omschrijving uit het boek en vink je aan of jouw antwoord hetzelfde betekent.",
             "Eerlijk nakijken: jouw zin hoeft niet woord voor woord hetzelfde te zijn, maar de **kern** moet erin zitten (bijv. *staat* = gebied **met een eigen regering**, niet alleen ‘een gebied’)."]
            + [f"**{par}:** " + " · ".join(f"**{t}** – {d}" for t, d in L) for par, L in ALLB],
    "let": ["Een omschrijving is pas goed als je het begrip ermee kunt onderscheiden van een begrip dat erop lijkt (staat ↔ rijk ↔ koninkrijk, feit ↔ overlevering ↔ mening).",
            "Schrijf het eerst echt op voordat je op ‘Kijk na’ drukt: alleen zo onthoud je het."],
    "beg": [], "qs": qo})

# ================= tien tijdvakken: alleen jaartallen en namen
TV = [("Tijd van jagers en boeren", "tot 3000 v.C.", "-3000"), ("Tijd van Grieken en Romeinen", "3000 v.C. – 500", "3000vc-500"),
      ("Tijd van monniken en ridders", "500 – 1000", "500-1000"), ("Tijd van steden en staten", "1000 – 1500", "1000-1500"),
      ("Tijd van ontdekkers en hervormers", "1500 – 1600", "1500-1600"), ("Tijd van regenten en vorsten", "1600 – 1700", "1600-1700"),
      ("Tijd van pruiken en revoluties", "1700 – 1800", "1700-1800"), ("Tijd van burgers en stoommachines", "1800 – 1900", "1800-1900"),
      ("Tijd van de wereldoorlogen", "1900 – 1950", "1900-1950"), ("Tijd van televisie en computer", "vanaf 1950", "1950-")]
VC = ["v.C.", "v.C", "vC", "v.Chr.", "v. Chr.", "v. C.", "voor Christus"]
SEP = ["-", " - ", "–", " – ", " tot ", " t/m "]
def years(code):
    """alle gangbare schrijfwijzen van een periode (open vraag, niet streng)"""
    out = set()
    if code == "-3000":
        for v in VC: out |= {f"tot 3000 {v}", f"voor 3000 {v}", f"tot -3000"}
    elif code == "1950-":
        out |= {"vanaf 1950", "na 1950", "sinds 1950", "1950-nu", "1950 - nu", "1950 tot nu", "van 1950 tot nu", "1950 tot heden", "vanaf 1950 tot nu"}
    else:
        a, b = code.split("-")
        starts = [f"3000 {v}" for v in VC] + ["-3000"] if a == "3000vc" else [a]
        ends = [b, f"{b} n.C.", f"{b} nC", f"{b} n.Chr."] if a == "3000vc" else [b]
        for x in starts:
            for sp in SEP:
                for y in ends: out |= {f"{x}{sp}{y}", f"van {x}{sp.strip() if sp.strip() == 'tot' else sp.strip()} {y}".replace("  ", " ")}
    return sorted(out)
TJ = {"-3000": "tot 3000 v.C. | tot 3000 vC | tot 3000 v.Chr | tot 3000 voor Christus", "3000vc-500": "3000 v.C. – 500 | 3000 vC – 500 | 3000 v.C. tot 500 | 3000 v.C. – 500 n.C. | 3000 vC – 500 nC | 3000 voor Christus tot 500", "1950-": "vanaf 1950 | na 1950 | sinds 1950 | 1950 – nu"}
NM = lambda name: [name, name[9:]]
TABLES = {"tvnaam": {"title": "De tien tijdvakken", "rows": [[y, f"{name} | {name[9:]}", ""] for name, y, c in TV]},
          "tvjaar": {"title": "Jaartallen van de tijdvakken", "rows": [[name, TJ.get(c, f"{y} | {y.replace(' – ', ' tot ')}"), ""] for name, y, c in TV]}}
q6 = [{"k": "conj", "tab": "tvnaam", "q": "Vul de tabel in: schrijf bij elke periode de naam van het tijdvak (je mag ‘Tijd van’ weglaten).", "bk": "blz. 376-379"},
      {"k": "conj", "tab": "tvjaar", "q": "Vul de tabel in: schrijf bij elk tijdvak de jaartallen (bijv. 1500 – 1600).", "bk": "blz. 376-379"},
      {"k": "order", "q": "Zet de tien tijdvakken op de goede plek op de tijdlijn (van oud naar nieuw).", "items": [t[0] for t in TV], "bk": "blz. 376-379"},
      {"k": "order", "q": "Zet de jaartallen van de tijdvakken op de tijdlijn (van oud naar nieuw).", "items": [t[1] for t in TV], "bk": "blz. 376-379"}]
for i, (name, y, c) in enumerate(TV):
    q6.append({"k": "type", "q": f"Welk tijdvak hoort bij **{y}**?", "a": NM(name), "show": name, "tab": "tvnaam", "row": i, "bk": "blz. 376-379"})
    q6.append({"k": "type", "q": f"Wat zijn de jaartallen van de **{name}**?", "a": years(c), "show": y, "tab": "tvjaar", "row": i, "bk": "blz. 376-379"})
for i in range(len(TV) - 1):
    q6.append({"k": "type", "q": f"Welk tijdvak komt ná de **{TV[i][0]}**?", "a": NM(TV[i + 1][0]), "show": TV[i + 1][0], "tab": "tvnaam", "row": i + 1, "bk": "blz. 376-379"})
for yr, k in [("1650", 5), ("1250", 3), ("750", 2), ("1850", 7), ("1500 v.C.", 1), ("1925", 8), ("1550", 4), ("1750", 6)]:
    q6.append({"k": "type", "q": f"In welk tijdvak valt het jaar **{yr}**?", "a": NM(TV[k][0]), "show": TV[k][0], "tab": "tvnaam", "row": k, "bk": "blz. 376-379"})
topics.append({"id": "tv", "nav": "Tijdvakken", "title": "De tien tijdvakken", "pages": "blz. 376-379", "n": 12, "bron": [376, 377, 378, 379],
    "doelen": ["Je kent de jaartallen van de tien tijdvakken.", "Je kent de namen van de tien tijdvakken en hun volgorde."],
    "kern": [f"{i + 1}. **{name}** – {y}" for i, (name, y, c) in enumerate(TV)] + [
             "Ezelsbruggetje voor de volgorde (eerste letters J-G-M-S-O-R-P-B-W-T): *Jan Gaat Met Sara Op Reis Per Boot Want Treinen staken.*",
             "Ezelsbruggetje voor de jaartallen: eerst 3000 v.C., dan stappen van **500** (500, 1000, 1500), daarna elke **100** jaar een nieuw tijdvak (1600, 1700, 1800, 1900), en dan **1950**."],
    "fig": [["fig/oudheid.jpg", "Prehistorie en oudheid (blz. 376)"], ["fig/tijdvakken.jpg", "Vroegmoderne en moderne tijd (blz. 379)"]],
    "let": ["Tijdvak 2 begint in **3000 v.C.** (vóór Christus) en loopt door tot **500** (na Christus).", "Na 1500 duurt elk tijdvak **100 jaar**, behalve de wereldoorlogen: **1900 – 1950**.", "Tijdvak 10 heeft geen eindjaar: **vanaf 1950**."],
    "beg": [], "qs": q6})

for t in topics:
    t["bronTitle"] = "Boek en PPT " + t["pages"]
data = {
    "meta": {"id": "geschiedenis-pw2", "type": "leer", "brand": "Geschiedenis", "sub": "H2 Het oude Egypte", "title": "Proefwerk H2 Het oude Egypte", "toets": "proefwerk", "lidw": "het", "examDate": "2026-11-23"},
    "instructie": "Hoofdstuk 2 uit het boek, de PowerPoint, de begrippen (achterin het hoofdstuk) en de tien tijdvakken.",
    "instructieVerbatim": "Hoofdstuk 2 leren uit het boek\n\nPowerpoint\n\nBegrippen (achterin het hoofdstuk\n\nTien tijdvakken",
    "C": "Dit antwoord is zelf geschreven op basis van het boek. Check het met je boek of je docent.",
    "extra": "Tip uit het boek: oefen ook met de Begrippentrainer en de Oefentoets van hoofdstuk 2 op Geschiedeniswerkplaats online.",
    "tables": TABLES,
    "bronLabel": "Boekpagina's, PPT en instructie",
    "bronnen": {"pages": list(range(68, 126)) + [376, 377, 378, 379] + [S(i, f"dia {i}") for i in range(1, 19)]},
    "topics": topics,
}
json.dump(data, open(f"{M}/data.json", "w"), ensure_ascii=False, indent=1)
print(len(topics), "onderwerpen", {t["id"]: len(t["qs"]) + len(t["beg"]) for t in topics})
