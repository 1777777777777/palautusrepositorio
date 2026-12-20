import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from uuid import uuid4

from peli import luo_peli
from tuomari import Tuomari


WEB = Path(__file__).with_name("web")
ASSETS = {
    "/": ("index.html", "text/html"),
    "/game.css": ("game.css", "text/css"),
    "/game.js": ("game.js", "text/javascript"),
}


class Ottelu:
    def __init__(self, tila):
        self.peli = luo_peli(tila)
        self.kaksi_pelaajaa = tila == "a"
        self.tuomari = Tuomari()

    def kierros(self, eka, toka):
        if self.tuomari.ottelun_voittaja is not None:
            raise ValueError("Ottelu on päättynyt. Aloita uusi peli.")
        if not isinstance(eka, str) or not self.peli.onko_ok_siirto(eka):
            raise ValueError("Virheellinen ensimmäinen siirto.")
        if self.kaksi_pelaajaa:
            if not isinstance(toka, str) or not self.peli.onko_ok_siirto(toka):
                raise ValueError("Virheellinen toinen siirto.")
        else:
            toka = self.peli.vastasiirto(eka)

        voittaja = self.tuomari.kirjaa_siirto(eka, toka)
        return {
            "siirrot": [eka, toka],
            "voittaja": voittaja,
            "ottelun_voittaja": self.tuomari.ottelun_voittaja,
            "pisteet": [self.tuomari.ekan_pisteet, self.tuomari.tokan_pisteet, self.tuomari.tasapelit],
        }


class Pelipalvelin(ThreadingHTTPServer):
    def __init__(self, osoite):
        super().__init__(osoite, Pelipyynto)
        self.ottelut = {}
        self.lukko = Lock()


class Pelipyynto(BaseHTTPRequestHandler):
    def vastaa(self, tila, tyyppi, sisalto):
        self.send_response(tila)
        self.send_header("Content-Type", f"{tyyppi}; charset=utf-8")
        self.send_header("Content-Length", str(len(sisalto)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'")
        self.end_headers()
        self.wfile.write(sisalto)

    def json_vastaus(self, tila, data):
        self.vastaa(tila, "application/json", json.dumps(data).encode("utf-8"))

    def do_GET(self):
        if self.path not in ASSETS:
            self.send_error(404)
            return
        nimi, tyyppi = ASSETS[self.path]
        self.vastaa(200, tyyppi, (WEB / nimi).read_bytes())

    def do_POST(self):
        if self.path not in ("/ottelu", "/kierros"):
            self.send_error(404)
            return

        try:
            koko = int(self.headers.get("Content-Length", "0"))
            if self.headers.get_content_type() != "application/json" or not 0 < koko <= 1024:
                raise ValueError("Virheellinen pyyntö.")
            data = json.loads(self.rfile.read(koko))
            if not isinstance(data, dict):
                raise ValueError("Virheellinen pyyntö.")

            with self.server.lukko:
                if self.path == "/ottelu":
                    tila = data.get("tila")
                    if tila not in ("a", "b", "c"):
                        raise ValueError("Valitse pelimuoto.")
                    tunnus = uuid4().hex
                    ottelut = self.server.ottelut
                    if len(ottelut) >= 128:
                        del ottelut[next(iter(ottelut))]
                    ottelut[tunnus] = Ottelu(tila)
                    tulos = {"ottelu": tunnus}
                else:
                    tunnus = data.get("ottelu")
                    if not isinstance(tunnus, str) or tunnus not in self.server.ottelut:
                        raise LookupError
                    tulos = self.server.ottelut[tunnus].kierros(data.get("eka"), data.get("toka"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.json_vastaus(400, {"virhe": "Virheellinen pyyntö."})
        except ValueError as virhe:
            self.json_vastaus(400, {"virhe": str(virhe)})
        except LookupError:
            self.json_vastaus(404, {"virhe": "Ottelua ei löydy. Aloita uusi peli."})
        else:
            self.json_vastaus(200, tulos)


def main():
    with Pelipalvelin(("127.0.0.1", 8000)) as palvelin:
        print("Avaa http://127.0.0.1:8000", flush=True)
        try:
            palvelin.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
