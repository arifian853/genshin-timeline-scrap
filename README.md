# Teyvat Chronicle Scraper — Python Web Scraping Tool

Repositori ini berisi perkakas (*tool*) pengikis data web (**Web Scraper**) berbasis Python yang dirancang khusus sebagai proyek pembelajaran untuk mengekstraksi data lini masa sejarah (lore) Genshin Impact secara otomatis dari wiki komunitas.

---

## 🔍 Cara Kerja Scraper

Perkakas ini mengotomatisasi proses pengumpulan data yang biasanya memakan waktu jika dilakukan secara manual:
1. **API Request**: Mengunduh HTML terurai dari halaman **[Genshin Impact Wiki Fandom — Timeline](https://genshin-impact.fandom.com/wiki/Timeline)** melalui endpoint API resmi MediaWiki menggunakan pustaka `httpx`.
2. **DOM Parsing**: Mengidentifikasi tag paragraf (`<p>`), daftar (`<ul>`), dan tabel (`<table>`) di dalam kontainer utama kelas `.mw-parser-output` menggunakan pustaka `BeautifulSoup`.
3. **Data Cleaning**: Membersihkan karakter sampah dari wiki seperti tombol edit `[edit]`, rujukan catatan kaki `[1]`, dan rujukan catatan editor `[Note 1]` menggunakan ekspresi reguler (`re`).
4. **JSON Serialization**: Menyusun urutan kejadian secara kronologis sesuai era sejarah dan menyimpannya ke dalam file **`timeline_mentah.json`**.

---

## ⚡ Cara Instalasi & Eksekusi

Pastikan Anda telah memasang Python 3.10 atau versi yang lebih baru. 

Proyek ini merekomendasikan manajer paket cepat **[uv](https://github.com/astral-sh/uv)** dari Astral untuk menjalankan skrip tanpa mengotori Python global Anda.

### Metode A: Sekali Jalan dengan `uv` (Direkomendasikan)
Metode ini adalah cara paling cepat karena `uv` akan mengunduh dependensi secara temporer ke dalam *sandbox* dan langsung menjalankan skrip:
```bash
uv run --with httpx --with beautifulsoup4 scrap_timeline.py
```

### Metode B: Virtual Environment (`venv`) Lokal

#### 1. Dengan `uv`
```bash
# Membuat virtual environment (.venv)
uv venv

# Aktifkan virtual environment
# Windows (PowerShell):
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# Memasang dependensi dari requirements.txt
uv pip install -r requirements.txt

# Menjalankan skrip
python scrap_timeline.py
```

#### 2. Dengan `pip` Tradisional
Jika Anda tidak menggunakan `uv`, Anda bisa menggunakan pip bawaan Python:
```bash
# Membuat venv
python -m venv .venv

# Aktifkan venv
# Windows (PowerShell):
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# Memasang dependensi
pip install -r requirements.txt

# Menjalankan skrip
python scrap_timeline.py
```

---

## 📂 Output & Integrasi Frontend

Setelah skrip selesai dieksekusi, ia akan membuat file bernama:
`timeline_mentah.json`

Untuk memperbarui data lini masa pada aplikasi web:
1. Pindahkan berkas hasil scraping `timeline_mentah.json` ke folder publik frontend di:
   `frontend/public/`
2. Jalankan dev server Next.js di folder frontend untuk melihat perubahan data sejarah yang baru di layar!

---

## 📦 Daftar Dependensi (`requirements.txt`)
- **`httpx`**: Klien HTTP modern yang cepat untuk melakukan pemanggilan MediaWiki API.
- **`beautifulsoup4`**: Pustaka tangguh untuk membedah struktur pohon HTML dan DOM halaman web.
