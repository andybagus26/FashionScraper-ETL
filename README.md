# Fashion Studio - ETL Pipeline

Proyek ini adalah sebuah **ETL (Extract, Transform, Load) Pipeline** otomatis berbasis Python yang dirancang untuk mengumpulkan data produk dari website e-commerce **Fashion Studio**, melakukan pembersihan dan standardisasi data (transformasi), serta menyimpannya (load) ke tiga tujuan penyimpanan sekaligus: file CSV lokal, Google Sheets, dan database PostgreSQL.

Proyek ini dibuat untuk memenuhi tugas submission pemrosesan data (Dicoding/Pemda).

---

## 📌 Fitur Utama

1. **Extract**:
   - Melakukan web scraping pada 50 halaman katalog produk di [Fashion Studio](https://fashion-studio.dicoding.dev) menggunakan `BeautifulSoup` dan `requests`.
   - Mengambil data berupa nama produk, harga, rating, jumlah warna, ukuran, gender, serta timestamp pengambilan data.
2. **Transform**:
   - Membersihkan data kosong (*null*) dan baris duplikat menggunakan `pandas`.
   - Mengabaikan/memfilter data yang tidak valid (seperti produk ber-title "Unknown Product", harga tidak tersedia, atau rating bertuliskan "Invalid/Not Rated").
   - Mengonversi harga (dari USD `$` ke Rupiah `Rp` dengan asumsi kurs 1 USD = Rp 16.000).
   - Menghapus simbol bintang (⭐) dan mengubah tipe data rating menjadi `float`.
   - Mengekstrak jumlah warna menjadi tipe data `integer`.
   - Melakukan pembersihan string pada kolom `Size` dan `Gender`.
3. **Load**:
   - **CSV**: Menyimpan data bersih ke file `products.csv`.
   - **Google Sheets**: Mengunggah data secara real-time ke spreadsheet menggunakan Google Sheets API (`gspread`).
   - **PostgreSQL**: Menyimpan data ke tabel database lokal menggunakan `SQLAlchemy` dan `psycopg2`.

---

## 🛠️ Tech Stack & Dependensi

Proyek ini dibangun menggunakan pustaka Python berikut:
* **`pandas`** - Untuk manipulasi dan transformasi data.
* **`beautifulsoup4` & `requests`** - Untuk melakukan web scraping.
* **`gspread` & `oauth2client`** - Untuk integrasi dengan Google Sheets API.
* **`sqlalchemy` & `psycopg2-binary`** - Untuk integrasi database PostgreSQL.
* **`pytest` & `pytest-cov`** - Untuk pengujian unit (unit testing) dan analisis cakupan tes (test coverage).

---

## 📂 Struktur Direktori

```text
submission-pemda/
├── utils/
│   ├── __init__.py
│   ├── extract.py         # Skrip proses scraping (Extract)
│   ├── transform.py       # Skrip pembersihan & manipulasi data (Transform)
│   └── load.py            # Skrip penyimpanan ke CSV, GSheets, & PostgreSQL (Load)
├── tests/
│   ├── __init__.py
│   ├── test_extract.py    # Unit test untuk tahap Extract
│   ├── test_transform.py  # Unit test untuk tahap Transform
│   └── test_load.py       # Unit test untuk tahap Load
├── main.py                # File utama untuk menjalankan seluruh pipeline
├── requirements.txt       # Daftar pustaka / dependensi Python
├── submission.txt         # Catatan instruksi penyerahan
├── products.csv           # File CSV hasil output data bersih (Generated)
└── .gitignore             # File untuk mengabaikan kredensial & cache di Git
```

---

## 🚀 Panduan Memulai

### 1. Prasyarat
Sebelum menjalankan proyek, pastikan Anda memiliki:
* Python 3.8 atau versi terbaru.
* Database PostgreSQL yang berjalan secara lokal (default URL: `postgresql://localhost/fashion_studio`).
* File kredensial Google Cloud Service Account dengan nama `google-sheets-api.json` di root direktori proyek ini, serta akses edit ke Google Sheets dengan ID terkait.

### 2. Instalasi & Setup Virtual Environment
Jalankan perintah berikut di terminal Anda untuk menyiapkan proyek:

```bash
# Clone repository ini (atau masuk ke folder proyek)
cd submission-pemda

# Membuat virtual environment
python3 -m venv env

# Mengaktifkan virtual environment (macOS/Linux)
source env/bin/activate

# Menginstal semua dependensi
pip install -r requirements.txt
```

### 3. Konfigurasi
* **Google Sheets**: Salin file JSON kunci akun layanan (service account) Anda dari Google Cloud Console dan simpan di root direktori dengan nama `google-sheets-api.json`. Bagikan (Share) Google Sheets tujuan Anda ke email client yang tertera di file JSON tersebut sebagai *Editor*.
* **Database**: Pastikan database bernama `fashion_studio` sudah dibuat di PostgreSQL Anda. Anda dapat mengubah string koneksi database di file `main.py` jika database Anda menggunakan password atau host yang berbeda.
  ```python
  DB_URL = "postgresql://username:password@localhost:5432/fashion_studio"
  ```

---

## 🏃 Cara Menjalankan

### 1. Menjalankan ETL Pipeline
Jalankan file `main.py` untuk memulai keseluruhan pipeline dari scraping hingga penyimpanan:
```bash
python3 main.py
```

### 2. Menjalankan Unit Test
Untuk memastikan kode berjalan dengan benar dan lulus semua skenario pengujian:
```bash
python3 -m pytest tests
```

### 3. Menjalankan Analisis Coverage (Cakupan Tes)
Untuk melihat seberapa banyak kode Anda yang tercakup oleh pengujian unit:
```bash
pytest tests/ -v --cov=utils --cov-report=term-missing
```

---

## 🔒 Catatan Keamanan
Kredensial Google Sheets (`google-sheets-api.json`) serta file lingkungan virtual (`env/`) dan cache python telah ditambahkan ke `.gitignore` agar **tidak terunggah secara tidak sengaja ke GitHub** karena bersifat rahasia.
