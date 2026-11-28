# SPEC – LLM förklarad

Innehållet i varje animation, på tre nivåer. Ramen (knappar, tangenter,
stil, nivåval) står i `CLAUDE.md` och upprepas inte här.

**Nivåer:** 1 = Nybörjare · 2 = Viss kunskap · 3 = Kunnig

Genomgående exempel där det går: meningen **"Katten satt på …"**, så att
publiken känner igen den mellan animationerna.

---

## Startsida – `index.html`

Utgå från nuvarande `index.html` och lägg till nivåval.

- **Rubrik:** "Hur fungerar en språkmodell?"
- **Ingress:** "Sex korta animationer som förklarar, en sak i taget, vad som
  händer när en AI som ChatGPT eller Claude skriver text."
- **Nivåval** mellan ingressen och korten: rubriken "Välj nivå" och tre stora
  knappar bredvid varandra, var och en med namn och en kort rad:
  - **Nybörjare** – "Inga förkunskaper. Vardagliga ord, inga fackuttryck."
  - **Viss kunskap** – "Har använt ChatGPT eller Claude. Några fackord förklaras."
  - **Kunnig** – "Vet en del om AI. Visar mekanismen och siffrorna."
  - Vald knapp markeras tydligt (lila ram och ljuslila bakgrund).
    Förvald: senast valda (localStorage), annars Nybörjare.
- **Sex kort** som i dag, alla länkade (alla animationer finns nu). Länkarna
  får `?niva=<vald nivå>` och uppdateras direkt när nivån byts.
- Kortens beskrivning är densamma för alla nivåer (den beskriver ämnet).
- **Tangenter:** 1–6 öppnar animation. Q / W / E väljer nivå 1 / 2 / 3.
  Visa i tangentraden.

---

## 1. Nästa token – `01-nasta-token.html`

**Idé:** Modellen skriver genom att gissa en bit i taget och upprepa.

**Bild (alla nivåer):** som i dag – textraden överst, nätverket i mitten,
staplar med sannolikheter längst ner. Fyra rundor som bygger "Katten satt på
mattan och spann nöjt", sedan börjar den om.

### Nivå 1 – Nybörjare
- Kalla bitarna **ord**, inte tokens. Visa inga ID-nummer.
- Rubrik: "Hur en AI skriver text". Ingress: "Den gissar ett ord i taget,
  om och om igen."
- Etikett för nätverket: "Modellen räknar" (inte "hjärna" – för mänskligt).
- Steg:
  1. "Modellen läser texten hittills"
  2. "Modellen räknar på vad som brukar komma härnäst"
  3. "Den får fram hur troligt varje ord är"
  4. "Det troligaste ordet läggs till, och allt börjar om"
- Staplarna visar procent.
- **Talarmanual:** Modellen skriver inte hela meningar på en gång, den
  gissar bara nästa ord, gång på gång. Den har lärt sig vad som brukar
  följa av att läsa enorma mängder text. Förenkling: egentligen är det
  inte hela ord utan ordbitar, och den väljer inte alltid det troligaste.

### Nivå 2 – Viss kunskap
- Som nuvarande version: tokens med ID-nummer, "Modellens lager",
  sannolikhetsstaplar.
- Tillägg: en liten text under staplarna i steg 4: "Oftast väljs en av de
  troligaste – inte alltid den allra troligaste." Ingen slump i själva
  animationen; det troligaste väljs fortfarande, så meningen blir densamma.
- Steg: som nuvarande fyra steg (med texten utan ordet attention).
- **Talarmanual:** Texten delas i tokens som blir tal, talen räknas genom
  modellens lager, och ut kommer en sannolikhet för varje möjlig nästa
  token. En väljs, läggs till och allt börjar om. Förenklingar: nätverket
  är symboliskt (riktiga modeller har tiotals lager och miljarder
  parametrar), och token-ID:n är påhittade.

### Nivå 3 – Kunnig
- Tokens med ID. Nätverket märks "Transformerblock × N" (t.ex. 6 cirkelrader
  som symbol, text "i verkligheten 30–100+ block").
- Staplarna visas i två steg: först **logits** (råa poäng, kan vara
  negativa – visa siffran), sedan **sannolikheter efter softmax**.
  Sannolikheterna ska räknas ut i koden med softmax från logits, inklusive
  en post "övriga ~100 000 tokens" så att summan blir 100 %.
- I sista steget visas valt sätt att välja: "Sampling: temperatur 0,8,
  top-p 0,9" och vilka kandidater som var med i urvalet (tona ner de
  andra). Det valda ordet är fortfarande det troligaste i alla rundor.
- Steg:
  1. "Text → tokens → ID → embedding-vektorer"
  2. "Vektorerna passerar transformerblocken (attention + feed-forward)"
  3. "Sista lagret ger en logit per token i vokabulären"
  4. "Softmax gör logits till sannolikheter"
  5. "En token samplas, läggs till kontexten – och allt körs igen"
- **Talarmanual:** Visa att generering är autoregressiv: en framåtpassning
  per token, där hela kontexten (med cache) går in och en fördelning över
  vokabulären kommer ut. Logits blir sannolikheter via softmax, och
  sampling-inställningarna styr vilken token som väljs. Förenkling: bara
  fem kandidater visas, och KV-cache och batchning nämns inte.

---

## 2. Tokenisering – `02-tokenisering.html`

**Idé:** Text delas upp i bitar (tokens), och varje bit blir ett tal.

**Bild (alla nivåer):** En mening i stort typsnitt överst. Den delas upp i
färgade rutor (växla mellan två–tre dämpade bakgrundsfärger så att gränserna
syns). Under rutorna visas talen. Längst ner: det enda modellen "ser" – en
rad med bara tal.

**Exempelmening:** "Katten satt på mattan i vardagsrummet." Uppdelningen är
illustrativ men rimlig: vanliga korta ord är en token, "vardagsrummet" blir
flera, t.ex. "vard" + "ags" + "rummet", punkten är en egen token.
Mellanslag hör till ordet efter (" satt").

### Nivå 1 – Nybörjare
- Steg:
  1. "Här är en mening"
  2. "Meningen delas upp i små bitar"
  3. "Långa ord blir ofta flera bitar"
  4. "Varje bit får ett nummer"
  5. "Modellen ser bara numren, aldrig bokstäverna"
- Mellanslag visas inte särskilt. Ordet "token" används inte; säg "bit".
- **Talarmanual:** Datorn kan bara räkna med tal, så texten måste göras om
  till tal först. Det görs genom att dela upp den i bitar som var och en
  har ett nummer i en stor ordlista. Förenkling: uppdelningen här är ett
  exempel – varje modell delar upp texten lite olika.

### Nivå 2 – Viss kunskap
- Ordet **token** införs i steg 2 ("bitarna kallas tokens").
- Mellanslag syns som en liten punkt (·) i början av rutan.
- Räknare i hörnet: "6 ord → 9 tokens" (räknas i koden).
- Steg 5 lägger till en andra, kort engelsk mening, "The cat sat on the
  mat.", för jämförelse: den blir lika många tokens som ord. Text:
  "Engelska blir ofta färre tokens per ord än svenska – modellerna har sett
  mest engelska."
- **Talarmanual:** Tokens är de bitar modellen faktiskt arbetar med,
  ungefär som stavelser men valda efter hur vanliga de är. Vanliga ord blir
  en token, ovanliga och långa sammansatta ord blir flera. Det är därför
  priser och gränser för AI anges i tokens, inte ord. Förenkling:
  uppdelningen och numren är illustrativa.

### Nivå 3 – Kunnig
- Visa **BPE** (byte pair encoding) i miniatyr på ordet "vardagsrummet":
  börja med enskilda tecken, slå ihop det vanligaste paret steg för steg
  (en sammanslagningslista visas bredvid, t.ex. "r+u → ru",
  "ru+m → rum" …) tills uppdelningen ovan nås. Max 6 sammanslagningar.
- Därefter: hela meningen med token-ID:n, och att ID:t är ett radnummer i
  en embedding-tabell (pil till en tabell med rader, visa "vokabulär
  ≈ 100 000–200 000 tokens").
- Steg:
  1. "Utgångsläge: tecken (egentligen bytes)"
  2. "BPE slår ihop det vanligaste paret – om och om igen"
  3. "Resultatet: en fast vokabulär av delord"
  4. "Varje token har ett ID"
  5. "ID:t pekar ut en rad i embedding-tabellen"
- **Talarmanual:** BPE lär sig en vokabulär genom att upprepade gånger slå
  ihop de vanligaste teckenparen i träningsdatan. Vid användning tillämpas
  samma sammanslagningar, och varje token blir ett index. Förenkling:
  sammanslagningarna är handplockade för exemplet, inte från en riktig
  tokenizer.

---

## 3. Embeddings – `03-embeddings.html`

**Idé:** Varje ord blir en punkt i ett rum, och ord med liknande betydelse
hamnar nära varandra.

**Bild (alla nivåer):** Ett tvådimensionellt diagram (SVG) med ord som
punkter med etikett. Fyra grupper med var sin dämpad färg:
- Djur: katt, hund, valp, kattunge, häst
- Mat: smörgås, ost, mjölk, äpple
- Fordon: bil, buss, cykel, tåg
- Möbler: matta, soffa, stol, bord

Koordinater handplockas så att grupperna är tydliga men inte perfekta
cirklar.

### Nivå 1 – Nybörjare
- Steg:
  1. "Varje ord får en plats på en karta" (punkterna dyker upp en grupp i
     taget)
  2. "Ord som betyder liknande saker hamnar nära varandra" (grupperna
     ringas in svagt)
  3. "Ett nytt ord: valp" (ny punkt flyger in och landar vid hund)
  4. "Så vet modellen att valp och hund hör ihop – utan att någon har sagt
     det"
- Inga axlar, inga siffror.
- **Talarmanual:** Modellen gör om varje ord till en plats, och under
  träningen har ord som används på liknande sätt hamnat nära varandra.
  Det är så den "förstår" att hund och valp är besläktade. Förenkling:
  kartan har egentligen tusentals riktningar, inte två.

### Nivå 2 – Viss kunskap
- Som nivå 1, plus:
  - Klicka/steg: visa att "katt" egentligen är en lista med tal, t.ex.
    `[0,21 −0,53 0,88 0,07 −0,34 0,61 … ]` (8 tal och "…").
  - Avstånd: linjer mellan katt–kattunge (kort) och katt–buss (lång), med
    likhet i procent (cosinuslikhet ×100, **räknad i koden** från
    koordinaterna).
- Steg: 1–2 som nivå 1, sedan
  3. "Egentligen är varje ord en lång lista med tal – en vektor"
  4. "Kort avstånd = hög likhet" (de två linjerna)
  5. "Nytt ord: valp – landar bland djuren"
- **Talarmanual:** En embedding är en lista med tal som beskriver ett ords
  betydelse. Modellen lär sig själv vad talen ska vara, och liknande ord får
  liknande listor. Förenkling: vi visar två dimensioner av flera tusen, så
  avstånden på kartan är ungefärliga.

### Nivå 3 – Kunnig
- Som nivå 2, plus:
  - Embedding-tabellen: token-ID → rad → vektor (anknyt till animation 2).
  - Cosinuslikhet med formel: cos θ = (a·b) / (|a||b|), med värden räknade
    i koden.
  - **Kontext:** ordet "fil" visas mitt emellan mat och fordon (statisk
    embedding). Två meningar visas: "Jag åt fil till frukost" och "Bilen
    bytte fil". Punkten för "fil" flyttas mot mat respektive fordon och en
    text förklarar: "Efter transformerlagren beror vektorn på
    sammanhanget." (Kopplar till animation 4.)
- Steg:
  1. "Token-ID slår upp en rad i embedding-tabellen"
  2. "Vektorerna bildar ett rum (här projicerat till 2D)"
  3. "Likhet mäts med cosinuslikhet"
  4. "Startvektorn för 'fil' är tvetydig"
  5. "Sammanhanget flyttar vektorn – kontextuella embeddings"
- **Talarmanual:** Startvektorerna kommer från en inlärd tabell, och i
  modellens rum motsvarar riktningar betydelseskillnader. Genom lagren
  blandas information från omgivande tokens in, så samma ord får olika
  vektorer i olika sammanhang. Förenkling: 2D-projektionen och positionerna
  är handgjorda för pedagogikens skull.

---

## 4. Attention – `04-attention.html`

**Idé:** För att förstå ett ord tittar modellen på de andra orden i texten
och väger in de viktigaste.

**Bild (alla nivåer):** En mening i stora rutor på en rad. Från ett utvalt
ord går bågar till tidigare ord; bågens tjocklek visar hur mycket modellen
"tittar på" ordet. Två meningar körs efter varandra med samma tvetydiga ord:
- "Jag åt fil och flingor till frukost"
- "Bilen bytte fil på motorvägen"

Ordet "fil" är det utvalda. I mening 1 går den tjockaste bågen till "åt",
i mening 2 till "Bilen" och "bytte".

Viktigt (ärlighet): en språkmodell tittar bara **bakåt**. Bågar går bara
till ord före "fil". I mening 1 är därför "åt" det starkaste stödet;
ordet "flingor" kommer efter och används inte för "fil".

### Nivå 1 – Nybörjare
- Steg:
  1. "Ordet 'fil' kan betyda olika saker"
  2. "Modellen tittar på orden innan för att förstå" (bågar ritas)
  3. "'åt' visar att det handlar om mat" (tjockaste bågen markeras)
  4. Mening 2 visas: "Samma ord i en annan mening"
  5. "Nu tittar modellen mest på 'Bilen' och 'bytte' – det är en körfil"
- Bara tjocklek, inga siffror.
- **Talarmanual:** Samma ord kan betyda olika saker, och modellen avgör
  betydelsen genom att titta på de andra orden. Det här kallas attention –
  uppmärksamhet. Förenkling: modellen gör detta för varje ord samtidigt,
  och på många sätt parallellt.

### Nivå 2 – Viss kunskap
- Som nivå 1, plus procent på bågarna (summerar till 100 % för det utvalda
  ordet, räknat med softmax i koden från handvalda poäng).
- Ordet **attention** används från steg 2.
- Extra steg: "Modellen har många 'huvuden' som tittar efter olika saker" –
  visa två huvuden sida vid sida för mening 2: ett som tittar på "bytte"
  (vad som händer), ett som tittar på "Bilen" (vem).
- **Talarmanual:** Attention gör att varje token kan hämta information från
  tidigare tokens, med vikter som summerar till 100 %. Olika
  attention-huvuden specialiserar sig på olika sorters samband. Förenkling:
  vikterna är handvalda, och riktiga modeller har tiotals huvuden i varje
  lager.

### Nivå 3 – Kunnig
- Visa mekanismen för mening 2:
  - Varje token får tre vektorer: **Q** (fråga), **K** (nyckel), **V**
    (värde) – visas som små staplar.
  - Poäng = Q("fil") · K(varje tidigare token) / √d.
  - Softmax → vikter (räknas i koden från poängen).
  - Utdata = viktad summa av V.
- **Värmekarta** (matris tokens × tokens) med kausal mask (övre triangeln
  grå/tom) för hela mening 2.
- Steg:
  1. "Varje token projiceras till Q, K och V"
  2. "Poäng: Q · K / √d mot varje tidigare token"
  3. "Kausal mask: framtida tokens får inte ses"
  4. "Softmax ger attention-vikter"
  5. "Ny representation = viktad summa av V"
  6. "Hela matrisen – för alla tokens på en gång"
- **Talarmanual:** Skalad dot-product attention: frågan från en token
  jämförs med nycklarna från tidigare tokens, och softmax ger vikter för att
  blanda värdena. Den kausala masken gör att modellen bara kan se bakåt,
  vilket krävs för att gissa nästa token. Förenkling: små vektorer med
  handvalda värden, ett enda huvud, och inga positionskodningar visas.

---

## 5. Temperatur – `05-temperatur.html`

**Idé:** Ett reglage styr hur djärvt modellen väljer ord – från förutsägbart
till kreativt och till slut kaotiskt.

**Bild (alla nivåer):** Prompten "Katten satt på" överst. Under den
staplarna för nästa token (samma kandidater som i animation 1 plus några
udda: "månen", "tangentbordet", "en", "Paris"). Ett stort **reglage** för
temperatur. Till höger: en lista där fem påhittade fortsättningar "skrivs"
för vald temperatur.

**Måste räknas i koden:** sannolikheterna = softmax(logits / T) från fasta
logits. Dragningarna (vilket ord som väljs) görs med en **fast slumpfrö**
(egen enkel PRNG, t.ex. mulberry32) så att samma körning ser likadan ut
varje gång man visar den.

Reglaget går att dra med musen när som helst. Stegen flyttar reglaget
automatiskt mellan lägena: 0,2 → 0,7 → 1,0 → 1,5 → 2,0.

**Exempelfortsättningar** (fem per läge, skrivs upp en i taget):
- Låg: "mattan." ×5 (identiska)
- Mellan: "mattan.", "soffan.", "mattan och sov.", "golvet.", "mattan."
- Hög: "soffan och tittade ut.", "taket!", "mattan.", "en gammal stol.",
  "bordet och väntade."
- Mycket hög: "månen och spelade fiol.", "tangentbordet hela natten.",
  "Paris och åt ost.", "mattan.", "en stjärna som surrade."

Ordet som visas som första ord i fortsättningen ska vara det som faktiskt
drogs ur fördelningen för det läget (justera listorna i koden så att det
stämmer med dragningarna).

### Nivå 1 – Nybörjare
- Reglaget märks "Förutsägbar ← → Kreativ" utan siffror. Lägen:
  "Förutsägbar", "Lagom", "Kreativ", "Vild".
- Staplarna visas utan procent.
- Steg: ett per läge, med text som "Förutsägbar: samma svar varje gång",
  "Vild: nu blir det konstigt".
- **Talarmanual:** Modellen väljer inte alltid det troligaste ordet. Med
  ett reglage kan man bestämma hur mycket den ska våga chansa – lågt ger
  säkra och tråkiga svar, högt ger överraskande och till slut nonsens.
  Förenkling: reglaget heter temperatur och det finns fler inställningar
  som påverkar valet.

### Nivå 2 – Viss kunskap
- Reglaget visar siffran (0,2–2,0) och heter **Temperatur**.
- Staplarna visar procent och ändras mjukt när reglaget flyttas.
- Under staplarna: "Dragning" – tio små prickar som visar vilka ord som
  drogs tio gånger vid den temperaturen.
- **Talarmanual:** Temperaturen plattar till eller skärper
  sannolikhetsfördelningen innan ett ord dras. Låg temperatur gör att det
  troligaste nästan alltid vinner, hög temperatur ger ovanliga ord en
  chans. Förenkling: tjänster som ChatGPT använder också andra
  inställningar, t.ex. top-p.

### Nivå 3 – Kunnig
- Som nivå 2, plus:
  - Formeln: pᵢ = exp(zᵢ / T) / Σⱼ exp(zⱼ / T), med tabell över logits zᵢ
    och pᵢ för aktuell T.
  - Läget **T → 0** visas som "greedy" (argmax).
  - En kryssruta/steg för **top-p = 0,9**: kandidaterna utanför kärnan tonas
    ner och fördelningen normaliseras om (räknat i koden).
  - Entropin för fördelningen visas som ett tal (bitar), räknad i koden.
- **Talarmanual:** Att dividera logits med T före softmax skalar
  fördelningens skärpa – entropin ökar med T. Top-p skär bort svansen så
  att hög temperatur inte ger rent nonsens. Förenkling: verkliga
  vokabulärer har ~100 000 tokens, här visas nio.

---

## 6. Träning – `06-traning.html`

**Idé:** Modellen lär sig genom att gissa nästa ord, jämföra med facit,
justera sig lite och upprepa – väldigt många gånger.

**Bild (alla nivåer):** Vänster: ett träningsexempel ("Katten satt på ___",
facit "mattan"). Mitten: modellens gissning som staplar (samma kandidater
som i animation 1). Höger: en kurva över "hur fel" över tid. Under
nätverket: några "rattar" (små reglage) som vrids lite vid varje justering.

**Måste räknas i koden:** en riktig liten modell. Logits för de fem
kandidaterna är parametrar. Varje träningssteg: softmax → förlust
= −log(p(facit)) → gradient (p − onehot) → logits −= inlärningstakt ×
gradient. Kurvan ritas från de faktiska förlustvärdena. Börja med nästan
jämn fördelning där "mattan" har lågt värde.

Använd tre olika träningsmeningar i tur och ordning, så att det inte bara
blir ett exempel:
- "Katten satt på ___" → mattan
- "Hunden låg på ___" → mattan
- "Vi satt i ___" → soffan

(Varje mening har egna logits, men rattarna/kurvan är gemensamma i bilden.)

### Nivå 1 – Nybörjare
- Steg (en runda):
  1. "Modellen får en mening där sista ordet saknas"
  2. "Den gissar" (staplar)
  3. "Facit visas: mattan" (rätt stapel markeras)
  4. "Den hade fel – rattarna vrids lite" (rattarna rör sig)
  5. "Nästa gång gissar den lite bättre"
- Efter tre rundor: snabbspolning – "…och så miljarder gånger" – kurvan
  sjunker och staplarna blir tydliga.
- Kurvan märks "Hur fel" utan siffror.
- **Talarmanual:** Modellen lär sig inte av regler utan genom att gissa
  och rättas, om och om igen, på enorma mängder text. Varje gång justeras
  den en liten bit åt rätt håll. Förenkling: en riktig modell har miljarder
  rattar och tränas på biljoner ord.

### Nivå 2 – Viss kunskap
- Som nivå 1, plus:
  - Kurvan heter **förlust** (loss) och visar siffror.
  - Rattarna heter **vikter** (parametrar).
  - Räknare: "Träningssteg: 1, 2, 3 … 10 000" under snabbspolningen.
- Avslutande text (sista steget): "Sedan finjusteras modellen med
  exempel på bra svar och med mänsklig återkoppling."
- **Talarmanual:** Förlusten mäter hur fel gissningen var, och vikterna
  justeras så att förlusten minskar. Det upprepas över enorma mängder text
  tills modellen gissar bra. Förenkling: efter grundträningen kommer
  ytterligare steg (finjustering, mänsklig återkoppling) som formar hur den
  svarar.

### Nivå 3 – Kunnig
- Som nivå 2, plus:
  - Formel: L = −log p(facit). Visa värdet för varje steg.
  - Gradienten ∂L/∂z = p − y visas som små staplar (positiva/negativa)
    bredvid sannolikheterna.
  - Uppdatering: z ← z − η · ∂L/∂z, med η (inlärningstakt) som ett reglage
    (0,1 / 0,5 / 2,0) – vid 2,0 syns att det svänger/överskjuter.
  - Text i sista steget: "Förträning (nästa-token-prediktion) →
    finjustering (SFT) → förstärkningsinlärning från återkoppling."
- **Talarmanual:** Korsentropiförlust på nästa token, gradienten
  backpropageras och vikterna uppdateras med gradientnedstigning. För hög
  inlärningstakt ger instabil träning. Förenkling: här uppdateras logits
  direkt i stället för vikter i ett djupt nät, utan batchar och optimerare
  som Adam.

---

## Ordlista per nivå (så att orden används konsekvent)

| Begrepp | Nivå 1 | Nivå 2 | Nivå 3 |
|---|---|---|---|
| token | bit / ord | token | token |
| embedding | plats på en karta | vektor (lista med tal) | embedding-vektor |
| attention | "tittar på" | attention | attention, Q/K/V |
| temperatur | reglage (förutsägbar–kreativ) | temperatur | temperatur T |
| vikter | rattar | vikter / parametrar | parametrar, gradient |
| förlust | hur fel | förlust (loss) | korsentropi L |
