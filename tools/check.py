#!/usr/bin/env python3
"""
Interaktionstest för animationerna (ramen i CLAUDE.md).

Kontrollerar per fil och nivå:
  - sidan öppnas pausad på första steget, Föregående är gråad
  - nivåmärke och länken tillbaka (med ?niva=)
  - → stegar, animationen loopar tillbaka till första steget
  - ← backar över ett helt varv ända till början, och knappen gråas
  - mellanslag startar/pausar (och autoläget stegar), ← pausar
  - knapparna Nästa/Föregående, hastighetsknapparna, M visar talarmanualen
  - Esc leder till index.html?niva=<nivå>
  - inga konsolfel

  python tools/check.py 03-embeddings.html 2
  python tools/check.py alla
"""
import sys, time, json
sys.path.insert(0, __import__("os").path.dirname(__file__))
from shot import Browser, key, PAGES  # noqa: E402

NAMES = {"1": "Nybörjare", "2": "Viss kunskap", "3": "Kunnig", "4": "Fördjupning"}
SIG = """(() => document.getElementById('ph').textContent + '\\n' +
        [...document.querySelector('.card').children].filter(e => !e.classList.contains('controls'))
          .map(e => e.innerText).join('\\n'))()"""


def check(b, rel, niva):
    c = b.cdp
    errs = []
    ok = lambda cond, msg: None if cond else errs.append(msg)
    b.open(rel, niva, 1920, 1080)
    js = c.js
    ok("Starta" in js("document.getElementById('pp').textContent"), "Startknappen visar inte 'Starta'")
    ok(js("document.getElementById('bk').disabled"), "Föregående är inte gråad vid start")
    ok(js("document.getElementById('badge').textContent") == "Nivå: " + NAMES[niva], "fel nivåmärke")
    ok(js("document.getElementById('back').getAttribute('href')") == f"index.html?niva={niva}", "fel länk tillbaka")
    ok(js("document.getElementById('manual').hidden"), "talarmanualen syns från början")
    ok(js("/^1\\. /.test(document.getElementById('ph').textContent)"), "stegtexten börjar inte med '1. '")
    sig0 = js(SIG)
    time.sleep(3.0)
    ok(js(SIG) == sig0, "sidan ändrades utan att man tryckt (inte pausad?)")

    # → tills vi är tillbaka på första steget
    L = None
    texts = []
    for n in range(1, 400):
        key(c, "ArrowRight", "ArrowRight", 39)
        time.sleep(0.12)
        s = js(SIG)
        if s != sig0 and js("document.getElementById('ph').textContent") == sig0.split(chr(10))[0]:
            time.sleep(1.2)  # samma steg som start: låt övergångar (t.ex. reglaget) bli klara
            s = js(SIG)
        texts.append(js("document.getElementById('ph').textContent"))
        if s == sig0:
            L = n
            break
    ok(L is not None, "loopar inte tillbaka till första steget inom 400 steg")
    L = L or 0
    # två steg till, och sedan backa hela vägen
    for _ in range(2):
        key(c, "ArrowRight", "ArrowRight", 39); time.sleep(0.1)
    backs = 0
    while not js("document.getElementById('bk').disabled") and backs < 1000:
        key(c, "ArrowLeft", "ArrowLeft", 37); time.sleep(0.08); backs += 1
    ok(backs == L + 2, f"backade {backs} steg, väntade {L + 2}")
    time.sleep(1.3)
    ok(js(SIG) == sig0, "efter backning till början är tillståndet inte som vid start")

    # knappar
    js("document.getElementById('nx').click()"); time.sleep(0.2)
    ok(js(SIG) != sig0 or L == 1, "Nästa steg-knappen gör inget")
    ok(not js("document.getElementById('bk').disabled"), "Föregående gråad efter ett steg")
    js("document.getElementById('bk').click()"); time.sleep(1.3)
    ok(js(SIG) == sig0, "Föregående-knappen backar inte")

    # mellanslag: start och autoläge
    key(c, "Space", " ", 32); time.sleep(0.2)
    ok("Pausa" in js("document.getElementById('pp').textContent"), "mellanslag startar inte (ingen 'Pausa')")
    ok("primary" not in js("document.getElementById('pp').className"), "startknappen är kvar lila efter start")
    t0 = time.time()
    while js(SIG) == sig0 and time.time() - t0 < 15:
        time.sleep(0.2)
    ok(js(SIG) != sig0, "autoläget stegar inte")
    key(c, "ArrowLeft", "ArrowLeft", 37); time.sleep(0.2)
    ok("Spela" in js("document.getElementById('pp').textContent"), "← pausar inte")
    s1 = js(SIG); time.sleep(3.5)
    ok(js(SIG) == s1, "fortsätter stega efter paus")
    key(c, "Space", " ", 32); time.sleep(0.2)
    ok("Pausa" in js("document.getElementById('pp').textContent"), "mellanslag startar inte igen")
    key(c, "Space", " ", 32); time.sleep(0.2)
    ok("Spela" in js("document.getElementById('pp').textContent"), "mellanslag pausar inte")

    # hastighet
    js("document.querySelector('.speed button[data-speed=\"0.6\"]').click()")
    ok(js("document.querySelector('.speed button.on').dataset.speed") == "0.6", "hastighetsknapp fungerar inte")
    # talarmanual
    key(c, "KeyM", "m", 77); time.sleep(0.1)
    ok(not js("document.getElementById('manual').hidden"), "M visar inte talarmanualen")
    man = js("document.getElementById('manual').innerText")
    key(c, "KeyM", "m", 77); time.sleep(0.1)
    ok(js("document.getElementById('manual').hidden"), "M döljer inte talarmanualen")
    # Esc
    key(c, "Escape", "Escape", 27); time.sleep(0.8)
    href = js("location.href")
    ok(href.endswith(f"index.html?niva={niva}"), f"Esc ledde till {href}")
    for e in c.errors():
        errs.append("konsol: " + e)
    return L, texts[:L], man, errs


def main():
    files = [p for p in PAGES if p != "index.html"] if sys.argv[1] == "alla" else [sys.argv[1]]
    levels = ["1", "2", "3", "4"] if (len(sys.argv) < 3 or sys.argv[2] == "alla") else [sys.argv[2]]
    verbose = "-v" in sys.argv
    b = Browser()
    bad = 0
    try:
        for f in files:
            for n in levels:
                L, texts, man, errs = check(b, f, n)
                print(f"{f} nivå {n}: {L} steg per varv, {'OK' if not errs else str(len(errs)) + ' fel'}")
                if verbose:
                    for t in dict.fromkeys(texts):
                        print("    ", t)
                    print("     Manual:", man.replace("\n", " ")[:600])
                for e in errs:
                    print("   ⚠", e)
                bad += len(errs)
    finally:
        b.close()
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
