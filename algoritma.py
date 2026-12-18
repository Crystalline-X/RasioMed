"""Algoritma Euclid untuk rasio total dosis (mg) dan jumlah pemberian."""
import csv
from inspect import getsource
import hashlib
import json
from typing import NamedTuple
from functools import lru_cache
from siapkan_data import BERSIH, FOLDER
from statistics import median
from time import perf_counter_ns

META = json.loads((FOLDER / "ringkasan.json").read_text(encoding="utf-8"))
UKURAN = (50, 1000, 2500, 5000, 10000, 25000, 50000, 100000, 200000, META["resep"])
RONDE = 9
ULANG_SIMULASI = 10_000


def fpb_iteratif(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def fpb_rekursif(a, b):
    if b == 0:
        return a
    return fpb_rekursif(b, a % b)


def sederhanakan(a, b, metode):
    faktor = metode(a, b)
    return faktor, a // faktor, b // faktor


def simulasi(a, b):
    if not (1 <= a <= 10_000_000 and 1 <= b <= 10_000_000):
        raise ValueError("Masukkan bilangan bulat antara 1 dan 10.000.000.")
    hasil = sederhanakan(a, b, fpb_iteratif)
    if hasil != sederhanakan(a, b, fpb_rekursif):
        raise ArithmeticError("Hasil kedua algoritma berbeda.")
    # Gunakan pasangan yang sama agar satu putaran cukup lama untuk diukur.
    durasi = ukur([(a, b)] * ULANG_SIMULASI)
    # Median waktu satu putaran (ms) menjadi estimasi ns per penyederhanaan.
    waktu_ns = {metode: round(durasi[metode] * 1_000_000 / durasi["n"])
                for metode in ("iteratif", "rekursif")}
    langkah = []
    while b:
        langkah.append((a, b, a % b))
        a, b = b, a % b
    return {"hasil": hasil, "langkah": langkah, "waktu_ns": waktu_ns,
            "ronde": RONDE, "ulangan": durasi["n"]}


class Resep(NamedTuple):
    id: str
    pasien: str
    obat: str
    per_dosis: str
    per_hari: int
    hari: int
    dosis: int
    jumlah: int


@lru_cache(maxsize=1)
def baca_data():
    if hashlib.sha256(BERSIH.read_bytes()).hexdigest() != META["sha256_resep"]:
        raise ValueError("Data berubah. Jalankan py siapkan_data.py untuk menyiapkan ulang.")
    with BERSIH.open(encoding="utf-8", newline="") as f:
        rows = csv.reader(f)
        next(rows)
        return tuple(Resep(rx, pasien, obat, mg, int(kali), int(hari), int(a), int(b))
                     for rx, pasien, obat, mg, kali, hari, a, b in rows)


def tampil(row):
    return {"id": row.id, "obat": row.obat, "dosis": row.dosis, "jumlah": row.jumlah,
            "per_dosis": row.per_dosis, "hari": row.hari, "per_hari": row.per_hari,
            "hasil": sederhanakan(row.dosis, row.jumlah, fpb_iteratif)}


def halaman(data, kueri, halaman_ke):
    if halaman_ke < 0 or len(kueri) > 100:
        raise ValueError("Parameter halaman tidak valid.")
    q = kueri.strip().lower()
    cocok = [r for r in data if q in r.id.lower() or q in r.obat.lower()] if q else data
    awal = halaman_ke * 10
    return {"total": len(cocok), "data": [tampil(r) for r in cocok[awal:awal + 10]]}


def proses(pasangan, metode):
    for a, b in pasangan:
        sederhanakan(a, b, metode)


def ukur(pasangan):
    metode = (fpb_iteratif, fpb_rekursif)
    waktu = {fungsi: [] for fungsi in metode}
    for fungsi in metode:
        proses(pasangan, fungsi)  # Pemanasan, di luar blok yang diukur
    for ronde in range(RONDE):
        for fungsi in (metode if ronde % 2 == 0 else metode[::-1]):
            awal = perf_counter_ns()
            proses(pasangan, fungsi)
            durasi = perf_counter_ns() - awal
            waktu[fungsi].append(durasi / 1_000_000)
    return {"n": len(pasangan),
            "iteratif": median(waktu[fpb_iteratif]),
            "rekursif": median(waktu[fpb_rekursif])}


def uji(data, batas):
    if batas not in UKURAN or batas > len(data):
        raise ValueError("Jumlah baris tidak tersedia.")
    # Ambil N resep tanpa pengembalian. Kedua metode memakai input yang sama.
    pilihan = data[:batas]
    pasangan = [(r.dosis, r.jumlah) for r in pilihan]
    cocok = sum(sederhanakan(a, b, fpb_iteratif) == sederhanakan(a, b, fpb_rekursif)
                for a, b in pasangan)
    titik = []
    pasien, nilai = set(), set()
    awal = 0
    for i in range(1, 11):
        n = batas * i // 10
        hasil = ukur(pasangan[:n])
        pasien.update(r.pasien for r in pilihan[awal:n])
        nilai.update(pasangan[awal:n])
        hasil["pasien"], hasil["pasangan"] = len(pasien), len(nilai)
        awal = n
        titik.append(hasil)
    return {"titik": titik, "cocok": cocok, "ronde": RONDE, "sumber": len(data)}


def info(data):
    contoh = next(r for r in data if r.dosis % r.jumlah)
    return {"data": [tampil(contoh)] + [tampil(r) for r in data[:20] if r != contoh],
            "meta": META, "ukuran": list(UKURAN), "kode": [
                getsource(f) for f in (fpb_iteratif, fpb_rekursif, sederhanakan)]}
