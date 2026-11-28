#!/usr/bin/env python3
"""
Skärmbilder och konsolfel för LLM förklarad.

Startar Chrome/Chromium/Edge i headless-läge, öppnar en fil med en viss nivå
i 1920×1080 och 2560×1440, tar skärmbilder och samlar fel från konsolen.
Bara Pythons standardbibliotek (egen minimal WebSocket-klient för DevTools).

Exempel:
  python tools/shot.py 01-nasta-token.html 1
  python tools/shot.py 01-nasta-token.html 3 --steg 0,4,9
  python tools/shot.py alla                  # alla sidor, alla nivåer
  python tools/shot.py 02-tokenisering.html 2 --js "document.title"

--steg anger hur många gånger "nästa steg" (→) trycks innan bilden tas.
Standard: 0 (start) och ett steg mitt i animationen (--mitt, standard 3).

Bilderna hamnar i tools/screenshots/<fil>_n<nivå>_<bredd>_s<steg>.png.
Skriptet skriver också ut om sidan scrollar (innehållet är högre/bredare än
fönstret). Avslutas med kod 1 om något fel hittades.
"""
import argparse, base64, json, os, shutil, socket, struct, subprocess, sys
import tempfile, time, urllib.request, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "screenshots"
SIZES = [(1920, 1080), (2560, 1440)]
PAGES = ["index.html", "00-inledning.html", "01-nasta-token.html", "02-tokenisering.html",
         "03-embeddings.html", "04-attention.html", "05-temperatur.html",
         "06-traning.html", "07-fortraning.html", "08-eftertraning.html"]

BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_browser():
    for p in BROWSERS:
        if os.path.exists(p):
            return p
    for n in ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"]:
        p = shutil.which(n)
        if p:
            return p
    sys.exit("Hittar ingen Chrome, Chromium eller Edge.")


# ---------- Minimal WebSocket-klient (RFC 6455, bara det CDP behöver) ----------
class WS:
    def __init__(self, url):
        assert url.startswith("ws://")
        hostport, path = url[5:].split("/", 1)
        host, port = hostport.split(":")
        self.s = socket.create_connection((host, int(port)))
        key = base64.b64encode(os.urandom(16)).decode()
        req = (f"GET /{path} HTTP/1.1\r\nHost: {hostport}\r\nUpgrade: websocket\r\n"
               f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n")
        self.s.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.s.recv(4096)
        head, self.rest = buf.split(b"\r\n\r\n", 1)
        if b" 101 " not in head.split(b"\r\n")[0]:
            raise RuntimeError("WebSocket-handskakning misslyckades: " + head.decode(errors="replace"))

    def _read(self, n):
        while len(self.rest) < n:
            chunk = self.s.recv(1 << 20)
            if not chunk:
                raise RuntimeError("Anslutningen stängdes")
            self.rest += chunk
        d, self.rest = self.rest[:n], self.rest[n:]
        return d

    def send(self, text):
        data = text.encode()
        hdr = bytearray([0x81])
        n = len(data)
        if n < 126:
            hdr.append(0x80 | n)
        elif n < 65536:
            hdr.append(0x80 | 126); hdr += struct.pack(">H", n)
        else:
            hdr.append(0x80 | 127); hdr += struct.pack(">Q", n)
        mask = os.urandom(4)
        hdr += mask
        self.s.sendall(bytes(hdr) + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def recv(self):
        msg = b""
        while True:
            b1, b2 = self._read(2)
            n = b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._read(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._read(8))[0]
            if b2 & 0x80:
                self._read(4)  # servern maskerar inte, men för säkerhets skull
            msg += self._read(n)
            if b1 & 0x80:
                return msg.decode()


class CDP:
    def __init__(self, ws):
        self.ws, self.i, self.events = ws, 0, []

    def call(self, method, **params):
        self.i += 1
        my = self.i
        self.ws.send(json.dumps({"id": my, "method": method, "params": params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == my:
                if "error" in m:
                    raise RuntimeError(f"{method}: {m['error']}")
                return m.get("result", {})
            self.events.append(m)

    def js(self, expr):
        r = self.call("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        if "exceptionDetails" in r:
            raise RuntimeError("JS-fel: " + json.dumps(r["exceptionDetails"])[:500])
        return r["result"].get("value")

    def errors(self):
        """Plocka ut konsolfel och okontrollerade undantag ur händelserna."""
        out = []
        for e in self.events:
            m, p = e.get("method"), e.get("params", {})
            if m == "Runtime.exceptionThrown":
                d = p["exceptionDetails"]
                out.append("Undantag: " + (d.get("exception", {}).get("description") or d.get("text")))
            elif m == "Runtime.consoleAPICalled" and p.get("type") in ("error", "warning", "assert"):
                out.append(f"console.{p['type']}: " + " ".join(str(a.get("value", a.get("description"))) for a in p["args"]))
            elif m == "Log.entryAdded" and p["entry"]["level"] in ("error",):
                out.append("Logg: " + p["entry"]["text"])
        self.events.clear()
        return out


def key(cdp, code, keyname, kc):
    for t in ("rawKeyDown", "keyUp"):
        cdp.call("Input.dispatchKeyEvent", type=t, code=code, key=keyname,
                 windowsVirtualKeyCode=kc, nativeVirtualKeyCode=kc)


class Browser:
    def __init__(self):
        self.tmp = tempfile.mkdtemp(prefix="llmshot_")
        port = 9300 + os.getpid() % 500
        self.p = subprocess.Popen([find_browser(), "--headless=new", f"--remote-debugging-port={port}",
                                   f"--user-data-dir={self.tmp}", "--no-first-run", "--hide-scrollbars",
                                   "--disable-gpu", "--force-device-scale-factor=1", "--window-size=1920,1080",
                                   "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json"))
                page = [t for t in tabs if t["type"] == "page"][0]
                break
            except Exception:
                time.sleep(0.1)
        else:
            sys.exit("Webbläsaren startade inte.")
        self.cdp = CDP(WS(page["webSocketDebuggerUrl"]))
        for d in ("Runtime", "Log", "Page"):
            self.cdp.call(d + ".enable")

    def open(self, rel, niva, w, h, query_extra=""):
        self.cdp.call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=False)
        url = (ROOT / rel).as_uri()
        if niva:
            url += f"?niva={niva}" + query_extra
        self.cdp.events.clear()
        self.cdp.call("Page.navigate", url=url)
        for _ in range(100):
            if self.cdp.js("document.readyState") == "complete":
                break
            time.sleep(0.05)
        time.sleep(0.3)

    def shot(self, path):
        d = self.cdp.call("Page.captureScreenshot", format="png")["data"]
        path.write_bytes(base64.b64decode(d))

    def overflow(self):
        return self.cdp.js("""(() => {
          const d = document.documentElement;
          const r = [];
          if (d.scrollHeight > innerHeight + 1) r.push(`höjd ${d.scrollHeight} > ${innerHeight}`);
          if (d.scrollWidth > innerWidth + 1) r.push(`bredd ${d.scrollWidth} > ${innerWidth}`);
          return r.join(', ');
        })()""")

    def close(self):
        try:
            self.cdp.call("Browser.close")
        except Exception:
            pass
        try:
            self.p.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.p.kill()
        shutil.rmtree(self.tmp, ignore_errors=True)


def run(b, rel, niva, steps, js=None, wait=0.0):
    problems = []
    stem = rel.replace(".html", "")
    for w, h in SIZES:
        b.open(rel, niva, w, h)
        done = 0
        for s in sorted(steps):
            while done < s:
                key(b.cdp, "ArrowRight", "ArrowRight", 39)
                done += 1
                time.sleep(0.05)
            time.sleep(1.2 + wait)  # låt övergångar bli klara
            f = OUT / f"{stem}_n{niva}_{w}_s{s}.png"
            b.shot(f)
            ov = b.overflow()
            tag = f"{rel} nivå {niva} {w}×{h} steg {s}"
            if ov:
                problems.append(f"{tag}: SCROLLAR ({ov})")
            print(f"  {tag}: {f.name}" + (f"  ⚠ scrollar: {ov}" if ov else ""))
        if js:
            print("  JS:", json.dumps(b.cdp.js(js), ensure_ascii=False))
        for e in b.cdp.errors():
            problems.append(f"{rel} nivå {niva} {w}: {e}")
            print("  ⚠", e)
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fil", help="HTML-fil i repots rot, eller 'alla'")
    ap.add_argument("niva", nargs="?", default="1", help="1, 2, 3, 4 eller 'alla'")
    ap.add_argument("--steg", default=None, help="kommaseparerade antal steg, t.ex. 0,3,8")
    ap.add_argument("--mitt", type=int, default=3, help="steg för bilden mitt i animationen (standard 3)")
    ap.add_argument("--js", default=None, help="JavaScript att köra efteråt (resultatet skrivs ut)")
    ap.add_argument("--vanta", type=float, default=0.0, help="extra väntetid (s) före varje bild")
    a = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    files = PAGES if a.fil == "alla" else [a.fil]
    levels = ["1", "2", "3", "4"] if (a.niva == "alla" or a.fil == "alla") else [a.niva]
    b = Browser()
    problems = []
    try:
        for f in files:
            if not (ROOT / f).exists():
                print(f"Saknas: {f}"); problems.append(f"saknas {f}"); continue
            for n in levels:
                steps = [int(x) for x in a.steg.split(",")] if a.steg else [0, a.mitt]
                if f == "index.html":
                    steps = [0]
                problems += run(b, f, n, steps, a.js, a.vanta)
    finally:
        b.close()
    print()
    if problems:
        print(f"{len(problems)} problem:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("Inga konsolfel och ingen scroll.")


if __name__ == "__main__":
    main()
