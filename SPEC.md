# SPEC – LLM förklarad

Innehållet i varje animation, på fyra nivåer. Ramen (knappar, tangenter,
stil, nivåval) står i `CLAUDE.md` och upprepas inte här.

**Nivåer:** 1 = Nybörjare · 2 = Viss kunskap · 3 = Kunnig · 4 = Fördjupning

Nivå 4 bygger på nivå 3 och går ett steg djupare in i **samma idé**: hur det
görs i praktiken och vad som händer under huven. Allt som ser uträknat ut ska
räknas i koden, precis som på nivå 3. Nivå 4 får ha fler steg än de andra
nivåerna, men varje bild ska fortfarande rymmas utan scroll.

Genomgående exempel där det går: meningen **"Katten satt på …"**, så att
publiken känner igen den mellan animationerna.

---

## Startsida – `index.html`

Utgå från nuvarande `index.html` och lägg till nivåval.

- **Rubrik:** "Hur fungerar en språkmodell?"
- **Ingress:** "Åtta korta animationer som förklarar, en sak i taget, vad som
  händer när en AI som ChatGPT eller Claude skriver text."
- **Nivåval** mellan ingressen och korten: rubriken "Välj nivå" och fyra stora
  knappar bredvid varandra, var och en med namn och en kort rad:
  - **Nybörjare** – "Inga förkunskaper. Vardagliga ord, inga fackuttryck."
  - **Viss kunskap** – "Har använt ChatGPT eller Claude. Några fackord förklaras."
  - **Kunnig** – "Vet en del om AI. Visar mekanismen och siffrorna."
  - **Fördjupning** – "Vill se under huven. Hur det görs i praktiken."
  - Vald knapp markeras tydligt (lila ram och ljuslila bakgrund).
    Förvald: senast valda (localStorage), annars Nybörjare.
- **Ett brett kort överst, "Börja här"**, som leder till inledningen
  (animation 0), ovanför de åtta korten.
- **Åtta kort**, alla länkade, i fyra kolumner (två rader) så att allt ryms.
  Länkarna får `?niva=<vald nivå>` och uppdateras direkt när nivån byts.
  - 7. **Förträning** – "Hur modellen lär sig språk genom att läsa enorma
    mängder text."
  - 8. **Efterträning** – "Hur en textgissare blir en hjälpsam assistent."
- Kortens beskrivning är densamma för alla nivåer (den beskriver ämnet).
- **Tangenter:** 0 öppnar inledningen, 1–8 öppnar animation. Q / W / E / R väljer nivå 1 / 2 / 3 / 4.
  Visa i tangentraden.

---

## 0. Inledning – `00-inledning.html`

**Idé:** En språkmodell är ett program som har lärt sig hur text brukar
fortsätta, och som skriver genom att gissa nästa bit – om och om igen.

**Bild (alla nivåer):** Överst en chatt: frågan "Vad är huvudstaden i
Sverige?" och svaret "Huvudstaden i Sverige är Stockholm." I mitten en
kedja av rutor som visar vad som händer under ytan, med en pil tillbaka
("om och om igen"); varje ruta har en liten etikett med numret på den
animation som förklarar den delen. Underst en panel som byts per steg.

**Inga uträknade siffror.** Storleksordningar (nivå 4) märks som ungefärliga.

**Steg (alla nivåer, texten anpassas efter nivå):**
1. "Du skriver – modellen svarar" (chatten)
2. "Under ytan: texten blir tal, talen räknas, ut kommer nästa ord – om och
   om igen" (kedjan tänds ruta för ruta, svaret byggs ord för ord)
3. "Kunskapen kommer från träning på enorma mängder text" (förträning →
   efterträning, med hänvisning till animation 6–8)
4. "Vad en språkmodell inte är" (tre rutor: ingen databas, ingen människa,
   inte alltid rätt – den kan låta säker men ha fel)
5. "Karta över serien" (de åtta animationerna i logisk ordning, klickbara:
   Så skriver modellen: 2 → 3 → 4 → 1 → 5. Så lär den sig: 6 → 7 → 8)

### Nivå 1 – Nybörjare
- Kedjan: "Din text → Bitar som blir tal → Modellen räknar → Nästa ord".
- Inga fackord. "Ord" i stället för "token".
- **Talarmanual:** En språkmodell är ett program som har läst enormt mycket
  text och lärt sig hur text brukar fortsätta. Den svarar genom att gissa
  ett ord i taget. Förenkling: varje del förklaras i en egen animation – här
  ser vi bara helheten.

### Nivå 2 – Viss kunskap
- Kedjan: "Text → Tokens → Modellens lager → Sannolikheter → Nästa token".
- Orden **token**, **modell** och **träning**.
- **Talarmanual:** Texten delas i tokens som blir tal, modellen räknar fram
  en sannolikhet för varje möjlig nästa token, och en väljs – om och om igen.
  Kunskapen kommer från förträning på stora mängder text och efterträning
  till assistent. Förenkling: detaljerna kommer i animation 1–8.

### Nivå 3 – Kunnig
- Kedjan: "Text → Tokens → Embeddings → Transformerblock × N → Softmax →
  Nästa token".
- Begreppen **transformer**, **parametrar** och **kontextfönster** (steg 4:
  "ser bara en begränsad mängd text åt gången").
- **Talarmanual:** En LLM är en transformer som autoregressivt förutsäger
  nästa token; parametrarna (vikterna) är inlärda genom gradientnedstigning
  på nästa-token-målet. Den har ingen separat kunskapsdatabas – kunskapen
  finns utsmetad i vikterna. Förenkling: varje steg i kedjan har sin egen
  animation.

### Nivå 4 – Fördjupning
- Som nivå 3, plus storleksordningar (märkta "ungefär"): miljarder till
  biljoner parametrar, kontextfönster på 100 000 tokens eller mer, och
  förträning på över 10 biljoner tokens.
- Steg 2 visar uppbyggnaden: embedding-tabell → transformerblock × N
  (attention + feed-forward, med KV-cache vid generering) → utdatalager →
  softmax.
- Steg 5: kartan anger vad nivå 4 fördjupar i varje animation.
- **Talarmanual:** Under huven är det samma enkla slinga – en framåtpassning
  per token – men i enorm skala, och med optimeringar som KV-cache. Skalan
  förklarar både förmågan och kostnaden. Förenkling: siffrorna är
  storleksordningar och varierar mycket mellan modeller.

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

### Nivå 4 – Fördjupning: KV-cache och kontextfönster
- Samma fyra rundor som bygger "Katten satt på mattan och spann nöjt".
- Under varje token i textraden: en liten ruta "K V" som visar att tokenens
  nycklar och värden ligger i **cachen**. Nya rutor tänds när de räknas,
  gamla är gråa ("från cachen").
- **Räkneverk** (räknas i koden): "Tokens som räknats genom lagren: med cache
  N · utan cache M". Utan cache räknas hela texten om varje runda
  (3 + 4 + 5 + 6 …), med cache bara prompten en gång och sedan en token per
  runda (3 + 1 + 1 + 1 …).
- **Kontextfönster** på 6 tokens (illustrativt), visat som en ram runt
  textraden. När sista ordet läggs till blir texten 7 tokens, och "Katten"
  hamnar utanför ramen och tonas bort ("ser modellen inte längre").
- Fördelning och val visas kort som på nivå 3 (softmax, det troligaste
  väljs), utan logit-steget.
- Steg (per runda; steg 1 bara i första rundan, steg 5 bara när fönstret
  blir fullt):
  1. "Prefill: prompten körs en gång – K och V sparas i cachen"
  2. "Ny token: bara den räknas genom lagren, resten hämtas ur cachen"
  3. "Fördelning över nästa token, en väljs"
  4. "Med cache växer arbetet med en token per runda – utan cache med hela texten"
  5. "Kontextfönstret är fullt: den äldsta token faller ur"
- **Talarmanual:** Vid generering sparas nycklar och värden (K och V) för
  alla tidigare tokens, så att varje ny token bara kräver en liten
  beräkning. Kostnaden flyttas från räknekraft till minne, och
  kontextfönstret sätter gränsen för hur mycket text modellen kan se.
  Förenkling: fönstret är 6 tokens här (i verkligheten 100 000 eller mer), och
  cachen finns egentligen per lager och huvud.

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

### Nivå 4 – Fördjupning: BPE lärs från träningstext
- I stället för handplockade sammanslagningar lärs de **på riktigt** från en
  liten träningstext: en ordlista med antal, t.ex. "rum ×6, rummet ×4,
  vardag ×3, vardags ×2, vardagsrummet ×2, matta ×3, mattan ×4,
  sovrummet ×2" (justeras så att resultatet blir rimligt).
- Vänster: orden uppdelade i tecken (med antal). Mitten: tabell över de
  vanligaste paren och hur många gånger de förekommer (**räknas i koden**).
  Höger: sammanslagningslistan som växer.
- Varje steg: räkna alla par, slå ihop det vanligaste (vid lika: det som
  kommer först i alfabetet), uppdatera orden. 8–10 sammanslagningar.
- Sist: de inlärda sammanslagningarna tillämpas på ett ord som inte fanns
  i träningstexten, t.ex. "vardagsmattan", och uppdelningen visas – det koden
  faktiskt ger, inte en förutbestämd uppdelning.
- Steg:
  1. "Träningstexten delas i tecken"
  2. "Räkna hur ofta varje par förekommer"
  3. "Slå ihop det vanligaste paret" (upprepas, ett steg per sammanslagning)
  4. "Vokabulären är klar: tecken + inlärda delord"
  5. "Ett nytt ord delas upp med samma regler"
- **Talarmanual:** BPE lär sig vokabulären genom att räkna teckenpar i
  träningsdatan och slå ihop det vanligaste, om och om igen. Vanliga delord
  blir egna tokens, och nya ord kan alltid delas upp i kända bitar.
  Förenkling: en riktig tokenizer tränas på miljarder ord, arbetar på bytes
  och gör tiotusentals sammanslagningar.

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

### Nivå 4 – Fördjupning: riktningar betyder något
- Egen karta med orden **man, kvinna, kung, drottning, pojke, flicka** och
  **hund, valp, katt, kattunge** (koordinater handplockade så att
  riktningarna blir rimliga).
- **Vektoraritmetik**, räknad i koden: kung − man + kvinna ritas steg för
  steg (start i kung, pil "− man", pil "+ kvinna"), och resultatpunkten
  visas.
- **Närmaste ord** till resultatet hittas med cosinuslikhet i koden (de tre
  ord som ingår räknas inte med, som i praktiken). Tabell med de tre
  närmaste och deras likhet.
- Andra exemplet: valp − hund + katt ≈ kattunge (räknas likadant).
- Steg:
  1. "Riktningen man → kvinna är ungefär densamma som kung → drottning"
     (två parallella pilar)
  2. "kung − man + kvinna" (pilarna ritas)
  3. "Närmaste ord: drottning" (tabell med likheter)
  4. "Samma sak för djur: valp − hund + katt"
  5. "Närmaste ord: kattunge"
- **Talarmanual:** I embedding-rummet motsvarar riktningar
  betydelseskillnader, så att man kan räkna med ord. Det upptäcktes i tidiga
  ordvektorer (word2vec) och fungerar ungefärligt, inte exakt. Förenkling:
  kartan är handgjord i 2D; i en riktig modell blir analogierna sämre och
  ofta fel.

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

### Nivå 4 – Fördjupning: ett helt transformerblock
- Mening 2, "Bilen bytte fil på motorvägen", med små vektorer (d = 4).
- **Två attention-huvuden** med egna Q, K och V (handvalda). Vikterna räknas
  med softmax och kausal mask och visas som två små värmekartor.
- Huvudenas utdata för "fil" **slås ihop** (konkatenering) och multipliceras
  med en utdatamatris W_O.
- **Residualkoppling:** x + attention(x), visas som två vektorer som adderas.
- **Feed-forward:** ett litet nät (4 → 8 → 4, ReLU) räknat i koden, och en
  ny residualkoppling. Resultatet är den nya vektorn för "fil".
- Text i sista steget: "Detta är ETT block – en modell staplar 30–100+."
- Steg:
  1. "Två huvuden räknar attention var för sig"
  2. "Huvudenas utdata slås ihop och projiceras (W_O)"
  3. "Residualkoppling: det ursprungliga läggs till"
  4. "Feed-forward: varje token bearbetas för sig"
  5. "Ny residualkoppling – utdata från blocket"
  6. "Samma block upprepas många gånger"
- **Talarmanual:** Ett transformerblock består av attention (som blandar
  information mellan tokens) och feed-forward (som bearbetar varje token för
  sig), med residualkopplingar runt båda så att informationen kan flöda
  genom många lager. Förenkling: små vektorer med handvalda värden, och
  lagernormalisering och positionskodning visas inte.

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

### Nivå 4 – Fördjupning: top-k, top-p och entropi
- Samma staplar och reglage som nivå 3, plus:
  - **Top-k** (k = 3) bredvid **top-p** (p = 0,9). Två smala kolumner vid
    staplarna visar vilka kandidater som är kvar med respektive metod, med
    omnormaliserade sannolikheter (räknas i koden).
  - **Kurva över entropin** H(T) för T från 0,1 till 3,0 (räknas i koden),
    med en punkt som följer reglaget. Streckad linje för maxentropin
    log₂ 9 ≈ 3,17 bitar.
- Steg:
  1. "Låg temperatur: top-k och top-p ger nästan samma sak"
  2. "Hög temperatur: top-k behåller alltid 3, top-p fler eller färre"
  3. "Entropin växer med T – mot max när fördelningen blir platt"
  4. "Kombinationen i praktiken: temperatur + top-p (eller top-k)"
- **Talarmanual:** Top-k behåller alltid ett fast antal kandidater, top-p ett
  antal som beror på hur säker modellen är. Entropin mäter osäkerheten i
  bitar och ökar med temperaturen upp till ett maximum. Förenkling: nio
  kandidater i stället för ~100 000, och fler metoder (t.ex. min-p) finns.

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

### Nivå 4 – Fördjupning: backpropagation genom ett litet nät
- En **riktig liten modell med ett dolt lager**: indata = vilken av de tre
  meningarna (one-hot, 3 tal), dolt lager med 4 enheter (tanh), utdata 5
  logits. Startvikter från ett fast slumpfrö.
- Nätet ritas med noder och vikter (linjetjocklek = vikt).
- **Framåt:** värden i noderna visas lager för lager.
- **Bakåt:** δ_ut = p − y vid utdata, sedan δ_dold = (Wᵀ δ_ut) ⊙ (1 − h²),
  visas som färgade noder; gradienten för varje vikt = δ · indata. Allt
  räknas i koden.
- **Batch:** de tre meningarna körs tillsammans, och gradienten är
  medelvärdet.
- **Optimerare:** två kurvor körs på riktigt från samma start, SGD och Adam,
  300 steg var, och ritas bredvid varandra.
- Steg:
  1. "Framåt: indata → dolt lager → logits → p"
  2. "Förlusten för facit"
  3. "Bakåt: felet vid utdata, p − y"
  4. "Bakåt genom lagret: varje dold enhet får sin del av felet"
  5. "Alla vikter justeras – en batch med tre meningar på en gång"
  6. "SGD mot Adam: samma problem, olika sätt att ta stegen"
- **Talarmanual:** Backpropagation använder kedjeregeln för att räkna ut hur
  varje vikt bidrog till felet, lager för lager bakåt. I praktiken räknas
  gradienten på en batch, och optimerare som Adam anpassar steglängden per
  vikt. Förenkling: 3 indata, 4 dolda enheter och 5 utdata – en riktig modell
  har miljarder vikter och tiotals lager.

---

## 7. Förträning – `07-fortraning.html`

**Idé:** Modellen förtränas genom att gissa nästa token i enorma mängder
text – varje plats i varje text är ett träningsexempel.

**Bild (alla nivåer):** Vänster: en "tratt" där källor (webb, böcker, kod,
m.m.) filtreras och blir tokens. Mitten: meningen "Katten satt på mattan och
spann nöjt" där modellen gissar nästa token **på varje plats samtidigt**,
med en stapel per plats som visar hur fel gissningen var. Höger (nivå 2–4):
siffror om skala, och på nivå 4 en kurva.

**Måste räknas i koden:** förlusten per plats = −log p(rätt token), där
p kommer från softmax av fasta logits per plats (illustrativa), och
medelvärdet över platserna. "Före träning" = jämn fördelning över
vokabulären, L = ln(100 000) ≈ 11,5 (räknas). På nivå 3–4 räknas också
perplexitet, tokens per steg och antal steg.

### Nivå 1 – Nybörjare
- Steg:
  1. "Modellen läser enorma mängder text: webbsidor, böcker och kod"
  2. "Texten rensas: skräp och dubbletter tas bort"
  3. "I varje mening gissar den nästa ord – på varje plats"
  4. "Varje gissning jämförs med det rätta ordet" (staplar "hur fel")
  5. "Så tränas den på biljoner ord, i månader, på tusentals datorer"
- Inga siffror utom stora avrundade ("biljoner ord", "tusentals datorer").
- **Talarmanual:** En språkmodell lär sig språk genom att läsa och gissa
  nästa ord, om och om igen, i en enorm mängd text. Varje mening ger många
  övningar på en gång. Förenkling: siffrorna om mängd och tid är ungefärliga
  och varierar mycket mellan modeller.

### Nivå 2 – Viss kunskap
- Som nivå 1, men med **tokens** och **förlust** med siffror per plats och
  medelvärdet.
- En stapel för **datamixen** (andel webb, kod, böcker, vetenskap,
  uppslagsverk), märkt "illustrativ".
- Räknare: "Tokens i träningen: ~10 biljoner (storleksordning)".
- Steg som nivå 1, men steg 4: "Förlusten är medelvärdet över alla platser".
- **Talarmanual:** Förträningen är nästa-token-gissning i stor skala: varje
  token i texten är ett facit för gissningen före. Datan filtreras och
  blandas, och kvaliteten på datan betyder lika mycket som mängden.
  Förenkling: datamixen och siffrorna är illustrativa storleksordningar.

### Nivå 3 – Kunnig
- Alla platser räknas i **en framåtpassning** tack vare den kausala masken
  (koppla till animation 4); facit är texten förskjuten ett steg.
- Visa: förlust per token, medelvärde (korsentropi), **perplexitet** = e^L,
  och "före träning: ln(100 000) ≈ 11,5".
- **Batch:** sekvenslängd × antal sekvenser = tokens per steg, t.ex.
  4 096 × 1 024 ≈ 4,2 miljoner, och antal steg = totala tokens / tokens per
  steg (räknas i koden).
- Steg:
  1. "Data: filtrering, dubblettborttagning, tokenisering"
  2. "Facit = samma text förskjuten ett steg"
  3. "Alla platser i en framåtpassning (kausal mask)"
  4. "Förlust = medel av −log p(facit); perplexitet = e^L"
  5. "Batchar på miljontals tokens, miljontals steg"
- **Talarmanual:** Med kausal mask kan alla platser i en sekvens tränas
  parallellt, vilket gör förträningen effektiv. Förlusten mäts i nats per
  token, och perplexiteten säger hur många tokens modellen i snitt "tvekar"
  mellan. Förenkling: logits per plats är påhittade; batchstorlek och
  stegantal är typiska storleksordningar.

### Nivå 4 – Fördjupning: skalningslagar
- Som nivå 3, plus en kurva för **förlust som funktion av modellstorlek**
  enligt den publicerade anpassningen från Chinchilla-studien (Hoffmann m.fl.
  2022): L(N, D) = E + A/N^α + B/D^β med E = 1,69, A = 406,4, B = 410,7,
  α = 0,34, β = 0,28 (räknas i koden).
- **Beräkningsbudget** C ≈ 6 · N · D (flyttalsoperationer), räknas för
  exemplen.
- Steg:
  1. "Förlusten beror på antal parametrar N och antal tokens D"
  2. "Större modell → lägre förlust, men med avtagande vinst"
  3. "Beräkningsbudget: C ≈ 6 · N · D"
  4. "För en given budget finns en bästa fördelning – tumregeln är ~20 tokens
     per parameter" (formelns eget optimum visas också; se BESLUT.md)
  5. "I praktiken tränas mindre modeller på mer data – billigare att använda"
- **Talarmanual:** Förlusten följer förvånansvärt jämna skalningslagar, så
  att man kan förutsäga resultatet innan man tränar. Chinchilla-studien
  visade att data och parametrar ska växa ungefär lika mycket. Förenkling:
  formeln är en anpassning till en viss studies modeller och gäller inte
  exakt för alla.

---

## 8. Efterträning – `08-eftertraning.html`

**Idé:** En förtränad modell kan bara fortsätta text; efterträningen lär
den att svara som en hjälpsam assistent.

**Bild (alla nivåer):** Överst en kedja med rutor: Förträning →
Finjustering → Återkoppling (nivå 4 även → Förstärkning med facit), där den
aktuella rutan markeras. Under den frågan **"Vad är huvudstaden i Sverige?"**
och två kolumner: "Före" (förtränad modell) och "Efter" (efter aktuellt
steg) med modellens svar. Före: modellen fortsätter som en lista med frågor
("Vad är huvudstaden i Norge? Vad är huvudstaden i Danmark?").

**Måste räknas i koden:** sannolikheten för första ordet i svaret före och
efter (softmax av fasta logits, illustrativa). På nivå 3–4 också
Bradley–Terry-sannolikheten, DPO-förlusten och uppdateringen i
förstärkningsinlärningen.

### Nivå 1 – Nybörjare
- Steg:
  1. "En nytränad modell kan bara fortsätta text"
  2. "Den får se tusentals exempel på frågor och bra svar"
  3. "Nu svarar den på frågan"
  4. "Människor väljer det bättre av två svar"
  5. "Den lär sig svara så som människor föredrar"
- **Talarmanual:** Efter förträningen är modellen bra på språk men vet inte
  att den ska svara på frågor. Med exempel och med människors omdöme lär den
  sig att vara hjälpsam – och att säga nej till skadliga önskemål.
  Förenkling: det här görs i flera omgångar med mycket data.

### Nivå 2 – Viss kunskap
- Som nivå 1, med orden **finjustering** och **mänsklig återkoppling**.
- Staplar för första ordet i svaret, före och efter (t.ex. "Vad", "Huvudstaden",
  "Stockholm", "Jag"), räknade med softmax.
- Steg som nivå 1, plus ett sista: "Samma sätt används för att lära den att
  vägra skadliga önskemål".
- **Talarmanual:** Finjustering är samma nästa-token-träning, men på
  exempel med frågor och bra svar. Mänsklig återkoppling låter människor
  jämföra svar, och modellen justeras mot det de föredrar. Förenkling:
  sannolikheterna är illustrativa men uträknade.

### Nivå 3 – Kunnig
- **SFT:** förlusten räknas bara på svarets tokens, inte på frågans (visas
  som en mask över tokens).
- **Belöningsmodell:** två svar får poäng r_A och r_B, och
  P(B bättre än A) = σ(r_B − r_A) (Bradley–Terry), räknat i koden.
- **Optimering mot belöningen** med en "koppel" (KL-straff) som håller
  modellen nära utgångsläget.
- Steg:
  1. "Förtränad modell: fortsätter text"
  2. "SFT: nästa-token-träning på exempel – förlust bara på svaret"
  3. "Människor jämför svar → belöningsmodell, P = σ(r_B − r_A)"
  4. "Modellen optimeras mot belöningen, med KL-koppel till utgångsläget"
  5. "Resultat: hjälpsam, ärlig och säker – i bästa fall"
- **Talarmanual:** SFT lär formatet, belöningsmodellen sammanfattar
  människors omdömen, och förstärkningsinlärning (t.ex. PPO) flyttar
  modellen mot högre belöning utan att den glider för långt från
  utgångsläget. Förenkling: poäng och sannolikheter är illustrativa men
  uträknade.

### Nivå 4 – Fördjupning: DPO och förstärkning med facit
- **DPO** (direkt preferensoptimering): förlusten
  −log σ(β · [(log π(y_v) − log π_ref(y_v)) − (log π(y_f) − log π_ref(y_f))])
  för det vinnande svaret y_v och det förlorande y_f, räknad med
  handvalda log-sannolikheter och β = 0,1. Visa att förlusten minskar när
  modellen gör vinnaren troligare.
- **Förstärkningsinlärning med facit:** uppgiften "17 · 24 = ?". Modellen
  provar 8 svar (dragna ur en fördelning med fast slumpfrö), varje svar
  kontrolleras (408 är rätt), belöning 1 eller 0, och sannolikheterna
  uppdateras mot de rätta svaren (gruppens medelbelöning som baslinje).
  Två–tre rundor visas; andelen rätt ökar (räknas i koden).
- Text i sista steget: "Så tränas dagens resonerande modeller – på uppgifter
  där svaret går att kontrollera."
- Steg:
  1. "DPO: lär direkt från par av svar – ingen separat belöningsmodell"
  2. "Förlusten minskar när vinnaren blir troligare än förloraren"
  3. "Förstärkning med facit: modellen provar många svar"
  4. "Varje svar kontrolleras – rätt ger belöning"
  5. "Rätt svar blir troligare, runda för runda"
- **Talarmanual:** DPO använder jämförelserna direkt och är enklare än att
  först träna en belöningsmodell. För matte och kod kan svaren kontrolleras
  automatiskt, och då kan modellen tränas på egna försök i stor skala.
  Förenkling: fyra möjliga svar och en enkel uppdateringsregel; riktiga
  modeller resonerar i långa texter innan de svarar.

---

## Ordlista per nivå (så att orden används konsekvent)

| Begrepp | Nivå 1 | Nivå 2 | Nivå 3 | Nivå 4 |
|---|---|---|---|---|
| token | bit / ord | token | token | token |
| embedding | plats på en karta | vektor (lista med tal) | embedding-vektor | embedding-vektor |
| attention | "tittar på" | attention | attention, Q/K/V | attention-huvud, Q/K/V, W_O |
| temperatur | reglage (förutsägbar–kreativ) | temperatur | temperatur T | temperatur T, top-k, top-p |
| vikter | rattar | vikter / parametrar | parametrar, gradient | vikter, gradient, δ |
| förlust | hur fel | förlust (loss) | korsentropi L | korsentropi L |
| förträning | läser text och gissar | förträning | förträning, nästa-token-mål | förträning, skalningslagar |
| efterträning | lär sig svara | finjustering, mänsklig återkoppling | SFT, belöningsmodell, RLHF | DPO, förstärkning med facit |
