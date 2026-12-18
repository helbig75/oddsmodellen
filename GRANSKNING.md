# Uppdrag: total granskning av appen "Ett bra BETT" (beställt 2026-12-18)

Christian vill att appen blir "ultra proffsig". Gör granskningen i faser, en fas i taget,
och visa resultatet för varje fas innan nästa börjar. Skriv en rad i LOGG.md per beslut.
Regel 6 i CLAUDE.md gäller: inget som kan kosta pengar, inga betalkort, inga nya betaltjänster.

## Fas 1 – Användarresan (läs web/index.html, detalj.js, detalj.css)
- Räkna klick från att appen öppnas till varje viktig sak: värdespel, insats, arbitrage,
  trender, lagform, inbördes möten, sammanfattning, facit, mina testspel.
- Menyerna: vad ligger i varje flik (Spel, Matcher, Detalj, Facit, Om)? Ligger saker
  på rätt ställe? Finns dubbletter eller sådant som borde slås ihop?
- Språket: allt ska gå att förstå utan bettingvana (minst/högst, chans i %, rättvist odds).
- UI: mobil först (375–430 px), läsbarhet, kontrast, tryckytor ≥ 44 px, laddtid,
  tillgänglighet (skärmläsare, rörelsekänslighet), tomma lägen och fel.

## Fas 2 – Beräkningarna
- Gå igenom formler i appen och i python/ (rättvisa odds, power-metoden, värde, Kelly,
  arbitrage, pOver/negativ binomial, trender, CLV). Leta fel och avrundningsproblem.
- Kontrollera att inget läcker data (grundregel 1–3) och att texterna inte lovar mer
  än testerna visar (detaljspel är INTE belagda – kalla dem aldrig signal).

## Fas 3 – Uppdateringstakt
- .github/workflows/drift.yml: när körs den, hur lång tid tar den, kan data bli fräschare
  utan fler krediter? Hur snabbt når en ny version mobilen (cache, Uppdatera-knappen)?

## Fas 4 – Vad kan komplettera (GitHub och öppna datakällor)
- Sök på GitHub efter öppna, gratis projekt och data som kan tillföra värde
  (t.ex. xG, startelvor, skador, domarstatistik, väder). Bara sådant med fri licens.
- Spelbolag: undersök bara OFFICIELLA och GRATIS källor (öppna API:er, publika flöden).
  Skrapa inte bolagens sidor – det bryter mot deras villkor. Inget som kräver konto med
  betalkort. Varje ny källa räknas mot gratisgränsen innan den föreslås.

## Leverans
- En prioriterad lista: problem (allvarligt → litet), förslag, uppskattad insats.
- Christian väljer vad som byggs. Bygg sedan i små, verifierbara steg.
