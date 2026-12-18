"""Siapkan data RasioMed dari berkas medications.csv Kaggle versi 2."""
import argparse
import csv
import hashlib
import io
import json
import random
import zipfile
from collections import Counter
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen

FOLDER = Path(__file__).resolve().parent / "data"
MENTAH = FOLDER / "medications.csv"
BERSIH = FOLDER / "resep.csv"
REF = "sauryayan/synthetic-healthcare-records-and-financial-outcomes"
SUMBER = f"https://www.kaggle.com/datasets/{REF}/versions/2"
UNDUH = f"https://www.kaggle.com/api/v1/datasets/download/{REF}/medications.csv?datasetVersionNumber=2"
SHA256 = "01d2927acb846c2f7231b4d6bd6de25fa9504ac52816de9f00b45a65fc5a57e2"
JADWAL = {"daily": 1, "twice daily": 2, "three times daily": 3}


def siapkan(unduh=False):
    FOLDER.mkdir(exist_ok=True)
    if unduh:
        with urlopen(UNDUH, timeout=90) as response:
            raw = response.read()
        if raw.startswith(b"PK"):
            with zipfile.ZipFile(io.BytesIO(raw)) as arsip:
                raw = arsip.read("medications.csv")
    else:
        raw = MENTAH.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Berkas tidak cocok dengan medications.csv Kaggle versi 2.")
    if unduh:
        MENTAH.write_bytes(raw)

    hitung = Counter()
    resep = []
    unik = set()
    with MENTAH.open(encoding="utf-8-sig", newline="") as f:
        for nomor, r in enumerate(csv.DictReader(f), 1):
            hitung["mentah"] += 1
            if r["unit"] != "mg":
                hitung["unit_lain"] += 1
                continue
            kali = JADWAL.get(r["frequency"])
            if not kali:
                hitung["jadwal_lain"] += 1
                continue
            hari, dosis = int(r["duration_days"]), Decimal(r["dose"])
            jumlah = kali * hari
            total = dosis * jumlah
            if total != int(total):
                hitung["total_pecahan"] += 1
                continue
            if not (1 <= total <= 10_000_000 and 1 <= jumlah <= 10_000_000):
                raise ValueError(f"Input di luar batas pada rekaman {nomor}")
            # Bandingkan identitas resep, bukan hanya pasangan angka FPB.
            kunci = (r["patient_id"], r["medication"], r["start_date"], dosis, kali, hari)
            if kunci in unik:
                hitung["duplikat"] += 1
                continue
            unik.add(kunci)
            resep.append((f"RX-{nomor:06d}", r["patient_id"], r["medication"],
                          str(dosis), kali, hari, int(total), jumlah))
    del unik
    # Satu resep acak per pasien dahulu. Sisanya tetap bisa diuji satu kali.
    random.Random(2026).shuffle(resep)
    pertama, lainnya = {}, []
    for row in resep:
        if row[1] not in pertama:
            pertama[row[1]] = row
        else:
            lainnya.append(row)
    with BERSIH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["rx_id", "patient_id", "medication", "dose_mg",
                         "per_day", "duration_days", "total_dosage_mg", "frequency_count"])
        writer.writerows(pertama.values())
        writer.writerows(lainnya)
    meta = dict(hitung, resep=len(resep), pasien=len(pertama),
                pasangan=len({row[-2:] for row in resep}), sumber=SUMBER,
                sha256_csv=SHA256, sha256_resep=hashlib.sha256(BERSIH.read_bytes()).hexdigest())
    teks = json.dumps(meta, indent=2)
    (FOLDER / "ringkasan.json").write_text(teks + "\n", encoding="utf-8")
    print(teks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--unduh", action="store_true", help="Ambil CSV dari Kaggle versi 2")
    siapkan(parser.parse_args().unduh)
