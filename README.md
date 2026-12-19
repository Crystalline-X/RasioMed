# RasioMed

**Tugas Besar Analisis Kompleksitas Algoritma · Topik 97 · Kesehatan**

RasioMed membandingkan dua implementasi algoritma Euclid di Python untuk menyederhanakan rasio **total dosis (mg) terhadap jumlah pemberian**. Keduanya mencari faktor persekutuan terbesar (FPB atau GCD). Versi iteratif memakai perulangan `while`, sedangkan versi rekursif memanggil dirinya sendiri.

## Sumber data

Pengujian menggunakan [Healthcare Dataset versi 2 dari Prasad Patil di Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset/versions/2). Setiap baris mewakili satu catatan rawat inap sintetis.

| Keterangan | Jumlah |
| --- | ---: |
| Baris awal dalam `healthcare_dataset.csv` | 55.500 |
| Baris yang disisihkan karena identik di seluruh 15 kolom | 534 |
| **Catatan yang diuji** | **54.966** |
| Pasangan angka berbeda setelah simulasi | 41.005 |

**Asal angka simulasi.** Dataset mencantumkan nama obat serta tanggal masuk dan keluar rumah sakit. Karena kolom dosis dan frekuensi tidak tersedia, RasioMed membuat kedua angka tersebut untuk latihan FPB. Angka simulasi tidak dapat dijadikan acuan pengobatan.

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

Pilih **Topik 97 · Prasad Patil** di bagian atas halaman. Untuk melihat pengujian seluruh data, buka **Perbandingan** dan ubah batas awal 50.000 menjadi **54.966 data**.

| Menu | Yang bisa dilakukan |
| --- | --- |
| **Perbandingan** | Lihat grafik garis atau batang, tekan **Jalankan Uji** untuk mengukur ulang, lalu simpan hasil melalui **Unduh CSV**. |
| **Simulasi** | Ikuti langkah kedua metode, lihat waktu per penyederhanaan, lalu pilih **Uji ulang** untuk mengukur kembali pasangan yang sama. |
| **Dataset** | Cari ID catatan seperti `HC-00002` atau nama obat. Pilih **Simulasi** pada baris yang ingin diperiksa. |
| **Analisis** | Bandingkan kode Python, kompleksitas waktu, dan kebutuhan memori tambahan. |

### Contoh simulasi HC-00002

Pada catatan `HC-00002`, selisih tanggal masuk dan keluar adalah 6 hari. RasioMed memakai 6 hari sebagai durasi simulasi. Program menghasilkan total harian 826 mg dan frekuensi 3 kali per hari.

| Langkah | Perhitungan | Hasil |
| --- | --- | --- |
| Dosis total simulasi (a) | 826 × 6 | 4.956 mg |
| Jumlah pemberian simulasi (b) | 3 × 6 | 18 kali |
| Sisa pembagian pertama | `4956 % 18` | 6 |
| Sisa pembagian kedua | `18 % 6` | 0 |
| Pembagian kedua angka dengan FPB 6 | (4.956 ÷ 6) ∶ (18 ÷ 6) | **826 ∶ 3** |

Kedua metode menghitung sisa pembagian dua kali. Versi iteratif menjalankan **2 iterasi**. Versi rekursif melakukan **3 pemanggilan** karena panggilan terakhir, `fpb_rekursif(6, 0)`, langsung mengembalikan 6.

Rasio **826 ∶ 3** menyatakan perbandingan yang sama dengan **4.956 ∶ 18**. Jumlah pemberian dalam simulasi tetap 18 kali. Lama rawat hanya menentukan durasi contoh, tanpa menunjukkan jadwal pemberian obat yang sebenarnya.

### Waktu eksekusi di Simulasi

Pilih sampel atau masukkan dua bilangan bulat dari 1 sampai 10.000.000. Setelah pemanasan, program mengulang pasangan yang sama 10.000 kali per putaran untuk setiap metode. Urutan metode bergantian selama sembilan putaran. Program membagi median waktu putaran dengan 10.000 dan menampilkan perkiraan waktu per penyederhanaan dalam **nanodetik (ns)**.

Pada satu uji `HC-00002`, iteratif membutuhkan **458 ns** dan rekursif **481 ns**, selisih **23 ns**. Pengukuran mencakup penelusuran pasangan, pencarian FPB, dan pembagian kedua angka. Program membuat daftar langkah di luar waktu uji. Hasil bisa berubah saat diukur ulang.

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

Kedua metode menghasilkan FPB dan rasio yang sama pada seluruh 54.966 catatan. Dalam sesi ini, **iteratif lebih cepat pada 9 dari 10 ukuran data**. Pada 49.469 baris, rekursif lebih cepat 0,1441 ms.

Pada ukuran terbesar, waktu iteratif lebih singkat **2,2217 ms** atau **12,42%** dibandingkan waktu rekursif. Persentase ini dihitung dengan rumus `(17,8851 − 15,6634) ÷ 17,8851 × 100%`.

### Metode pengukuran

1. Program menguji sepuluh ukuran data dari 10% hingga 100% batas yang dipilih. Jumlah baris pada setiap titik dibulatkan ke bawah.
2. Kedua metode menerima N baris pertama dalam urutan yang sama. Setiap baris muncul sekali per metode dalam satu putaran. Program memeriksa kesamaan hasil sebelum mulai mengukur.
3. Setelah pemanasan, kedua metode bergantian mendapat giliran pertama selama sembilan putaran. Python memakai `perf_counter_ns()` untuk mengukur penelusuran data, pencarian FPB, dan dua pembagian bulat. Pembacaan CSV, validasi hasil, dan pembuatan grafik berlangsung di luar pengukuran.
4. Untuk setiap ukuran dan metode, program mengurutkan sembilan waktu lalu mengambil nilai kelima sebagai **median**. Dengan cara ini, satu putaran yang sangat lambat tidak banyak memengaruhi hasil.

### Kompleksitas kasus terburuk

Misalkan `a` adalah dosis total, `b` jumlah pemberian, `m = min(a, b)`, dan `M` nilai terbesar dari `m` pada N baris. Analisis ini menganggap operasi aritmetika bilangan bulat berbiaya konstan.

| Aspek | Iteratif | Rekursif |
| --- | --- | --- |
| Waktu per baris | O(log(min(a, b))) | O(log(min(a, b))) |
| Waktu untuk N baris | O(N log M) | O(N log M) |
| Ruang tambahan per baris | O(1) | O(log m) |

Versi iteratif memperbarui dua variabel. Versi rekursif menyimpan pemanggilan yang belum selesai dalam tumpukan pemanggilan (*call stack*). Biaya pemanggilan fungsi di Python dapat membuat waktu aktual berbeda meski kompleksitas waktunya sama.

### Mengapa grafik cenderung naik?

Pada 54.966 catatan simulasi, sebanyak 28.423 baris (51,71%) selesai dalam satu operasi sisa bagi, 18.525 baris memerlukan dua operasi, dan 8.018 baris memerlukan tiga operasi. Karena tiap baris hanya membutuhkan sedikit langkah, waktu total cenderung bertambah seiring jumlah baris. Untuk mencoba perhitungan yang lebih panjang, masukkan 89 dan 55 di menu **Simulasi**.

## Pengolahan data

1. Skrip membandingkan seluruh 15 kolom. Jika ada baris yang identik, skrip hanya menyimpan kemunculan pertama. Urutan sumber tetap sama.
2. Skrip menyimpan nama obat dari `Medication` dan menghitung lama rawat dari `Discharge Date` dikurangi `Date of Admission`. ID `HC-` mengikuti nomor baris sumber, mulai dari 1 setelah judul kolom.
3. Skrip membuat generator `random.Random(97)` sekali sebelum perulangan. Untuk tiap catatan, skrip memilih total harian 1–1.000 mg (`sim_mg_per_day`) dan frekuensi 1–4 kali per hari (`sim_times_per_day`). Nilai ini tidak bergantung pada nama obat, kondisi, atau identitas pasien. Menekan **Jalankan Uji** mempertahankan pasangan yang sama.
4. Skrip menyimpan [data olahan](data/healthcare.csv) dan [ringkasan pengolahan](data/healthcare.json). Nama pasien, dokter, dan rumah sakit tidak ikut disimpan. Saat membaca CSV, aplikasi mengalikan kedua parameter harian dengan lama rawat untuk membentuk pasangan angka yang diuji.

### Membentuk ulang dataset (opsional)

Repositori menyertakan CSV olahan. Untuk mengunduh CSV mentah langsung dari Kaggle dan membentuk ulang data, hentikan server lalu jalankan perintah berikut.

```powershell
py siapkan_data.py --unduh
```

Perintah ini mengunduh data ke `data/prasad22-v2.csv`. Jika berkas mentah sudah tersedia di lokasi tersebut, jalankan `py siapkan_data.py`. Skrip memeriksa SHA-256 sumber sebelum menulis ulang hasil. Setelah selesai, jalankan kembali server. Pada Linux atau macOS, ganti `py` dengan `python3`.

## Pengujian otomatis

```powershell
py -m unittest -v
```

Tes memeriksa hasil terhadap `math.gcd`, penghapusan duplikat, konsistensi simulasi, 1.000 pasangan acak, kasus batas, langkah dan waktu simulasi, pencarian, paginasi, serta pengukuran tanpa penggandaan baris di menu Perbandingan.

## Struktur proyek

| Berkas | Peran |
| --- | --- |
| [app.py](app.py) | Server HTTP lokal dan API untuk informasi, pencarian catatan, simulasi, dan pengukuran. |
| [algoritma.py](algoritma.py) | Implementasi Euclid, penyederhanaan rasio, pemuatan data, dan pengukuran waktu. |
| [siapkan_data.py](siapkan_data.py) | Unduhan Kaggle, validasi berkas, penghapusan duplikat, dan pembuatan parameter simulasi. |
| [test_algoritma.py](test_algoritma.py) | Tes otomatis dengan `unittest`. |
| [index.html](index.html), [style.css](style.css), [script.js](script.js) | Antarmuka, grafik SVG, interaksi pengguna, dan ekspor CSV. |
| [data/](data/) | Data siap pakai dan ringkasan pengolahan. |
| [assets/](assets/) | Logo RasioMed, font Inter, dan lisensi font. |

## Atribusi

Prasad Patil membagikan [Healthcare Dataset](https://www.kaggle.com/datasets/prasad22/healthcare-dataset) dengan lisensi CC0. Font Inter menggunakan [SIL Open Font License 1.1](assets/INTER-LICENSE.txt).
