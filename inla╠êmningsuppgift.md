# Inlämningsuppgift

---

## **Introduktion**

- Gruppen bygger ett kampanjverktyg för ett tilldelat tema. Verktyget läser kunder från en CSV-fil, placerar varje kund i ett segment och skriver en kampanjlista. Alla skriver kod. Alla talar vid redovisningen.

Inlämning 17 december, senast kl. 23:59. En inlämning per grupp: zip-fil eller länk till ett Git-repo, med all källkod och CSV-filen. Redovisning samma dag, cirka 10 minuter plus frågor. Grupp om 3 eller 4. Betyg IG eller G, gemensamt. Den som inte deltagit, eller inte kan förklara gruppens kod, kan få ett eget betyg. Vid IG finns ett tillfälle att komplettera.

Temat står i temafilen i den här mappen. Fält, segment, ordning och kampanjlista tas därifrån. Saknas något där gäller kraven här.

---

## **Specifikation**

Verktyget ska kunna:

- Läsa in kunder från en CSV-fil.
- Placera varje kund i ett segment.
- Lista kunderna i ett valt segment.
- Skriva en kampanjlista till en CSV-fil.
- Visa hur många kunder som hamnade i varje segment.

Textmeny eller ett `main`-skript. CSV, med den rubrikrad temat anger.

---

## **Godkänt**

### **Segment**

- Basklassen `Segment` har namn och beskrivning.
- Tre subklasser ärver från `Segment`, ett kampanjsegment var. Klassnamnen står i temat. Varje subklass har en egen `matches`.
- Ett fjärde segment, Övriga, ärver också från `Segment` och ligger sist. Det tar alla som blir kvar.
- Delad beräkning ligger på ett ställe.

### **Campaign**

- Äger segmenten och kunderna.
- Varje kund hamnar i exakt ett segment.
- Segmenten prövas i temats ordning. Första träff gäller.
- Placeringen anropar `matches` på segmenten. Ingen `isinstance`. Ingen kedja av `if` på kundtyp.

### **Kund**

- En kundklass med fälten från temat.
- `@property` på minst ett fält som valideras.
- `__str__` eller `__repr__` för kund och segment.

Koden delas i minst tre egna moduler.

### **CSV och ogiltig data**

- Minst 12 giltiga kunder, och minst en kund i varje segment, inklusive Övriga.
- Minst en ogiltig rad.
- Tomt namn, tomt kund-id och temats övriga ogiltiga värden ger ett tydligt undantag. Minst en undantagsklass är er egen.
- `try`/`except` runt filläsning och filskrivning.
- En ogiltig rad hoppas över, med ett meddelande om varför. Resten av filen läses.
- Saknas en kolumn i rubriken avbryts inläsningen.

---

## **Betygsgränser**

- **Godkänt:** specifikationen är genomförd, programmet går att köra, och gruppen redovisar enligt nedan.
- **Icke godkänt:** basklass och egna segmentregler, att kampanjen äger segment och kunder, property, undantag eller filhantering saknas, segmenten väljs med typkontroll, programmet går inte att köra, eller redovisningen uteblir.

Betyget sätts på koden och redovisningen tillsammans.

---

## **Demonstration**

Alla talar. Koden öppen, terminalen i rätt katalog.

1. Vad verktyget gör och vilka segment som finns.
2. Basklassen `Segment`, subklasserna som ärver från den, att `Campaign` äger segment och kunder, och property.
3. Loopen som anropar `matches`.
4. Körning: läs in filen, visa ett segment, skriv en kampanjlista, visa antal per segment.
5. Ett ogiltigt fall som fångas.
