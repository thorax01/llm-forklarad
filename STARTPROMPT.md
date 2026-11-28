# Startprompt för Claude Code

## Förberedelser (görs en gång, av dig)

1. Skapa mappen och lägg in filerna. Alla ska ligga direkt i mappen:
   - `index.html` och `01-nasta-token.html` (från zip-filen eller projektet)
   - `CLAUDE.md`, `SPEC.md` och den här filen

2. Starta git och gör en första commit, så att utgångsläget finns sparat:

   ```bash
   cd llm-forklarad
   git init -b main
   git add .
   git commit -m "Utgångsläge: startsida, animation 1 och specifikation"
   ```

3. Starta Claude Code i mappen (`claude`) och klistra in prompten nedan.
   Om du vill att det ska gå utan att du godkänner varje filändring kan du
   slå på automatiskt godkännande av ändringar (Shift+Tab i Claude Code).
   Det kan ändå fråga om lov för vissa kommandon.

---

## Prompten (klistra in allt mellan strecken)

---

Du ska bygga klart hela repot på egen hand. Jag vill bara se slutresultatet.

Läs först `CLAUDE.md` och `SPEC.md` i sin helhet. SPEC.md beskriver varje
animation på tre nivåer och är facit. CLAUDE.md beskriver ramen, stilen,
kontrollerna och git-reglerna.

Arbeta i den här ordningen och gör **en commit efter varje punkt**:

1. **Testverktyg.** Skriv ett skript i `tools/` som tar skärmbilder med en
   headless-webbläsare (Chrome, Chromium eller Edge – använd det som finns)
   i 1920×1080 och 2560×1440, för en given fil och nivå, och som fångar
   fel från konsolen. Lägg `tools/screenshots/` i `.gitignore`.
2. **Startsidan** med nivåval enligt SPEC.md.
3. **Animation 1** – bygg ut den befintliga filen med de tre nivåerna.
   Behåll allt som fungerar i dag.
4. **Animation 2 – Tokenisering**
5. **Animation 3 – Embeddings**
6. **Animation 4 – Attention**
7. **Animation 5 – Temperatur**
8. **Animation 6 – Träning**
9. **Slutkontroll** av alla sju sidor på alla tre nivåer enligt avsnittet
   "Kontroll innan något är klart" i CLAUDE.md. Rätta det du hittar.
10. **README.md** med: vad repot är, hur man startar (dubbelklicka på
    `index.html`, tryck F11), tangenter, och hur nivåerna fungerar.

Regler under arbetet:

- **Fråga mig inte.** När SPEC.md inte räcker: ta det enklaste beslutet som
  följer andan i SPEC.md och CLAUDE.md, och skriv ner det i `BESLUT.md`
  (en punkt per beslut: vad, varför, vilken fil).
- Gör kontrollerna för varje animation innan du committar den, och titta på
  skärmbilderna.
- Om något inte går att lösa: gör färdigt resten, och beskriv problemet i
  `BESLUT.md` under rubriken "Olöst".

När du är helt klar, skriv en kort sammanfattning till mig:
- vad som är byggt, med en rad per fil
- de viktigaste besluten i BESLUT.md
- sådant du är osäker på och som jag särskilt bör titta på
- `git log --oneline`

---
