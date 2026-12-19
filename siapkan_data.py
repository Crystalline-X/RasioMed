"""Siapkan data Topik 97 dan dataset pembanding dari dua CSV Kaggle versi 2."""
import argparse
import csv
import hashlib
import io
import json
import random
import zipfile
from collections import Counter
from datetime import date
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen

FOLDER = Path(__file__).resolve().parent / "data"
UTAMA = "prasad22"
PEMBANDING = "sauryayan"
SUMBER = {
    UTAMA: "prasad22/healthcare-dataset",
    PEMBANDING: "sauryayan/synthetic-healthcare-records-and-financial-outcomes",
}
SHA256 = {
    UTAMA: "d8c23c7dddaf0e1f5daf26182eb908c219d28a63bb574377c3ba6cb09be8a342",
    PEMBANDING: "01d2927acb846c2f7231b4d6bd6de25fa9504ac52816de9f00b45a65fc5a57e2",
}
MENTAH = {UTAMA: "prasad22-v2.csv", PEMBANDING: "medications.csv"}
BERSIH = {UTAMA: "healthcare.csv", PEMBANDING: "resep.csv"}
RINGKASAN = {UTAMA: "healthcare.json", PEMBANDING: "ringkasan.json"}
JADWAL = {"daily": 1, "twice daily": 2, "three times daily": 3}
SEED = 97


def ambil_csv(sumber, unduh):
    lokasi = FOLDER / MENTAH[sumber]
    if unduh:
        url = "https://www.kaggle.com/api/v1/datasets/download/" + SUMBER[sumber]
        nama = "healthcare_dataset.csv" if sumber == UTAMA else "medications.csv"
        if sumber == PEMBANDING:
            url += "/" + nama
        with urlopen(url + "?datasetVersionNumber=2", timeout=90) as response:
            raw = response.read()
        if raw.startswith(b"PK"):
            with zipfile.ZipFile(io.BytesIO(raw)) as arsip:
                raw = arsip.read(nama)
    else:
        raw = lokasi.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256[sumber]:
        raise ValueError(f"Berkas tidak cocok dengan {SUMBER[sumber]} versi 2.")
    if unduh:
        lokasi.write_bytes(raw)
    return lokasi


def siapkan_rawat(mentah, bersih):
    """Ambil obat dan lama rawat. Dua nilai harian hanya untuk simulasi FPB."""
    acak = random.Random(SEED)
    unik = set()
    pasangan = set()
    baris = []
    hitung = Counter()
    with mentah.open(encoding="utf-8-sig", newline="") as f:
        for nomor, r in enumerate(csv.DictReader(f), 1):
            hitung["mentah"] += 1
            # Bandingkan 15 kolom sebelum membuang data identitas.
            kunci = tuple(r.values())
            if kunci in unik:
                hitung["duplikat"] += 1
                continue
            unik.add(kunci)
            masuk = date.fromisoformat(r["Date of Admission"])
            keluar = date.fromisoformat(r["Discharge Date"])
            hari = (keluar - masuk).days
            if hari < 1 or not r["Medication"].strip():
                raise ValueError(f"Periksa tanggal atau nama obat di baris {nomor}.")
            # Parameter uji independen dari obat dan identitas pasien.
            mg_harian = acak.randint(1, 1000)
            kali = acak.randint(1, 4)
            pasangan.add((hari * mg_harian, hari * kali))
            baris.append((f"HC-{nomor:05d}", r["Medication"], hari, mg_harian, kali))
    with bersih.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["record_id", "medication", "stay_days",
                         "sim_mg_per_day", "sim_times_per_day"])
        writer.writerows(baris)
    return dict(hitung, catatan=len(baris), pasangan=len(pasangan), seed=SEED,
                simulasi=["sim_mg_per_day", "sim_times_per_day"])


def siapkan_resep(mentah, bersih):
    hitung = Counter()
    resep = []
    unik = set()
    with mentah.open(encoding="utf-8-sig", newline="") as f:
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
    with bersih.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["rx_id", "patient_id", "medication", "dose_mg",
                         "per_day", "duration_days", "total_dosage_mg", "frequency_count"])
        writer.writerows(pertama.values())
        writer.writerows(lainnya)
    return dict(hitung, resep=len(resep), pasien=len(pertama),
                pasangan=len({row[-2:] for row in resep}))


def siapkan(sumber=UTAMA, unduh=False):
    FOLDER.mkdir(exist_ok=True)
    mentah = ambil_csv(sumber, unduh)
    bersih = FOLDER / BERSIH[sumber]
    proses = siapkan_rawat if sumber == UTAMA else siapkan_resep
    meta = proses(mentah, bersih)
    meta["sumber"] = f"https://www.kaggle.com/datasets/{SUMBER[sumber]}/versions/2"
    meta["sha256_csv"] = SHA256[sumber]
    kunci = "sha256_healthcare" if sumber == UTAMA else "sha256_resep"
    meta[kunci] = hashlib.sha256(bersih.read_bytes()).hexdigest()
    teks = json.dumps(meta, indent=2)
    (FOLDER / RINGKASAN[sumber]).write_text(teks + "\n", encoding="utf-8")
    print(teks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sumber", choices=SUMBER, default=UTAMA)
    parser.add_argument("--unduh", action="store_true", help="Ambil CSV dari Kaggle versi 2")
    args = parser.parse_args()
    siapkan(args.sumber, args.unduh)
