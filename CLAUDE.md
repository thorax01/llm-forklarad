# CLAUDE.md – LLM förklarad

Regler för det här repot. Läs hela filen och `SPEC.md` innan du ändrar något.

## Vad repot är

En serie animationer som förklarar hur en stor språkmodell (LLM) fungerar.
De visas på en stor skärm medan Thomas pratar. Varje animation finns på fyra
nivåer, som väljs på startsidan. Innehållet per animation och nivå står i
`SPEC.md`. **SPEC.md är facit** – avvik inte från den utan att skriva varför
i `BESLUT.md`.

## Filer

```
index.html              Startsida med nivåval och länkar
00-inledning.html       Inledning: vad är en språkmodell?
01-nasta-token.html     Animation 1 (finns – ska byggas ut med nivåer)
02-tokenisering.html
03-embeddings.html
04-attention.html
05-temperatur.html
06-traning.html
07-fortraning.html
08-eftertraning.html
SPEC.md                 Innehåll per animation och nivå
CLAUDE.md               Den här filen
BESLUT.md               Egna beslut du tog när SPEC.md inte räckte
tools/                  Testskript (inte en del av presentationen)
```

Alla HTML-filer ligger i repots rot, i samma mapp.

## Tekniska krav (får inte brytas)

- Ren HTML, CSS och JavaScript. Ingen byggprocess, inga ramverk, inga
  bibliotek, inga CDN-länkar, inga typsnitt utifrån.
- Varje animation är **en fristående fil** med egen `<style>` och `<script>`.
  Ingen gemensam CSS- eller JS-fil.
- Ska fungera offline genom att dubbelklicka på filen (`file://`).
- Alla texter på svenska, korta och i klarspråk. Fackord introduceras bara
  på den nivå där SPEC.md säger det.

## Utseende (samma i alla filer)

Använd exakt dessa variabler (hämtade från `01-nasta-token.html`):

```css
:root {
  --text: #141413; --text-2: #3d3c38; --text-3: #5a5954;
  --bg: #e6e4dc; --surface: #ffffff; --neutral: #e8e6de; --border: #bfbcb1;
  --accent-bg: #d2e5fa; --accent-text: #063a70;
  --purple: #5a4bd8; --purple-light: #a39bf0;
  --gray-node: #a3a197; --gray-line: #6f6e68;
  --green: #0e8a5f; --radius: .5rem;
}
html { font-size: clamp(16px, 1.15vw, 32px); }
main { max-width: 68rem; margin: 0 auto; }
```

- Alla storlekar i `rem`/`em`, aldrig fasta `px` för text och layout
  (undantag: 1px-ramar).
- Lugn stil: ljus bakgrund, vitt kort för själva animationen, få färger.
  Lila = det modellen gör, grönt = resultat/vinnare, blått = nytt/markerat.
  Fler färger bara om SPEC.md kräver det (t.ex. grupper i embeddings) –
  dämpade, max fyra extra.
- Inga distraherande effekter: inga studsar, skuggor, gradienter eller
  blinkningar. Mjuka övergångar 0,3–0,8 s är OK.
- **Allt ska rymmas utan scroll på 1920×1080 och 2560×1440 i helskärm**
  (talarmanualen undantagen).

## Gemensam ram för varje animation

Kopiera ramen från `01-nasta-token.html`, så att alla animationer beter sig
likadant:

1. Länken "← Alla animationer" överst (till `index.html`, behåll `?niva=`).
2. Rubrik (h1) och en ingress på en mening.
3. Nivåmärke uppe till höger, t.ex. "Nivå: Nybörjare" (diskret, grå text).
4. Kontrollrad: **▶ Starta** (lila, blir Pausa/Spela efter första start),
   **◀ Föregående**, **Nästa steg ▶**, och till höger **Hastighet**
   Långsam / Normal / Snabb (faktor 1,7 / 1 / 0,6 på alla tider).
5. Stegtext: numrerad mening som säger vad som händer just nu.
6. Själva animationen.
7. Talarmanual i en gul ruta (`<aside id="manual" hidden>`), visas med M.
8. Tangentrad längst ner.

Beteende:
- Sidan öppnas **pausad** på första steget.
- **Föregående** använder ögonblicksbilder av tillståndet (inte omräkning),
  backar hela vägen till början och **pausar** automatiskt. Knappen är
  gråad när det inte går att backa.
- Animationen loopar: efter sista steget börjar den om från början.
- Tangenter: Mellanslag = starta/pausa, ← / → = steg, M = talarmanual,
  Esc = startsidan. Inga andra tangenter utan att SPEC.md säger det.
- Döp inte variabler till namn som krockar med `window` (t.ex. `history`,
  `name`, `status`).
- Använd inte `requestAnimationFrame` för att starta CSS-övergångar; tvinga
  omritning med `void el.offsetWidth` och sätt sedan värdet.

## Nivåer

| Nivå | Parameter | Namn | Publik |
|---|---|---|---|
| 1 | `?niva=1` | Nybörjare | Vet ingenting om AI eller LLM:er |
| 2 | `?niva=2` | Viss kunskap | Har använt ChatGPT/Claude, hört begrepp som "token" |
| 3 | `?niva=3` | Kunnig | Vet mycket om AI, vill se mekanismen och siffrorna |
| 4 | `?niva=4` | Fördjupning | Vill se under huven: hur det görs i praktiken |

- Nivån läses från `?niva=` i adressen. Saknas den: från `localStorage`
  (nyckel `llm-forklarad-niva`, läs/skriv inom `try/catch`). Saknas den
  också: nivå 1.
- Varje animation har **en** fil med innehållet för alla nivåer i ett
  objekt, t.ex. `const CONTENT = { 1: {...}, 2: {...}, 3: {...}, 4: {...} }`.
  Samma motor, olika data, stegtexter och detaljer.
- **En idé per animation på alla nivåer.** Högre nivå = mer exakt och mer
  detaljer om samma idé, inte fler idéer.
- Varje nivå har en egen talarmanual (2–4 meningar): vad visas, vad ska
  publiken förstå, vilken förenkling bör nämnas.

## Ärlighet

Förenklingar är OK men får inte vara fel. Om siffror visas som om de vore
beräknade (sannolikheter, softmax, avstånd, förlust) ska de **räknas ut i
koden** och stämma, inte hittas på. Exempeldata som är påhittad (t.ex.
token-ID:n eller en tokenuppdelning) ska vara rimlig, och talarmanualen ska
säga att den är illustrativ.

## Kontroll innan något är klart

Varje animation räknas som klar först när allt detta är gjort:

1. Inga fel i webbläsarkonsolen på någon nivå.
2. Skärmbild i 1920×1080 och 2560×1440 för varje nivå, vid start och mitt i
   animationen: inget scrollar, ingen text bryts konstigt, inget överlappar.
   Titta på bilderna, lita inte bara på att skriptet gick igenom.
3. Alla knappar och tangenter fungerar, inklusive att backa över ett varv.
4. Länken tillbaka och Esc leder till `index.html` med rätt nivå.
5. Texterna stämmer med SPEC.md för respektive nivå.

Använd en webbläsare i headless-läge (Chrome, Chromium eller Edge) för
skärmbilderna. Lägg testskripten i `tools/`. Spara inte skärmbilder i git
(lägg `tools/screenshots/` i `.gitignore`).

## Git

- Arbeta på grenen `main`. En commit per avslutad del (se `STARTPROMPT.md`),
  så att Thomas kan jämföra steg för steg.
- Commit-meddelanden på svenska, i imperativ: "Lägg till animation 2 –
  Tokenisering".
- Ändra aldrig historiken (ingen `rebase`, `reset --hard` eller
  `push --force`).
