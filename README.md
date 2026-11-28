# LLM förklarad

Åtta korta animationer som förklarar, en sak i taget, hur en stor
språkmodell (LLM) som ChatGPT eller Claude skriver text. De är gjorda för att
visas på en stor skärm medan någon pratar, och varje animation finns på fyra
nivåer.

| Nr | Fil | Idé |
|---|---|---|
| 0 | `00-inledning.html` | Inledning: vad en språkmodell är, och en karta över serien. Börja här. |
| 1 | `01-nasta-token.html` | Modellen skriver genom att gissa en bit i taget och upprepa. |
| 2 | `02-tokenisering.html` | Text delas upp i bitar (tokens), och varje bit blir ett tal. |
| 3 | `03-embeddings.html` | Ord blir punkter i ett rum, och liknande ord hamnar nära varandra. |
| 4 | `04-attention.html` | För att förstå ett ord tittar modellen på orden före. |
| 5 | `05-temperatur.html` | Ett reglage styr hur djärvt modellen väljer ord. |
| 6 | `06-traning.html` | Modellen lär sig genom att gissa, jämföra med facit och justera. |
| 7 | `07-fortraning.html` | Förträning: nästa-token-gissning på enorma mängder text. |
| 8 | `08-eftertraning.html` | Efterträning: från textgissare till hjälpsam assistent. |

Allt är ren HTML, CSS och JavaScript i fristående filer. Det behövs ingen
installation och ingen internetuppkoppling.

## Starta

1. Dubbelklicka på `index.html`. Den öppnas i webbläsaren.
2. Tryck **F11** för helskärm.
3. Välj nivå och klicka på en animation (eller tryck 1–8).

Animationerna öppnas pausade på första steget. Tryck mellanslag för att
starta, eller stega fram med →.

## Tangenter

**Startsidan**

| Tangent | Gör |
|---|---|
| 0 | Öppnar inledningen |
| 1–8 | Öppnar animation 1–8 |
| Q / W / E / R | Väljer nivå 1 / 2 / 3 / 4 |

**I en animation**

| Tangent | Gör |
|---|---|
| Mellanslag | Starta / pausa |
| → | Nästa steg |
| ← | Föregående steg (pausar) |
| M | Visa / dölj talarmanualen |
| Esc | Tillbaka till startsidan |

Knapparna gör samma sak. Hastigheten (Långsam / Normal / Snabb) väljs uppe
till höger. Efter sista steget börjar animationen om. Med Föregående kan man
backa hela vägen till början. I animation 5 kan reglaget också dras med
musen.

## Nivåer

| Nivå | Namn | För vem |
|---|---|---|
| 1 | Nybörjare | Vet ingenting om AI. Vardagliga ord, inga fackuttryck. |
| 2 | Viss kunskap | Har använt ChatGPT eller Claude. Några fackord förklaras. |
| 3 | Kunnig | Vet en del om AI. Visar mekanismen och siffrorna. |
| 4 | Fördjupning | Vill se under huven. Hur det görs i praktiken. |

- Nivån väljs på startsidan och följer med i länkarna som `?niva=1`, `2`,
  `3` eller `4`. Man kan alltså också öppna t.ex. `04-attention.html?niva=4`
  direkt.
- Senast valda nivå sparas i webbläsaren och används nästa gång. Utan sparad
  nivå blir det nivå 1.
- Varje animation visar samma idé på alla nivåer. En högre nivå visar mer
  exakt och mer detaljerat, inte fler idéer.
- Nivå 4 visar hur det görs i praktiken: KV-cache och kontextfönster,
  BPE som lärs från text, räkna med ord (kung − man + kvinna), ett helt
  transformerblock, top-k mot top-p och entropi, samt backpropagation med
  SGD mot Adam.
- Varje nivå har en egen talarmanual (tangenten M) med vad publiken ska
  förstå och vilken förenkling som bör nämnas.

Siffror som ser uträknade ut (sannolikheter, softmax, likhet, attention,
förlust) räknas verkligen ut i koden. Exempeldata som ord-ID:n och
tokenuppdelningar är påhittade men rimliga. Det står i talarmanualen.

## Övriga filer

- `SPEC.md` – vad varje animation ska visa på varje nivå.
- `CLAUDE.md` – regler för ram, stil och kontroller.
- `BESLUT.md` – beslut som togs där SPEC.md inte räckte.
- `tools/` – testskript (inte en del av presentationen). Kräver Python 3
  och Chrome, Chromium eller Edge:
  - `python tools/shot.py alla` tar skärmbilder i 1920×1080 och 2560×1440
    och letar efter konsolfel och scroll. Bilderna hamnar i
    `tools/screenshots/`.
  - `python tools/check.py alla` provar knappar, tangenter, loop och
    backning på alla nivåer.
