# RasioMed

**Tugas Besar Analisis Kompleksitas Algoritma · Topik 97 · Kesehatan**

RasioMed menyederhanakan rasio dosis total (mg) terhadap frekuensi pengobatan (jumlah pemberian selama suatu periode). Aplikasi membandingkan dua cara menghitung **FPB / GCD dengan algoritma Euclid** di Python. Versi iteratif memakai perulangan `while`. Versi rekursif memanggil fungsi yang sama dengan pasangan angka baru. Kompleksitas waktu kasus terburuk keduanya adalah **O(log(min(a, b)))** per pasangan.

## Sumber data dan batasan

Pilihan di atas halaman berlaku untuk Perbandingan, Simulasi, Dataset, dan Analisis. Setiap pengujian menggunakan satu sumber.

| Pilihan | Sumber | Data yang diuji |
| --- | --- | --- |
| **Topik 97 · Prasad Patil** (utama) | [Healthcare Dataset di Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset) | 54.966 catatan rawat inap sintetis dengan parameter dosis dan frekuensi simulasi |
| **Pembanding · Sauryayan Ralhi** | [Healthcare Dataset: Patients, Costs, Outcomes](https://www.kaggle.com/datasets/sauryayan/synthetic-healthcare-records-and-financial-outcomes/versions/2) | 299.579 resep sintetis dengan dosis, frekuensi, dan durasi dari tabel sumber |

**Penting untuk interpretasi.** CSV Prasad Patil mencatat nama obat dan tanggal masuk serta keluar rumah sakit. Dari 15 kolomnya, tidak ada kolom dosis atau frekuensi. RasioMed menambahkan dua parameter simulasi untuk latihan FPB. Nilainya tidak mewakili resep pasien atau anjuran penggunaan obat. Untuk menguji angka yang tersedia langsung dalam data resep, pilih dataset pembanding.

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
| **Perbandingan** | Pilih batas jumlah baris, ganti tampilan grafik garis atau batang, lalu unduh tabel hasil dalam format CSV. Tombol **Jalankan Uji** mengukur ulang waktu pada ukuran yang sama. |
| **Simulasi** | Ikuti langkah kedua metode, lihat waktu per penyederhanaan, lalu pilih **Uji ulang** untuk mengukur kembali pasangan angka yang sama. |
| **Dataset** | Cari ID catatan, ID resep, atau nama obat. Pilih **Simulasi** pada baris yang ingin diperiksa. |
| **Analisis** | Bandingkan kode Python, kompleksitas waktu, dan kebutuhan memori tambahan. |

### Waktu eksekusi di Simulasi

Pilih sampel atau masukkan dua bilangan bulat dari 1 sampai 10.000.000. Setelah pemanasan, setiap metode menyederhanakan pasangan yang sama 10.000 kali per putaran selama sembilan putaran. Metode yang berjalan lebih dahulu bergantian. Program membagi median durasi putaran dengan 10.000 dan membulatkan hasil ke nanodetik (ns) per penyederhanaan.

Waktu mencakup penelusuran pasangan, pencarian FPB, dan pembagian kedua bilangan. Pembuatan daftar langkah berada di luar pengukuran. Metode dengan waktu lebih rendah ditandai lebih cepat untuk uji tersebut. Jika angkanya sama setelah pembulatan, hasilnya seri. Selisih kecil bisa berubah saat diuji ulang. Di menu Perbandingan, waktu dalam milidetik berlaku untuk satu kumpulan baris berbeda.

### Contoh Topik 97 dari catatan HC-00002

Pada menu **Dataset**, cari `HC-00002` lalu klik **Simulasi**. Nama obat dan selisih tanggal rawat selama 6 hari berasal dari CSV. Angka 826 mg per hari dan 3 kali per hari adalah parameter simulasi yang dibuat terpisah dari nama obat.

| Langkah | Perhitungan | Hasil |
| --- | --- | --- |
| Dosis total simulasi (a) | 826 × 6 | 4.956 mg |
| Jumlah pemberian simulasi (b) | 3 × 6 | 18 kali |
| Sisa pembagian pertama | `4956 % 18` | 6 |
| Sisa pembagian kedua | `18 % 6` | 0 |
| Pembagian kedua angka dengan FPB 6 | (4.956 ÷ 6) ∶ (18 ÷ 6) | **826 ∶ 3** |

Lama rawat dipakai sebagai durasi uji. Karena faktor hari sama di kedua sisi, rasio sederhana setara dengan rasio dua angka harian. Lama rawat tidak membuktikan berapa lama obat diberikan.

### Contoh pembanding dari resep RX-215168

Pilih **Pembanding · Sauryayan Ralhi** dan cari `RX-215168` di menu **Dataset**. Resep sintetis ini mencatat Carvedilol 6,25 mg per pemberian, dua kali sehari selama 90 hari.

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

Sumbu horizontal menunjukkan jumlah baris, sedangkan sumbu vertikal menunjukkan median waktu dalam milidetik. Garis hijau mewakili iteratif dan garis ungu mewakili rekursif. Pada ukuran yang sama, nilai lebih rendah berarti waktu eksekusi lebih singkat.

Contoh satu sesi pengujian **Topik 97** pada Python 3.14 di Windows, dengan batas 54.966 catatan dan sembilan putaran per ukuran. Hasil waktu dapat berubah saat diuji ulang.

| Jumlah catatan | Iteratif (ms) | Rekursif (ms) |
| ---: | ---: | ---: |
| 5.496 | 1,6802 | 1,9495 |
| 10.993 | 3,2699 | 3,7119 |
| 16.489 | 4,5407 | 5,3362 |
| 21.986 | 6,4046 | 7,1648 |
| 27.483 | 7,6731 | 8,7096 |
| 32.979 | 9,4058 | 10,4744 |
| 38.476 | 10,6945 | 12,2184 |
| 43.972 | 12,0728 | 13,9112 |
| 49.469 | 16,1186 | 15,9745 |
| 54.966 | 15,6634 | 17,8851 |

Pada 54.966 baris, hasil FPB dan rasio cocok di seluruh baris. Waktu iteratif lebih singkat 2,2217 ms. Pada 49.469 baris, rekursif sedikit lebih cepat. Selisih waktu satu sesi tidak menjamin urutan yang sama pada uji lain.

### Metode pengukuran

1. Aplikasi memakai batas awal 50.000 baris. Setiap pengujian mencakup sepuluh ukuran, masing-masing 10% sampai 100% dari batas pilihan, dengan pembulatan ke bawah.
2. Kedua metode menerima N baris pertama dalam urutan yang sama. Setiap baris muncul sekali per metode dalam satu putaran. Program memeriksa kesamaan hasil sebelum mulai mengukur.
3. Setelah pemanasan, kedua metode bergantian mendapat giliran pertama selama sembilan putaran. Python memakai `perf_counter_ns()` untuk mengukur penelusuran data, pencarian FPB, dan dua pembagian bulat. Pembacaan CSV, validasi hasil, dan pembuatan grafik berlangsung di luar pengukuran.
4. Untuk setiap ukuran dan metode, aplikasi mengambil nilai tengah dari sembilan waktu. Hasil **Unduh CSV** juga memuat jumlah pasangan angka berbeda, selisih waktu, tautan Kaggle, dan asal dosis serta frekuensi. Kolom jumlah pasien hanya terisi untuk pembanding karena data utama tidak menyediakan ID pasien.

### Kompleksitas kasus terburuk

Misalkan `a` adalah dosis total, `b` jumlah pemberian, `m = min(a, b)`, dan `M` nilai terbesar dari `m` pada N baris. Analisis ini menganggap operasi aritmetika bilangan bulat berbiaya konstan.

| Aspek | Iteratif | Rekursif |
| --- | --- | --- |
| Waktu per baris | O(log(min(a, b))) | O(log(min(a, b))) |
| Waktu untuk N baris | O(N log M) | O(N log M) |
| Ruang tambahan per baris | O(1) | O(log m) |

Versi iteratif memperbarui dua variabel. Versi rekursif menyimpan pemanggilan yang belum selesai dalam tumpukan pemanggilan (*call stack*). Biaya pemanggilan fungsi di Python dapat membuat waktu aktual berbeda meski kompleksitas waktunya sama.

**Batasan pengujian.** Pada Topik 97 terdapat 41.005 pasangan angka berbeda. Dataset pembanding hanya memiliki 71 pasangan berbeda. Sebanyak 298.393 resep selesai dalam satu operasi modulo karena dosis total habis dibagi jumlah pemberian. Grafik terutama menunjukkan pengaruh banyaknya resep. Untuk mencoba rekursi yang lebih dalam, masukkan 89 dan 55 pada menu Simulasi.

## Pengolahan data

### Topik 97

[Healthcare Dataset versi 2](https://www.kaggle.com/datasets/prasad22/healthcare-dataset/versions/2) berisi 55.500 baris dalam `healthcare_dataset.csv`. Skrip pengolahan melakukan langkah berikut.

1. Bandingkan seluruh 15 kolom dan pertahankan kemunculan pertama tiap baris. Sebanyak 534 duplikat identik dikeluarkan, sehingga ada 54.966 catatan. Urutan asli tetap dipertahankan.
2. Simpan nama obat dari `Medication` dan hitung lama rawat dari `Discharge Date` dikurangi `Date of Admission`. ID `HC-` mengikuti nomor baris sumber mulai 1 setelah judul kolom. Satu baris mewakili satu catatan, dan satu pasien dapat memiliki beberapa catatan.
3. Untuk setiap baris tersisa, gunakan `random.Random(97)` dengan satu inisialisasi sebelum perulangan. Ambil bilangan bulat dari 1–1.000 untuk `sim_mg_per_day` dan 1–4 untuk `sim_times_per_day`. Rentang ini adalah pilihan pengujian matematika. Parameter tidak bergantung pada kondisi, obat, atau identitas pasien. Menekan **Jalankan Uji** tidak mengacak ulang angkanya.
4. Simpan hasil dalam [data/healthcare.csv](data/healthcare.csv) dan statistik beserta SHA-256 dalam [data/healthcare.json](data/healthcare.json). Kolom nama pasien, dokter, dan rumah sakit tidak ikut disimpan. Saat aplikasi membaca CSV, kedua parameter harian dikalikan dengan lama rawat untuk membentuk pasangan FPB.

### Dataset pembanding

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

Perintah di atas mengunduh sumber utama ke `data/prasad22-v2.csv`. Untuk memproses ulang pembanding, jalankan `py siapkan_data.py --sumber sauryayan --unduh`. Jika berkas mentah yang sesuai sudah ada, hilangkan `--unduh`. Skrip memeriksa SHA-256 sumber sebelum menulis ulang berkas hasil. Setelah selesai, jalankan kembali server. Pada Linux atau macOS, ganti `py` dengan `python3`.

## Pengujian otomatis

```powershell
py -m unittest -v
```

Tes memeriksa hasil terhadap `math.gcd`, penghapusan duplikat, konsistensi simulasi, pemisahan dan perhitungan kedua sumber, 1.000 pasangan acak, kasus batas, langkah dan waktu simulasi, pencarian dan paginasi, serta pengukuran tanpa penggandaan resep di menu Perbandingan.

## Struktur proyek

| Berkas | Peran |
| --- | --- |
| [app.py](app.py) | Server HTTP lokal dan API untuk informasi, pencarian resep, simulasi, dan pengukuran. |
| [algoritma.py](algoritma.py) | Implementasi Euclid, penyederhanaan rasio, pemuatan kedua sumber, dan pengukuran waktu. |
| [siapkan_data.py](siapkan_data.py) | Unduhan Kaggle, validasi berkas, dan penyaringan data serta pembuatan parameter simulasi. |
| [test_algoritma.py](test_algoritma.py) | Tes otomatis dengan `unittest`. |
| [index.html](index.html), [style.css](style.css), [script.js](script.js) | Antarmuka, grafik SVG, interaksi pengguna, dan ekspor CSV. |
| [data/](data/) | Data siap pakai, ringkasan pengolahan, dan lisensi dataset. |
| [assets/](assets/) | Logo RasioMed, font Inter, dan lisensi font. |

## Atribusi

Prasad Patil membagikan [Healthcare Dataset](https://www.kaggle.com/datasets/prasad22/healthcare-dataset) dengan lisensi CC0. Dataset pembanding menggunakan [Apache License 2.0](data/LICENSE-2.0.txt) sebagaimana tercantum pada halaman Kaggle. RasioMed menyaring dan mengurutkan ulang data, menambahkan ID resep, serta menghitung total dosis dan jumlah pemberian. Font Inter menggunakan [SIL Open Font License 1.1](assets/INTER-LICENSE.txt).
