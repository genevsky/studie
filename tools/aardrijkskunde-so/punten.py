"""De 100 plekken van de topografiekaart (Topografie in de klas, cito100 Nederland): naam, soort (p plaats, v provincie, w water, g gebied) en ongeveer de plek op de rechtgedraaide foto (3000x4000)."""
P = """Den Helder p 1095 1275
Alkmaar p 1085 1612
Enkhuizen p 1418 1545
Purmerend p 1205 1745
Zaandam p 1115 1805
Haarlem p 1005 1865
Amsterdam p 1165 1885
Amstelveen p 1140 1950
Hilversum p 1330 2030
Amersfoort p 1470 2112
Utrecht (stad) p 1295 2178
Alphen a.d. Rijn p 1003 2135
Gouda p 1033 2260
Leiden p 897 2100
Den Haag p 778 2175
Zoetermeer p 890 2200
Delft p 803 2257
Rotterdam p 877 2355
Dordrecht p 990 2477
Leeuwarden p 1725 1030
Sneek p 1645 1200
Drachten p 1912 1128
Heerenveen p 1810 1280
Groningen (stad) p 2200 1000
Delfzijl p 2405 880
Veendam p 2395 1115
Assen p 2200 1235
Emmen p 2412 1452
Hoogeveen p 2150 1520
Meppel p 1975 1548
Emmeloord p 1700 1540
Lelystad p 1530 1755
Almere p 1370 1885
Kampen p 1805 1707
Zwolle p 1908 1745
Deventer p 1960 2010
Zutphen p 1985 2130
Almelo p 2270 1905
Hengelo p 2355 1995
Enschede p 2428 2040
Apeldoorn p 1840 2045
Arnhem p 1800 2300
Wageningen p 1645 2310
Doetinchem p 2050 2320
Nijmegen p 1770 2450
Middelburg p 300 2800
Vlissingen p 275 2847
Terneuzen p 435 2980
Bergen op Zoom p 735 2817
Roosendaal p 850 2780
Breda p 1060 2718
Tilburg p 1280 2760
's-Hertogenbosch p 1408 2610
Oss p 1530 2520
Eindhoven p 1525 2885
Helmond p 1635 2842
Venlo p 1975 2970
Roermond p 1855 3175
Maastricht p 1650 3535
Heerlen p 1845 3510
Noord-Holland v 1195 1560
Fryslân (Friesland) v 1625 1080
Groningen (prov.) v 2335 985
Drenthe v 2230 1340
Overijssel v 2055 1735
Flevoland v 1600 1765
Gelderland v 2065 2230
Utrecht (prov.) v 1205 2190
Zuid-Holland v 1070 2395
Noord-Brabant v 1430 2770
Zeeland v 438 2805
Limburg v 1755 3090
Waddenzee w 1440 960
IJsselmeer w 1520 1475
Markermeer w 1380 1725
Noordzeekanaal w 1025 1790
Amsterdam-Rijnkanaal w 1225 2075
Lek w 1245 2310
Neder-Rijn w 1575 2325
IJssel w 1900 1920
Waal w 1260 2460
Nieuwe Waterweg w 670 2300
Oosterschelde w 440 2640
Westerschelde w 345 2890
Maas w 1730 3285
Texel g 1125 1150
Vlieland g 1290 925
Terschelling g 1465 800
Ameland g 1728 765
Schiermonnikoog g 2063 337
Afsluitdijk g 1360 1225
Schiphol g 1085 1950
Haarlemmermeer g 1015 2010
Randstad g 835 2120
Rijnmond g 850 2525
Biesbosch g 1103 2562
Veluwe g 1730 1975
Twente g 2235 1985
Zeeuws-Vlaanderen g 530 3020
Vaalserberg g 1860 3650"""
PTS = []
for line in P.splitlines():
    *n, t, x, y = line.split(); PTS.append([" ".join(n), t, int(x), int(y)])
