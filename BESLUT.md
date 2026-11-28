# BESLUT

Egna beslut där SPEC.md eller CLAUDE.md inte räckte. En punkt per beslut:
vad, varför, vilken fil.

## Testverktyg

- **Python + Edge i stället för Node/Puppeteer.** Datorn har Edge och Python
  men inte Node. `tools/shot.py` pratar DevTools-protokollet direkt med en
  liten egen WebSocket-klient, så att inga paket behöver installeras.
  (`tools/shot.py`)
- **Eget interaktionstest.** `tools/check.py` provar knappar, tangenter, loop,
  backning över ett helt varv och Esc på varje nivå, eftersom punkt 3 och 4 i
  kontrollistan annars bara går att göra för hand. (`tools/check.py`)

## Startsidan

- **Nivån läses även från `?niva=` på startsidan**, så att Esc och länken
  tillbaka (som skickar med nivån) visar rätt nivå även om localStorage
  saknas. (`index.html`)
- **Tangenterna Q/W/E visas också på själva nivåknapparna**, och F11 nämns i
  tangentraden. (`index.html`)

## Gemensam ram

- **Nivåmärket ligger på samma rad som länken tillbaka**, till höger.
  (alla animationer)
- **Animationen sparar vald nivå i localStorage när den öppnas med `?niva=`**,
  så att startsidan visar samma nivå efteråt. (alla animationer)
- **Knappar tappar fokus efter klick**, annars "klickar" mellanslag den senast
  klickade knappen samtidigt som det startar/pausar. (alla animationer)
- **Historiken för Föregående sparar upp till 5000 steg** (originalet: 200),
  så att man kan backa hela vägen till början även efter flera varv i
  autoläge. (alla animationer)

## Animation 1 – Nästa token

- **Staplarna syntes inte i originalet.** `span.f` var inline, så bredden
  ignorerades. Rättat (blockelement). (`01-nasta-token.html`)
- **Sannolikheterna räknas med softmax från logits på alla nivåer**, inte bara
  nivå 3. Logits valdes så att resultatet blir nästan samma tal som i
  originalet (42/23/11/9/6 % → 41/23/11/9/6 %). En källa till siffrorna, och
  topp 5 summerar till under 100 % på nivå 1–2 eftersom resten av vokabulären
  finns. (`01-nasta-token.html`)
- **"Övriga ~100 000 tokens"** modelleras som 99 995 tokens med samma typiska
  logit (−11,5 eller −11,9). Deras sammanlagda sannolikhet räknas i softmax.
  I logit-vyn visas bara talet för den raden, eftersom stapeln skulle hamna
  långt utanför skalan. (`01-nasta-token.html`)
- **Procenten på nivå 3 avrundas så att de summerar till exakt 100 %**
  (största-rest-metoden). (`01-nasta-token.html`)
- **Top-p-urvalet på nivå 3 räknas i koden** vid temperatur 0,8 och top-p 0,9
  (3–4 kandidater per runda). Det valda ordet är ändå alltid det troligaste,
  enligt SPEC; texten säger "Dragningen blev: …". (`01-nasta-token.html`)
- **Det valda ordet läggs till i textraden redan i sista steget** (blå ruta).
  I originalet syntes aldrig hela meningen "… spann nöjt", eftersom den
  nollställdes i samma steg som sista ordet lades till. (`01-nasta-token.html`)
- **Token-ID:n är fasta** i stället för slumpade (originalet slumpade ID för
  nya tokens). Samma visning varje gång, och backning blir exakt.
  (`01-nasta-token.html`)
- **En ensam punkt visas som ”.”** i staplarna, annars syns den knappt.
  (`01-nasta-token.html`)
- **Nivå 3 har en egen ingress** ("Generering är autoregressiv …") och små
  "vektorrutor" under varje token i steg 1. Mönstret är härlett ur ID:t och
  bara symboliskt. Nätverket är lite lägre på nivå 3 för att allt ska rymmas.
  (`01-nasta-token.html`)

## Animation 2 – Tokenisering

- **BPE kräver 11 sammanslagningar, inte max 6.** Från 14 tecken
  ("·vardagsrummet", mellanslaget räknas) till 3 tokens krävs 11
  sammanslagningar, eftersom varje sammanslagning bara minskar antalet bitar
  med ett i det här ordet. Jag visar de första 6 en i taget (ett steg var) och
  de återstående 5 i ett svep i steg 3, där de också visas i listan.
  Sammanslagningarna körs i koden, och koden kontrollerar att resultatet blir
  "·vard | ags | rummet". (`02-tokenisering.html`)
- **Mellanslaget är med i BPE-exemplet** (som "·"), så att resultatet stämmer
  med token " vard" i meningen. (`02-tokenisering.html`)
- **Den engelska meningen blir 7 tokens för 6 ord** (punkten är en egen token,
  precis som i den svenska meningen). Texten säger "varje ord blir en token,
  plus punkten", vilket är vad SPEC menar med "lika många tokens som ord".
  Räknarna räknas i koden. (`02-tokenisering.html`)
- **Steg 2 visar ord, steg 3 delar upp de långa orden.** I steg 2 sitter
  "vard", "ags" och "rummet" ihop i en ruta, så att steg 3 ("Långa ord blir
  ofta flera bitar") har något att visa. Räknaren "6 ord → 9 tokens" visas
  från steg 3. (`02-tokenisering.html`)
- **Nivå 3, steg 5:** en token i taget markeras, och en pil går från dess ID
  till raden i embedding-tabellen. Tabellen visar bara meningens ID:n med "⋮"
  emellan. Vektorerna är ett symboliskt mönster. Nivå 3 visar också "·" för
  mellanslag. (`02-tokenisering.html`)
- **Rubriker per nivå:** "Hur text blir tal" (1), "Tokenisering" (2),
  "Tokenisering med BPE" (3), eftersom SPEC inte anger rubriker och ordet
  "token" inte ska användas på nivå 1. (`02-tokenisering.html`)

## Animation 3 – Embeddings

- **Origo ligger nere till vänster, och grupperna ligger i olika riktningar
  från origo.** Cosinuslikhet mäter vinkel från origo, så koordinaterna är
  valda så att samma grupp har nästan samma riktning (katt–kattunge 98 %) och
  olika grupper olika riktning (katt–buss 33 %). Då stämmer "kort avstånd =
  hög likhet" både för ögat och för den uträknade siffran. Det lämnar lite
  tom yta nere till vänster. (`03-embeddings.html`)
- **Procenten och cosinusvärdena räknas i koden från 2D-koordinaterna.**
  Talen i vektorn för "katt" och i tabellen är påhittade (SPEC:s exempel), och
  talarmanualen säger det. (`03-embeddings.html`)
- **Fem färger:** fyra dämpade gruppfärger (tillåtet enligt CLAUDE.md, max
  fyra extra), plus grått för "fil". (`03-embeddings.html`)
- **Nivå 1 steg 4 drar en grön linje mellan valp och hund**, som visar att de
  hör ihop. (`03-embeddings.html`)
- **Nivå 3 följer SPEC:s egen steglista och visar inte valp.** Vektorn som
  talrad syns i tabellen, och likheten med formel och pilar från origo.
  Steg 5 är två steg (en mening var), så att publiken hinner se att "fil"
  flyttas åt två olika håll. Övriga ord tonas ner när "fil" visas.
  (`03-embeddings.html`)
- **Tabellen på nivå 3 använder ordet "katt" med ett eget påhittat ID
  (9218)**, så att det stämmer med ordet på kartan. "på" har samma ID som i
  animation 1 och 2. (`03-embeddings.html`)
- **Grupperna tonas in en i taget i steg 1**, både när sidan öppnas och när
  animationen börjar om. (`03-embeddings.html`)

## Animation 4 – Attention

- **Nivå 1–2 visar bara bågar till orden före "fil", inte till "fil"
  själv.** Vikterna (softmax av handvalda poäng) summerar till 100 % över
  dessa ord. Nivå 3 räknar med "fil" själv också (18 %), som riktig kausal
  attention, och talarmanualen på nivå 2 nämner förenklingen.
  (`04-attention.html`)
- **Orden efter "fil" tonas ner när bågarna visas**, så att det syns att
  modellen bara tittar bakåt. På nivå 3 blir de grå (maskerade) från steg 3.
  (`04-attention.html`)
- **Under meningen visas betydelsen** ("fil = filmjölk (mat)" / "fil = körfil
  (på vägen)") på nivå 1–2, och de starkaste bågarna och orden blir gröna
  (resultat). I mening 2 räknas "Bilen" och "bytte" båda som starkast
  (45 % / 55 %). (`04-attention.html`)
- **Huvudena på nivå 2 har egna handvalda poäng** (huvud 1: 12/88 %,
  huvud 2: 88/12 %), räknade med softmax. (`04-attention.html`)
- **Nivå 3 använder d = 4 och handvalda Q-, K- och V-vektorer för alla fem
  tokens.** Poäng, mask, softmax, utdata och hela matrisen räknas i koden.
  Q/K/V visas som små staplar under varje token. (`04-attention.html`)
- **Maskerade rutor är enfärgat grå** i stället för randiga, eftersom
  CLAUDE.md förbjuder gradienter. (`04-attention.html`)

## Animation 5 – Temperatur

- **Nivå 1 har fyra steg (0,2 / 0,7 / 1,5 / 2,0) med namnen Förutsägbar,
  Lagom, Kreativ och Vild**, eftersom SPEC ger fyra namn och "ett steg per
  läge". Nivå 2 har alla fem lägen. Nivå 3 har sju steg: T → 0 (greedy),
  de fem lägena och till sist T = 2,0 med top-p. (`05-temperatur.html`)
- **Slumpfröna är valda så att visningen blir representativ:** frö 176 för
  de fem fortsättningarna och frö 4 för de tio prickarna. Jag sökte bland
  fröna efter ett där låg temperatur ger "mattan" fem gånger och hög
  temperatur ger några udda ord. Dragningarna är äkta dragningar ur
  fördelningen, och samma slumptal används för alla temperaturer, så att
  det bara är fördelningen som ändras. (`05-temperatur.html`)
- **Dragningen går från minst trolig till mest trolig token** (inverterad
  fördelningsfunktion i den ordningen). Det är lika korrekt som den vanliga
  ordningen men gör att samma slumptal ger "mattan" vid låg temperatur och
  udda ord vid hög. (`05-temperatur.html`)
- **Fortsättningarna börjar alltid med det dragna ordet.** Koden tar först en
  text från SPEC:s lista för temperaturläget som börjar med ordet, sedan från
  de andra listorna, och annars ordet plus en kort fast avslutning (t.ex.
  "taket!"). (`05-temperatur.html`)
- **De nio kandidaterna har egna logits**, där de fem första är desamma som i
  animation 1 (runda 1). Fördelningen räknas bara över de nio.
  (`05-temperatur.html`)
- **De tio prickarna visas som gröna punkter på raden för det ord som
  drogs**, i stället för på en egen rad. (nivå 2–3, `05-temperatur.html`)
- **Reglaget är `input type=range` med egen stil** (stor lila tumme). Det
  fångar inte piltangenterna, så ← / → byter fortfarande steg. Att dra i
  reglaget eller kryssa i top-p ändrar det aktuella tillståndet, som också
  sparas i ögonblicksbilderna. (`05-temperatur.html`)
- **Reglaget glider mjukt mellan lägena** när man stegar (värdet uppdateras
  ruta för ruta med requestAnimationFrame; inga CSS-övergångar startas så).
  (`05-temperatur.html`)

## Animation 6 – Träning

- **Modellen har en delad del och en egen del per mening:** logits för en
  mening = b + h[mening]. De fem parametrarna i b är rattarna i bilden
  ("rattarna är gemensamma"), och varje mening har ändå egna logits. Med
  helt separata logits blir problemet konvext utan konflikt, och då
  överskjuter η = 2,0 aldrig, vilket SPEC kräver att det ska göra. Med den
  delade delen drar "mattan"-meningarna b mot "mattan", så att förlusten för
  "Vi satt i" skjuter upp till 4,08 vid η = 2,0. Varje steg följer SPEC
  exakt: softmax → L = −log p(facit) → ∂L/∂z = p − y → både b och h
  flyttas med η · (p − y). (`06-traning.html`)
- **Snabbspolningen kör verkligen upp till 10 000 träningssteg** (de tre
  meningarna i tur och ordning). Kurvan ritas från förlustvärden som sparas
  med logaritmiska mellanrum, med logaritmisk x-axel så att början syns.
  Räknaren följer samma skala. Det gäller på alla nivåer; nivå 1 visar inga
  siffror. (`06-traning.html`)
- **Kurvan visar förlusten för varje träningssteg** (den mening som tränades
  just då), därför är den hackig i början. (`06-traning.html`)
- **Förlusten räknas när facit visas (fas 3), och punkten läggs på kurvan
  när rattarna vrids (fas 4)**, eftersom det är där träningssteget tas.
  (`06-traning.html`)
- **Inlärningstakten (nivå 3) är tre knappar** som hastighetsknapparna. Ett
  nytt värde gäller från nästa uppdatering och behålls när animationen
  börjar om. (`06-traning.html`)
- **Ett litet symboliskt nät visas ovanför rattarna** ("Under nätverket:
  några rattar" i SPEC). Rattarnas vinkel är b-värdet. (`06-traning.html`)
- **Sista steget på nivå 2–3 heter "Och sedan?"**, och SPEC:s avslutande
  text visas i en blå ruta under bilden. (`06-traning.html`)

## Slutkontroll

- **Gjort:** `tools/shot.py alla` (skärmbilder i 1920×1080 och 2560×1440 för
  alla sju sidor och alla nivåer, vid start och mitt i) och
  `tools/check.py alla` (knappar, tangenter, loop, backning över ett varv, Esc).
  Inga konsolfel, ingen scroll. Jag har tittat på skärmbilderna. Utöver det
  har jag tagit bilder av fler steg per animation under arbetet.
- **Rättat i slutkontrollen:** en variabel i animation 4 hette `top`
  (krockar med `window.top`) och har bytt namn. Tidigare under arbetet:
  korsande bågar och en tabellrad i animation 4, tabellbredd och layout i
  animation 3, BPE-panelen i animation 2, nivå 3 i animation 1 som scrollade.
- **`tools/check.py` väntar extra när den kommer tillbaka till första steget**,
  eftersom reglaget i animation 5 glider dit under 0,8 s.

## Olöst

- Inget som hindrar användning. Två saker att känna till:
  - Talarmanualen ryms inte alltid utan scroll när den är öppen på nivå 3
    (CLAUDE.md undantar talarmanualen från kravet).
  - Testerna körs i Edge (Chromium). Firefox och Safari har inte provats.

## Nivå 4 – Fördjupning

- **En ny nivå räcker.** Alla sex fördjupningarna gäller samma idé som
  respektive animation, så de får plats i nivå 4 utan att bryta "en idé per
  animation". (SPEC.md, CLAUDE.md, alla filer)
- **Startsidan har fyra nivåknappar i en rad och tangenten R.** (`index.html`)

### Animation 1 – KV-cache och kontextfönster

- **Tio steg per varv:** prefill, sedan "ny token → välj" per runda, en
  jämförelse efter runda 2 och 3, och till sist "fönstret är fullt" när
  "nöjt" läggs till. Stegnumren i stegtexten följer SPEC:s numrering (1–5),
  så samma nummer kan återkomma. (`01-nasta-token.html`)
- **Räkneverket räknas i koden:** med cache 3 + 1 + 1 + 1 = 6, utan cache
  3 + 4 + 5 + 6 = 18. Staplarna har samma skala (största möjliga, 18).
  (`01-nasta-token.html`)
- **En vald token visas med "K V ?"** tills den har räknats genom lagren i
  nästa runda, så att det syns att dess K och V inte finns i cachen än.
  (`01-nasta-token.html`)
- **Nätet är lägre på nivå 4** så att allt ryms. (`01-nasta-token.html`)

### Animation 2 – BPE lärs från träningstext

- **Ordlistan är rum ×5, rummet ×5, vardag ×4, vardags ×2, vardagsrummet ×3,
  sovrummet ×2**, med 10 sammanslagningar. Jag tog bort SPEC:s exempelord
  "matta/mattan": de gav många lika vanliga par och lärde sig inte färdigt
  på 10 sammanslagningar. (`02-tokenisering.html`)
- **Testordet är "vardagsrum"** i stället för SPEC:s exempel
  "vardagsmattan". Med ordlistan ovan blir det vardag | s | rum, vilket visar
  att ett nytt ord byggs av inlärda bitar. "Vardagsmattan" skulle mest bli
  enskilda bokstäver. Uppdelningen räknas i koden. (`02-tokenisering.html`)
- **Vid lika antal väljs paret som kommer först i alfabetet** (jämförelse
  tecken för tecken), och det står i bilden när det händer. Det händer i
  sammanslagning 3 (e+t, m+e och rum+m har 10 var). (`02-tokenisering.html`)
- **Varje sammanslagning är ett eget steg**, så nivå 4 har 14 steg per varv.
  Tabellen visar räkningen som ledde till sammanslagningen.
  (`02-tokenisering.html`)

### Animation 3 – räkna med ord

- **Egen karta med origo i mitten**, så att cosinuslikheten (vinkel från
  origo) skiljer på personer och djur. Koordinaterna är handplockade, men
  justerade så att likheten inte blir exakt 1,000 (0,996 och 0,997), som
  skulle se påhittat ut. (`03-embeddings.html`)
- **Uträkningen ritas som skillnadspil i stället för två pilar** ("− man",
  "+ kvinna"). Uttrycket kung − man + kvinna är detsamma som
  kung + (kvinna − man). Skillnaden kvinna − man ritas streckad, och samma
  pil flyttas till kung. Med två pilar landar den första mitt bland
  personerna och ser ut att peka på ett ord. Uträkningen står också som
  siffror i panelen. (`03-embeddings.html`)
- **Steg 1 visar också likheten mellan riktningarna** kvinna − man och
  drottning − kung, uträknad. (`03-embeddings.html`)
- **Personer och djur har två av de dämpade gruppfärgerna** från nivå 1–3.
  (`03-embeddings.html`)

### Animation 4 – ett helt transformerblock

- **Två huvuden med d_k = 2 och handvalda Q, K och V för alla fem tokens.**
  Huvud 1 lägger mest vikt på "bytte" (64 %), huvud 2 på "Bilen" (68 %), som
  huvudena på nivå 2. Värmekartorna, utdata, W_O, residualkopplingarna och
  feed-forward räknas i koden. (`04-attention.html`)
- **W_O och x för "fil" är handvalda. Feed-forward-vikterna (4 → 8 → 4) är
  fasta påhittade tal från ett frö** (enkel linjär kongruensgenerator), och
  talarmanualen säger att värdena är handvalda. (`04-attention.html`)
- **Vektorerna visas som små staplar plus tal.** Det dolda lagret med 8 tal
  visas med en decimal för att få plats. (`04-attention.html`)
- **Sista steget visar sex rutor** (en markerad) som symbol för att blocket
  staplas många gånger. (`04-attention.html`)

### Animation 5 – top-k, top-p och entropi

- **Reglaget går från 0,1 till 3,0 på nivå 4**, så att det täcker hela
  entropikurvan. Stegen flyttar det till 0,5, 1,8, 3,0 och 0,8.
  (`05-temperatur.html`)
- **Entropikurvan ersätter de fem fortsättningarna på nivå 4**, och de tio
  prickarna ersätts av kolumnerna top-k och top-p. Båda kolumnerna visar
  omnormaliserade sannolikheter, uträknade. (`05-temperatur.html`)
- **Steg 4 ("kombinationen i praktiken") använder T = 0,8**, där top-p
  behåller fyra kandidater och top-k tre. (`05-temperatur.html`)

### Animation 6 – backpropagation, batch och optimerare

- **Nätet är 3 → 4 (tanh) → 5 med startvikter från ett fast frö** (enkel
  linjär kongruensgenerator, vikter i [−0,5; 0,5]). Framåt, δ-värden,
  gradienter, uppdatering och båda kurvorna räknas i koden.
  (`06-traning.html`)
- **Steg 1–4 följer ett exempel ("Katten satt på"), steg 5 uppdaterar med en
  batch av alla tre meningarna** (medelvärdet av gradienterna, SGD med
  η = 0,5). Linjernas tjocklek visar vikterna och ändras i steg 5.
  (`06-traning.html`)
- **Jämförelsen SGD mot Adam använder SGD med η = 0,1** (Adam α = 0,05),
  300 batchsteg var från samma start. Med η = 0,5 var kurvorna nästan
  identiska och visade ingen skillnad. Texten anger stegvärdena, så
  jämförelsen är ärlig om inställningarna. (`06-traning.html`)

## Animation 7 – Förträning

- **Plats 3–6 i meningen har samma logits som animation 1**, eftersom det är
  samma sammanhang ("Katten satt på" → mattan osv.). Plats 1–2 har egna
  påhittade logits. På plats 1 gissar modellen fel ("är" före "satt"), så
  att det syns att alla gissningar inte är rätt. Sannolikheter, förlust,
  medelvärde och perplexitet räknas i koden. (`07-fortraning.html`)
- **Layouten är tre rader:** datatratten, meningen med en ruta per plats,
  och en panel med siffror eller kurva. Datatratten och meningen syns på
  alla steg, och det som inte är aktuellt tonas ner. (`07-fortraning.html`)
- **Datamixen (nivå 2) är påhittad men rimlig**, och märkt "illustrativ".
  Skalsiffrorna (~10 biljoner tokens, veckor–månader, tusentals
  grafikkort) anges som storleksordningar. (`07-fortraning.html`)
- **Batchexemplet på nivå 3 (4 096 × 1 024 tokens per steg, 10 biljoner
  tokens) räknas i koden** och ger cirka 2,4 miljoner steg.
  (`07-fortraning.html`)
- **Chinchilla-konstanterna är kontrollerade mot källan:** E ≈ 1,69,
  A = 406,4, B = 410,7, α ≈ 0,34, β ≈ 0,28 (Hoffmann m.fl. 2022). Epoch AI:s
  omanalys (2024) visar att just den här anpassningen är skev. Det nämns i
  talarmanualen. (`07-fortraning.html`)
- **Steg 4 på nivå 4 avviker från SPEC:s formulering.** Formeln själv ger
  sitt optimum vid cirka 90 tokens per parameter för Chinchillas budget, inte
  20. Kurvan är dock så flack att 20 tokens per parameter ger nästan samma
  förlust (skillnad 0,007). Steget visar båda punkterna och säger det;
  stegtexten är "För en given budget finns en bästa fördelning – tumregeln
  är ~20 tokens per parameter". (`07-fortraning.html`, SPEC.md)
- **Exemplet i steg 5 (8 miljarder parametrar, 15 biljoner tokens) är
  illustrativt** och jämförs med 20 tokens per parameter vid samma budget.
  (`07-fortraning.html`)

## Animation 8 – Efterträning

- **Svaren och sannolikheterna för första ordet är illustrativa.** Den
  förtränade modellen svarar med fler frågor, efter finjustering kommer det
  korta svaret "Stockholm.", och efter återkopplingen ett helt svar. De tre
  fördelningarna räknas med softmax från påhittade logits (med övriga
  tokens). (`08-eftertraning.html`)
- **Jämförelsen gäller ett kort och ett helt svar** ("Stockholm." mot
  "Huvudstaden i Sverige är Stockholm. Det är också landets största stad."),
  så att återkopplingen ändrar något efter finjusteringen. Belöningspoängen
  (0,4 och 1,9) är påhittade; σ(r_B − r_A) och förlusten räknas.
  (`08-eftertraning.html`)
- **Säkerhetssteget på nivå 2 visar inga skadliga råd.** Före-kolumnen
  beskriver bara att modellen fortsätter texten. (`08-eftertraning.html`)
- **SFT-masken (nivå 3)** visar förlust bara på svarets tokens, med
  påhittade sannolikheter före SFT. Förlusten räknas. (`08-eftertraning.html`)
- **DPO (nivå 4)** använder handvalda log-sannolikheter och β = 0,1.
  Förlusten räknas före (0,693) och efter (0,594). (`08-eftertraning.html`)
- **Förstärkningen med facit (nivå 4) körs i koden:** fyra möjliga svar,
  8 försök per runda (mulberry32, frö 5), belöning 1/0, fördel = belöning −
  gruppens medel, och logits += 2,0 · medel(fördel · (y − p)). Tre rundor
  ger 2, 3 och 4 rätt, och p(408) går 26 → 37 → 53 → 69 %. Här är det rätta
  svaret grönt, inte det troligaste. (`08-eftertraning.html`)
- **Nivå 3, steg 5, nämner att modeller fortfarande kan hallucinera**, som
  en kort ärlig reservation. (`08-eftertraning.html`)

## Animation 0 – Inledning

- **Inledningen fick filnamnet `00-inledning.html`** och de andra filerna
  behöll sina nummer. Att byta nummer på befintliga filer skulle bryta länkar
  och göra historiken svårare att följa. Kartan i steg 5 visar i stället den
  logiska ordningen: 2 → 3 → 4 → 1 → 5 och 6 → 7 → 8. (`00-inledning.html`)
- **På startsidan ligger inledningen som ett brett grönt kort, "Börja här"**,
  ovanför de åtta korten, med tangenten 0. Grönt för att skilja det från
  animationerna. Rubrik, ingress och kort blev lite mindre för att allt
  fortfarande ska rymmas. (`index.html`)
- **Inga uträknade siffror i inledningen.** Storleksordningarna på nivå 4
  (miljarder–biljoner parametrar, 100 000+ tokens i kontextfönstret, över
  10 biljoner träningstokens) står som ungefärliga. (`00-inledning.html`)
- **Kedjan i steg 2 tänds ruta för ruta och svaret byggs ord för ord** med
  CSS-fördröjningar. Texten finns hela tiden i sidan, så ögonblicksbilder och
  backning påverkas inte. Varje ruta har en etikett med numret på den
  animation som förklarar den delen. (`00-inledning.html`)
- **Steg 4 har en fjärde ruta på nivå 3–4 ("Begränsat minne")**, för att få
  med kontextfönstret, som SPEC kräver. (`00-inledning.html`)
