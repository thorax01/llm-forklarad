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
