"""Server lokal RasioMed. Jalankan dengan py app.py."""
import argparse
import json
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import parse_qs, urlsplit
from urllib.request import urlopen

from algoritma import baca_data, halaman, info, simulasi, uji
from siapkan_data import BERSIH, UTAMA

ROOT = Path(__file__).parent
KUNCI = Lock()
ASET = {"/index.html": "text/html; charset=utf-8",
        "/style.css": "text/css", "/script.js": "text/javascript",
        "/assets/inter.woff2": "font/woff2", "/assets/logo.svg": "image/svg+xml"}


class ServerLokal(ThreadingHTTPServer):
    # Hindari beberapa proses yang menjawab port yang sama di Windows.
    allow_reuse_address = False
    allow_reuse_port = False


class Halaman(BaseHTTPRequestHandler):
    def kirim(self, isi, tipe="application/json; charset=utf-8", status=200):
        if not isinstance(isi, bytes):
            isi = json.dumps(isi).encode()
        self.send_response(status)
        self.send_header("Content-Type", tipe)
        self.send_header("Content-Length", str(len(isi)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'self'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(isi)

    def do_GET(self):
        url = urlsplit(self.path)
        path = url.path if url.path != "/" else "/index.html"
        params = parse_qs(url.query)
        sumber = params.get("sumber", [UTAMA])[0]
        try:
            if path.startswith("/api/") and sumber not in BERSIH:
                self.kirim({"pesan": "Sumber data tidak tersedia."}, status=400)
                return
            if path in ASET:
                self.kirim((ROOT / path[1:]).read_bytes(), ASET[path])
            elif path == "/api/info":
                self.kirim(info(sumber))
            elif path == "/api/resep":
                kueri = params.get("q", [""])[0]
                page = int(params.get("page", ["0"])[0])
                self.kirim(halaman(baca_data(sumber), kueri, page))
            elif path == "/api/simulasi":
                with KUNCI:
                    hasil = simulasi(int(params["a"][0]), int(params["b"][0]))
                self.kirim(hasil)
            elif path == "/api/uji":
                with KUNCI:  # Hindari dua pengujian berjalan bersamaan.
                    hasil = uji(baca_data(sumber), int(params["n"][0]))
                self.kirim(hasil)
            else:
                self.kirim({"pesan": "Halaman tidak ditemukan."}, status=404)
        except (ValueError, KeyError):
            self.kirim({"pesan": "Periksa kembali angka yang dimasukkan."}, status=400)
        except ArithmeticError as error:
            self.kirim({"pesan": str(error)}, status=500)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=5050)
    parser.add_argument("--open", action="store_true", help="Buka di browser")
    args = parser.parse_args()
    baca_data(UTAMA)  # Periksa sumber utama sebelum membuka server.
    alamat = f"http://127.0.0.1:{args.port}/"
    try:
        server = ServerLokal(("127.0.0.1", args.port), Halaman)
    except OSError:
        with urlopen(alamat + "api/info", timeout=2) as response:
            if json.load(response).get("meta") != info()["meta"]:
                raise
        print("RasioMed sudah berjalan di", alamat)
        if args.open:
            webbrowser.open(alamat)
        return
    print(f"RasioMed berjalan di {alamat}  |  Tekan Ctrl+C untuk berhenti.", flush=True)
    if args.open:
        webbrowser.open(alamat)
    with server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
