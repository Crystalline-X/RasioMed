# RasioMed

**Tugas Besar Analisis Kompleksitas Algoritma**

RasioMed adalah aplikasi web lokal yang membandingkan dua cara mencari faktor persekutuan terbesar (FPB) dengan algoritma Euclid di Python. Versi **iteratif** memakai perulangan `while`, sedangkan versi **rekursif** memanggil fungsi yang sama dengan pasangan angka baru.

Studi kasusnya adalah menyederhanakan rasio dosis total terhadap jumlah pemberian obat. Aplikasi menguji kedua versi dengan **299.579 resep dari 91.983 pasien sintetis** dan menampilkan waktu eksekusinya dalam grafik.

## Menjalankan aplikasi

Siapkan Python 3.11 atau lebih baru dan browser dengan JavaScript aktif. Aplikasi memakai pustaka standar Python. Repositori sudah menyertakan data siap pakai dan font lokal, sehingga tidak perlu memasang paket dengan `pip` atau mengunduh data untuk menjalankan aplikasi.

**Windows**

```powershell
git clone https://github.com/Crystalline-X/RasioMed.git
cd RasioMed
py app.py --open
```

**Linux atau macOS**

```bash
git clone https://github.com/Crystalline-X/RasioMed.git
cd RasioMed
python3 app.py --open
```

Jika memakai ZIP, ekstrak arsip dan jalankan perintah terakhir dari folder yang berisi `app.py`. Buka [127.0.0.1:5050](http://127.0.0.1:5050/) jika browser tidak terbuka otomatis. Tekan **Ctrl+C** di terminal server untuk berhenti.

Di VS Code, buka folder proyek dan jalankan konfigurasi **Buka RasioMed** dengan **Ctrl+F5**. Gunakan server Python agar halaman dapat mengakses perhitungan melalui API. Jika port 5050 terpakai, jalankan `py app.py --port 5051 --open`.

## Mencoba RasioMed

| Menu | Yang bisa dilakukan |
| --- | --- |
| **Perbandingan** | Pilih batas jumlah resep, ganti tampilan grafik garis atau batang, lalu unduh tabel hasil dalam format CSV. Tombol **Jalankan Uji** mengukur ulang waktu pada ukuran yang sama. |
| **Simulasi** | Ikuti langkah kedua metode, lihat waktu per penyederhanaan, lalu pilih **Uji ulang** untuk mengukur kembali pasangan angka yang sama. |
| **Dataset** | Cari ID resep atau nama obat. Pilih **Simulasi** pada baris yang ingin diperiksa. |
| **Analisis** | Bandingkan kode Python, kompleksitas waktu, dan kebutuhan memori tambahan. |

### Waktu eksekusi di Simulasi

Pilih resep atau masukkan dua bilangan bulat dari 1 sampai 10.000.000. Setelah pemanasan, setiap metode menyederhanakan pasangan yang sama 10.000 kali per putaran selama sembilan putaran. Metode yang berjalan lebih dahulu bergantian. Program membagi median durasi putaran dengan 10.000 dan membulatkan hasil ke nanodetik (ns) per penyederhanaan.

Waktu mencakup penelusuran pasangan, pencarian FPB, dan pembagian kedua bilangan. Pembuatan daftar langkah berada di luar pengukuran. Metode dengan waktu lebih rendah ditandai lebih cepat untuk uji tersebut. Jika angkanya sama setelah pembulatan, hasilnya seri. Selisih kecil bisa berubah saat diuji ulang. Di menu Perbandingan, waktu dalam milidetik berlaku untuk satu kumpulan resep berbeda.

### Contoh dari resep RX-215168

Pada menu **Dataset**, cari `RX-215168`. Resep sintetis ini mencatat Carvedilol 6,25 mg per pemberian, dua kali sehari selama 90 hari.

| Langkah | Perhitungan | Hasil |
| --- | --- | --- |
| Jumlah pemberian terjadwal | 2 × 90 | 180 kali |
| Dosis total terjadwal | 6,25 × 180 | 1.125 mg |
| Sisa pembagian pertama | `1125 % 180` | 45 |
| Sisa pembagian kedua | `180 % 45` | 0 |
| Penyederhanaan dengan FPB 45 | (1.125 ÷ 45) ∶ (180 ÷ 45) | **25 ∶ 4** |

Kedua fungsi menghitung sisa pembagian dua kali. Versi iteratif menjalankan dua iterasi. Versi rekursif melakukan tiga pemanggilan karena panggilan terakhir memeriksa bahwa pembagi sudah nol.

Rasio ini hanya menyatakan perbandingan matematis berdasarkan jadwal resep sintetis. Data tidak menunjukkan berapa kali pasien benar-benar mengonsumsi obat. Aplikasi ini untuk pembelajaran algoritma.

## Cara membaca grafik

Sumbu horizontal menunjukkan jumlah resep, sedangkan sumbu vertikal menunjukkan median waktu dalam milidetik. Garis hijau mewakili iteratif dan garis ungu mewakili rekursif. Pada ukuran yang sama, nilai lebih rendah berarti waktu eksekusi lebih singkat.

Berikut sebagian hasil dari satu pengujian di laptop pengembangan. Waktu dapat berubah ketika pengujian diulang.

| Jumlah resep | Iteratif (ms) | Rekursif (ms) |
| ---: | ---: | ---: |
| 29.957 | 4,01 | 4,46 |
| 89.873 | 11,93 | 13,27 |
| 149.789 | 19,71 | 22,12 |
| 209.705 | 27,81 | 31,13 |
| 299.579 | 39,80 | 44,51 |

Pada titik terakhir, iteratif memerlukan waktu **4,71 ms lebih singkat**. Penghematan relatif terhadap rekursif adalah `(44,51 − 39,80) / 44,51 × 100%`, sekitar **10,58%**.

### Metode pengukuran

1. Aplikasi memakai batas awal 50.000 resep. Setiap pengujian mencakup sepuluh ukuran, masing-masing 10% sampai 100% dari batas pilihan, dengan pembulatan ke bawah.
2. Kedua metode menerima N resep pertama dalam urutan yang sama. Setiap resep muncul sekali per metode dalam satu putaran. Program memeriksa kesamaan hasil sebelum mulai mengukur.
3. Setelah pemanasan, kedua metode bergantian mendapat giliran pertama selama sembilan putaran. Python memakai `perf_counter_ns()` untuk mengukur penelusuran data, pencarian FPB, dan dua pembagian bulat. Pembacaan CSV, validasi hasil, dan pembuatan grafik berlangsung di luar pengukuran.
4. Untuk setiap ukuran dan metode, aplikasi mengambil nilai tengah dari sembilan waktu. Hasil **Unduh CSV** juga memuat jumlah pasien, jumlah pasangan angka berbeda, selisih waktu, dan tautan sumber.

### Kompleksitas kasus terburuk

Misalkan `a` adalah dosis total, `b` jumlah pemberian, `m = min(a, b)`, dan `M` nilai terbesar dari `m` pada N resep. Analisis ini menganggap operasi aritmetika bilangan bulat berbiaya konstan.

| Aspek | Iteratif | Rekursif |
| --- | --- | --- |
| Waktu per resep | O(log m) | O(log m) |
| Waktu untuk N resep | O(N log M) | O(N log M) |
| Ruang tambahan per resep | O(1) | O(log m) |

Versi iteratif memperbarui dua variabel. Versi rekursif menyimpan pemanggilan yang belum selesai dalam tumpukan pemanggilan (*call stack*). Biaya pemanggilan fungsi di Python dapat membuat waktu aktual berbeda meski kompleksitas waktunya sama.

**Batasan pengujian.** Seluruh resep menghasilkan 71 pasangan angka berbeda. Sebanyak 298.393 resep selesai dalam satu operasi modulo karena dosis total habis dibagi jumlah pemberian. Grafik terutama menunjukkan pengaruh banyaknya resep. Untuk mencoba rekursi yang lebih dalam, masukkan 89 dan 55 pada menu Simulasi.

## Sumber dan pengolahan data

Sauryayan Ralhi mengunggah [Healthcare Dataset: Patients, Costs, Outcomes, versi 2](https://www.kaggle.com/datasets/sauryayan/synthetic-healthcare-records-and-financial-outcomes/versions/2) ke Kaggle dan mencantumkan Sergey Nefedov sebagai sumber awal. RasioMed mengolah tabel `medications.csv` menjadi [data/resep.csv](data/resep.csv). ID `RX-215168` merujuk ke rekaman ke-215.168 setelah judul kolom pada file sumber.

| Tahap penyaringan berurutan | Jumlah baris |
| --- | ---: |
| Data awal | 364.174 |
| Keluar karena satuan selain mg | 53.340 |
| Keluar karena jadwal selain satu, dua, atau tiga kali sehari | 11.036 |
| Keluar karena total dosis dalam mg masih pecahan | 218 |
| Keluar karena resep duplikat | 1 |
| **Resep yang memenuhi syarat** | **299.579** |

Skrip mengubah `daily`, `twice daily`, dan `three times daily` menjadi 1, 2, dan 3 kali sehari. Skrip memakai `Decimal` agar dosis pecahan tetap presisi. Pemeriksaan duplikat memakai ID pasien, nama obat, tanggal mulai, dosis per pemberian, jadwal, dan durasi.

Skrip mengacak urutan dengan seed `2026`, lalu menempatkan satu resep per pasien pada 91.983 baris pertama. Setelah itu, pasien bisa muncul lagi dengan resep berbeda. [Ringkasan pengolahan](data/ringkasan.json) mencatat jumlah data pada setiap tahap dan SHA-256 kedua CSV.

### Membentuk ulang dataset (opsional)

Repositori menyertakan CSV olahan. Untuk mengunduh CSV mentah langsung dari Kaggle dan membentuk ulang data, hentikan server lalu jalankan perintah berikut.

```powershell
py siapkan_data.py --unduh
```

Jika `data/medications.csv` versi 2 sudah tersedia secara lokal, cukup jalankan `py siapkan_data.py`. Skrip memeriksa SHA-256 sumber sebelum menulis ulang berkas hasil. Setelah selesai, jalankan kembali server. Pada Linux atau macOS, ganti `py` dengan `python3`.

## Pengujian otomatis

```powershell
py -m unittest -v
```

Tes memeriksa hasil terhadap `math.gcd`, perhitungan seluruh resep, 1.000 pasangan acak, kasus batas, langkah dan waktu simulasi, pencarian dan paginasi, serta pengukuran tanpa penggandaan resep di menu Perbandingan.

## Struktur proyek

| Berkas | Peran |
| --- | --- |
| [app.py](app.py) | Server HTTP lokal dan API untuk informasi, pencarian resep, simulasi, dan pengukuran. |
| [algoritma.py](algoritma.py) | Implementasi Euclid, penyederhanaan rasio, pemuatan resep, dan pengukuran waktu. |
| [siapkan_data.py](siapkan_data.py) | Unduhan Kaggle, validasi berkas, dan penyaringan resep. |
| [test_algoritma.py](test_algoritma.py) | Tes otomatis dengan `unittest`. |
| [index.html](index.html), [style.css](style.css), [script.js](script.js) | Antarmuka, grafik SVG, interaksi pengguna, dan ekspor CSV. |
| [data/](data/) | Data siap pakai, ringkasan pengolahan, dan lisensi dataset. |
| [assets/](assets/) | Logo RasioMed, font Inter, dan lisensi font. |

## Atribusi

Dataset menggunakan [Apache License 2.0](data/LICENSE-2.0.txt) sebagaimana tercantum pada halaman Kaggle. RasioMed menyaring dan mengurutkan ulang data, menambahkan ID resep, serta menghitung total dosis dan jumlah pemberian. Font Inter menggunakan [SIL Open Font License 1.1](assets/INTER-LICENSE.txt).
