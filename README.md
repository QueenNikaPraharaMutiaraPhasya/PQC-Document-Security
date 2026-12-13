# PQC Document Security

**Implementasi Post-Quantum Digital Signature Menggunakan Algoritma ML-DSA-44 untuk Verifikasi Keaslian dan Integritas Dokumen Digital**

## 1. Gambaran Umum Proyek

PQC Document Security merupakan aplikasi web lokal berbasis Python dan Streamlit yang mengimplementasikan algoritma tanda tangan digital pascakuantum **ML-DSA-44 (Module-Lattice-Based Digital Signature Algorithm)**.

ML-DSA merupakan algoritma tanda tangan digital yang telah distandardisasi oleh National Institute of Standards and Technology (NIST) melalui standar FIPS 204.

Aplikasi ini dikembangkan untuk membantu pengguna melakukan penandatanganan digital dan memverifikasi keaslian serta integritas dokumen digital.

**Fitur utama:**
- Membuat pasangan kunci digital (Public Key dan Private Key).
- Menandatangani dokumen digital berformat TXT dan PDF.
- Menghasilkan file tanda tangan digital terpisah (`.sig`).
- Memverifikasi keaslian dan integritas dokumen.
- Menampilkan informasi dokumen dan fingerprint SHA-256.

**Catatan:** Aplikasi ini mengimplementasikan tanda tangan digital, bukan enkripsi. Dokumen tidak disembunyikan atau dienkripsi.

## 2. Fitur Aplikasi

### A. Key Generation (Pembuatan Kunci)

Menghasilkan sepasang kunci menggunakan algoritma ML-DSA-44.

| Komponen | Ukuran |
|---|---:|
| Public Key | 1.312 byte |
| Private Key | 2.560 byte |
| Signature | 2.420 byte |

- Private Key digunakan untuk membuat tanda tangan digital dan harus dijaga kerahasiaannya.
- Public Key digunakan untuk memverifikasi tanda tangan digital dan dapat dibagikan kepada pihak lain.

### B. Digital Signing (Penandatanganan Digital)

Pengguna dapat:
1. Mengunggah dokumen TXT atau PDF.
2. Memasukkan Private Key.
3. Menjalankan proses penandatanganan.
4. Mengunduh file tanda tangan digital (`.sig`).

Tanda tangan menggunakan metode detached signature, sehingga file tanda tangan disimpan terpisah dari dokumen aslinya.

### C. Verification (Verifikasi)

Pengguna mengunggah:
- Dokumen asli atau dokumen yang ingin diperiksa.
- File tanda tangan digital (`.sig`).
- Public Key.

Sistem akan memverifikasi tanda tangan menggunakan ML-DSA-44.

Hasil verifikasi:
- **VALID:** Tanda tangan berhasil diverifikasi.
- **INVALID:** Verifikasi gagal, misalnya karena dokumen dimodifikasi, signature tidak sesuai, atau Public Key salah.

## 3. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Membangun antarmuka aplikasi web |
| liboqs-python | Menghubungkan Python dengan Open Quantum Safe |
| liboqs | Implementasi algoritma kriptografi pascakuantum |
| Matplotlib | Membuat visualisasi hasil benchmark |
| Git | Mengelola versi kode |
| GitHub | Menyimpan kode dan mendukung kolaborasi |

## 4. Struktur Proyek

```text
PQC-Document-Security/
│
├── app.py
├── crypto_service.py
│
├── test_crypto_service.py
├── test_mldsa.py
├── test_validation.py
│
├── benchmark.py
├── benchmark_document_sizes.py
├── benchmark_document_sizes.csv
├── benchmark_document_sizes_summary.csv
│
├── visualize_benchmark.py
├── grafik_signing.png
├── grafik_verification.png
├── grafik_perbandingan.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Fungsi File Utama

| File | Fungsi |
|---|---|
| `app.py` | Antarmuka utama aplikasi Streamlit |
| `crypto_service.py` | Implementasi fungsi ML-DSA: pembuatan kunci, signing, dan verification |
| `test_crypto_service.py` | Pengujian fungsi utama kriptografi |
| `test_mldsa.py` | Pengujian implementasi ML-DSA |
| `test_validation.py` | Pengujian validasi input |
| `benchmark.py` | Pengukuran performa operasi ML-DSA |
| `benchmark_document_sizes.py` | Pengukuran performa berdasarkan ukuran dokumen |
| `visualize_benchmark.py` | Pembuatan grafik hasil benchmark |
| `requirements.txt` | Daftar library yang dibutuhkan |
| `.gitignore` | Mengatur file yang tidak boleh dimasukkan ke Git |

## 5. Persiapan Instalasi

Sebelum menjalankan proyek, pastikan komputer telah memiliki:

1. Python 64-bit.
2. Git.
3. CMake.
4. Visual Studio Build Tools atau Visual Studio Community dengan komponen **Desktop development with C++**, jika diperlukan untuk kompilasi library.
5. VS Code (disarankan).

Unduh perangkat lunak melalui situs resmi:

- [Python](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)
- [CMake](https://cmake.org/download/)
- [Visual Studio](https://visualstudio.microsoft.com/)

**Lingkungan pengembangan awal:** Python 3.14.5 64-bit, Git 2.45.1, CMake 4.5.1, dan Visual Studio Community 2026.

## 6. Panduan Instalasi Proyek

### Langkah 1 — Clone Repository

Buka terminal PowerShell atau terminal VS Code.

Jalankan:

```powershell
git clone https://github.com/QueenNikaPraharaMutiaraPhasya/PQC-Document-Security.git
```

Masuk ke folder proyek:

```powershell
cd PQC-Document-Security
```

Jika repository bersifat Private, pastikan akun GitHub sudah mendapatkan akses sebagai collaborator.

### Langkah 2 — Membuat Virtual Environment

Virtual environment digunakan agar library proyek terpisah dari instalasi Python lainnya.

Jalankan:

```powershell
python -m venv .venv
```

Aktifkan virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika berhasil, terminal akan menampilkan awalan:

```text
(.venv) PS ...
```

Jika muncul pesan bahwa eksekusi script diblokir, jalankan:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Kemudian aktifkan kembali virtual environment.

### Langkah 3 — Memperbarui pip

Jalankan:

```powershell
python -m pip install --upgrade pip
```

### Langkah 4 — Menginstal Dependency

Pastikan virtual environment masih aktif.

Jalankan:

```powershell
pip install -r requirements.txt
```

Library yang digunakan dalam proyek:

```text
streamlit==1.68.0
liboqs-python==0.17.0
matplotlib
```

**Perhatian:** Instalasi `liboqs-python` mungkin membutuhkan waktu lebih lama karena berkaitan dengan library native liboqs. Pada beberapa lingkungan Windows, proses instalasi dapat memerlukan CMake dan compiler C++.

### Langkah 5 — Memeriksa Instalasi

Periksa versi Python:

```powershell
python --version
```

Periksa Streamlit:

```powershell
streamlit --version
```

Periksa liboqs-python:

```powershell
pip show liboqs-python
```

Jika semua dependency sudah terpasang, lanjutkan ke tahap pengujian.

## 7. Pengujian Aplikasi

Sebelum menjalankan aplikasi, lakukan pengujian backend.

Jalankan setiap perintah berikut secara terpisah:

**A. Pengujian fungsi utama**

```powershell
python test_crypto_service.py
```

**B. Pengujian implementasi ML-DSA**

```powershell
python test_mldsa.py
```

**C. Pengujian validasi input**

```powershell
python test_validation.py
```

Pengujian mencakup:
- Pembuatan pasangan kunci.
- Penandatanganan dokumen.
- Verifikasi dokumen asli.
- Penolakan dokumen yang dimodifikasi.
- Penolakan public key yang salah.
- Penolakan signature yang dimodifikasi.
- Penanganan input kosong dan ukuran kunci yang tidak sesuai.

Pastikan semua pengujian berhasil sebelum melanjutkan.

## 8. Menjalankan Aplikasi

Jika instalasi dan pengujian berhasil, jalankan:

```powershell
streamlit run app.py
```

Streamlit akan menjalankan server lokal.

Biasanya aplikasi dapat diakses melalui:

```text
http://localhost:8501
```

Jika browser tidak terbuka secara otomatis, salin alamat tersebut ke browser.

## 9. Menjalankan Benchmark

Proyek menyediakan pengujian performa algoritma.

### A. Benchmark Operasi Dasar

```powershell
python benchmark.py
```

Mengukur waktu:
- Key Generation.
- Digital Signing.
- Signature Verification.

### B. Benchmark Berdasarkan Ukuran Dokumen

```powershell
python benchmark_document_sizes.py
```

Ukuran dokumen yang diuji:
- 1 KB.
- 100 KB.
- 1 MB.

Hasil pengujian disimpan dalam file CSV.

### C. Membuat Grafik Benchmark

```powershell
python visualize_benchmark.py
```

Script menghasilkan visualisasi:
- `grafik_signing.png`
- `grafik_verification.png`
- `grafik_perbandingan.png`

**Catatan:** Pengujian ukuran dokumen menggunakan data sintetis berupa pengulangan byte, bukan dokumen TXT atau PDF nyata. Benchmark tidak memasukkan waktu pembacaan file dan parsing PDF.

## 10. Hasil Pengujian Awal

Berikut beberapa hasil pengujian yang telah diperoleh pada komputer pengembang awal.

### Pengujian Keamanan

| Skenario | Hasil |
|---|---|
| Dokumen asli | VALID |
| Dokumen dimodifikasi | INVALID |
| Public Key salah | INVALID |
| Signature dimodifikasi | INVALID |
| Signature A digunakan untuk dokumen B | INVALID |

**Status:** ALL TESTS PASSED.

### Benchmark Ukuran Dokumen

| Ukuran Dokumen | Signing (Mean) | Verification (Mean) |
|---|---:|---:|
| 1 KB | 2,7857 ms | 0,7464 ms |
| 100 KB | 4,8907 ms | 2,5554 ms |
| 1 MB | 33,1811 ms | 28,4110 ms |

Hasil tersebut merupakan pengukuran pada lingkungan pengembangan awal. Waktu eksekusi dapat berbeda pada komputer lain.

## 11. Panduan Kolaborasi GitHub

Pengembangan frontend dilakukan melalui branch terpisah agar branch utama (`main`) tetap terjaga.

### Langkah 1 — Memastikan Branch Utama Terbaru

```powershell
git checkout main
git pull origin main
```

### Langkah 2 — Membuat Branch Frontend

```powershell
git checkout -b frontend-redesign
```

### Langkah 3 — Melakukan Perubahan

Fokus pengembangan:
- Memperbaiki desain antarmuka.
- Memperbaiki navigasi dan layout.
- Memperjelas informasi hasil verifikasi.
- Meningkatkan pengalaman pengguna.
- Memperbaiki tampilan responsif.

### Langkah 4 — Menyimpan Perubahan

```powershell
git status
git add .
git commit -m "Improve frontend interface"
```

### Langkah 5 — Mengunggah Branch

```powershell
git push -u origin frontend-redesign
```

### Langkah 6 — Membuat Pull Request

Buka repository GitHub dan buat Pull Request dari branch `frontend-redesign` menuju `main`.

Perubahan harus diperiksa dan diuji sebelum digabungkan.

## 12. Bagian yang Harus Dijaga

File `crypto_service.py` merupakan inti implementasi kriptografi proyek.

Untuk pengembangan frontend, usahakan tidak mengubah:
- Mekanisme key generation.
- Mekanisme digital signing.
- Mekanisme verification.
- Validasi ukuran key dan signature.
- Format data bytes yang digunakan dalam proses kriptografi.

Jika perubahan backend diperlukan, diskusikan terlebih dahulu dan jalankan kembali seluruh pengujian.

## 13. Batasan Implementasi

Proyek ini memiliki ruang lingkup sebagai prototipe dan evaluasi implementasi ML-DSA-44.

Fitur yang belum termasuk:
- Enkripsi dokumen.
- Public Key Infrastructure (PKI).
- Sertifikat digital.
- PAdES.
- Timestamp dan revocation.
- Hybrid cryptography.
- Audit keamanan untuk penggunaan produksi.

Private key tidak boleh diunggah ke GitHub atau dibagikan melalui repository.

**Jaga keamanan private key dan gunakan aplikasi ini sesuai ruang lingkup prototipe.**

## 14. Referensi

1. National Institute of Standards and Technology (NIST), *FIPS 204: Module-Lattice-Based Digital Signature Standard*, 2024. https://doi.org/10.6028/NIST.FIPS.204
2. Open Quantum Safe, liboqs: https://github.com/open-quantum-safe/liboqs
3. Open Quantum Safe, liboqs-python: https://github.com/open-quantum-safe/liboqs-python
4. Streamlit Documentation: https://docs.streamlit.io/

---

**PQC Document Security**

*Implementasi Post-Quantum Digital Signature Menggunakan ML-DSA-44 untuk Verifikasi Keaslian dan Integritas Dokumen Digital.*