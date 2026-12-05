"""Per provincie: (id, provincie, plekken). Wateren en gebieden die over de grens lopen staan bij elke provincie die ze raken,
zolang hun symbool op de kaart in de uitsnede van die provincie valt (de Maas staat bv. alleen in Limburg op de kaart)."""
PROV = [
 ("gr", "Groningen (prov.)", ["Groningen (stad)", "Delfzijl", "Veendam"]),
 ("fr", "Fryslân (Friesland)", ["Leeuwarden", "Sneek", "Drachten", "Heerenveen", "Vlieland", "Terschelling", "Ameland", "Schiermonnikoog", "Waddenzee", "IJsselmeer", "Afsluitdijk"]),
 ("dr", "Drenthe", ["Assen", "Emmen", "Hoogeveen", "Meppel"]),
 ("ov", "Overijssel", ["Kampen", "Zwolle", "Deventer", "Almelo", "Hengelo", "Enschede", "Twente", "IJssel"]),
 ("fl", "Flevoland", ["Emmeloord", "Lelystad", "Almere", "IJsselmeer", "Markermeer"]),
 ("ge", "Gelderland", ["Apeldoorn", "Zutphen", "Arnhem", "Wageningen", "Doetinchem", "Nijmegen", "Veluwe", "IJssel", "Neder-Rijn", "Waal"]),
 ("nh", "Noord-Holland", ["Den Helder", "Alkmaar", "Enkhuizen", "Purmerend", "Zaandam", "Haarlem", "Amsterdam", "Amstelveen", "Hilversum", "Texel", "Schiphol", "Haarlemmermeer", "Noordzeekanaal", "Waddenzee", "IJsselmeer", "Markermeer", "Afsluitdijk", "Amsterdam-Rijnkanaal", "Randstad"]),
 ("ut", "Utrecht (prov.)", ["Utrecht (stad)", "Amersfoort", "Amsterdam-Rijnkanaal", "Lek", "Neder-Rijn"]),
 ("zh", "Zuid-Holland", ["Leiden", "Den Haag", "Zoetermeer", "Delft", "Alphen a.d. Rijn", "Gouda", "Rotterdam", "Dordrecht", "Rijnmond", "Nieuwe Waterweg", "Randstad", "Lek", "Waal", "Biesbosch"]),
 ("ze", "Zeeland", ["Middelburg", "Vlissingen", "Terneuzen", "Zeeuws-Vlaanderen", "Oosterschelde", "Westerschelde"]),
 ("nb", "Noord-Brabant", ["Bergen op Zoom", "Roosendaal", "Breda", "Tilburg", "'s-Hertogenbosch", "Oss", "Eindhoven", "Helmond", "Biesbosch", "Waal", "Oosterschelde"]),
 ("li", "Limburg", ["Venlo", "Roermond", "Maastricht", "Heerlen", "Vaalserberg", "Maas"]),
]
