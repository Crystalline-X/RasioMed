"""Jalankan dengan py -m unittest -v dari direktori proyek."""
import math
from decimal import Decimal
from algoritma import halaman, META
import unittest
from unittest.mock import patch
from random import Random

from algoritma import baca_data, fpb_iteratif, fpb_rekursif, sederhanakan, simulasi, uji


class TestEuclid(unittest.TestCase):
    def cek_rasio(self, a, b):
        faktor = math.gcd(a, b)
        for metode in (fpb_iteratif, fpb_rekursif):
            f, x, y = sederhanakan(a, b, metode)
            self.assertEqual(f, faktor)
            self.assertEqual(x * b, y * a)
            self.assertEqual(math.gcd(x, y), 1)

    def test_dataset(self):
        data = baca_data()
        self.assertEqual(len(data), 299579)
        self.assertEqual(len({r.id for r in data}), len(data))
        self.assertEqual(len({r.pasien for r in data[:91983]}), 91983)
        self.assertEqual(len({r.pasien for r in data}), META["pasien"])
        self.assertEqual(len({(r.dosis, r.jumlah) for r in data}), 71)
        for r in data:
            self.assertEqual(r.jumlah, r.hari * r.per_hari)
            self.assertEqual(r.dosis, Decimal(r.per_dosis) * r.jumlah)
            self.cek_rasio(r.dosis, r.jumlah)

    def test_batas_tanpa_pengulangan(self):
        with self.assertRaises(ValueError):
            uji(baca_data()[:50], 1000)

    def test_cari_dan_paginasi(self):
        data = baca_data()
        self.assertEqual(halaman(data, "", 1)["data"][0]["id"], data[10].id)
        self.assertEqual(len(halaman(data, "", 29957)["data"]), 9)
        baris = halaman(data, "RX-215168", 0)
        self.assertEqual(baris["total"], 1)
        self.assertEqual(baris["data"][0]["hasil"], (45, 25, 4))
        self.assertNotIn("pasien", baris["data"][0])

    def test_kasus_batas(self):
        for a, b in [(1, 1), (1, 100), (55, 89), (8, 8), (10_000_000, 1)]:
            self.cek_rasio(a, b)

    def test_acak(self):
        generator = Random(2026)
        for _ in range(1000):
            self.cek_rasio(generator.randint(1, 10**7), generator.randint(1, 10**7))

    def test_langkah(self):
        hasil = simulasi(3200, 12)
        self.assertEqual(hasil["hasil"], (4, 800, 3))
        self.assertEqual(hasil["langkah"], [(3200, 12, 8), (12, 8, 4), (8, 4, 0)])
        self.assertEqual(hasil["ronde"], 9)
        self.assertEqual(hasil["ulangan"], 10_000)
        self.assertGreater(min(hasil["waktu_ns"].values()), 0)

    @patch("algoritma.ukur")
    def test_waktu_per_penyederhanaan(self, ukur):
        ukur.return_value = {"n": 10_000, "iteratif": 1.703, "rekursif": 1.437}
        hasil = simulasi(1125, 180)
        ukur.assert_called_once_with([(1125, 180)] * 10_000)
        self.assertEqual(hasil["waktu_ns"], {"iteratif": 170, "rekursif": 144})
        self.assertEqual(hasil["hasil"], (45, 25, 4))

    def test_input_tidak_valid(self):
        for a, b in [(0, 1), (-1, 2), (1, 0), (1, 10_000_001)]:
            with self.assertRaises(ValueError):
                simulasi(a, b)
        with self.assertRaises(ValueError):
            uji(baca_data(), 999)

    def test_pengukuran(self):
        hasil = uji(baca_data(), 10000)
        self.assertEqual(hasil["cocok"], 10000)
        self.assertEqual([p["n"] for p in hasil["titik"]], list(range(1000, 10001, 1000)))
        for p in hasil["titik"]:
            self.assertEqual(p["pasien"], p["n"])
            self.assertGreater(min(p["iteratif"], p["rekursif"]), 0)
