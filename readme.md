## Food Lens

![Logo](Logo/FOOD-LENS.png)

**Food Lens** adalah sistem penilaian nilai gizi berbasis AI. User cukup mengupload foto label kemasan makanan atau minuman, lalu sistem akan otomatis mengekstrak data gizi, menghitung health score, dan memberikan rekomendasi konsumsi yang mudah dipahami.

---

## Latar Belakang

Konsumsi makanan bergizi seimbang berperan penting dalam mencegah stunting, kekurangan gizi, serta menurunkan risiko berbagai penyakit dengan memperkuat sistem imun tubuh. Namun, perubahan sistem produksi pangan, urbanisasi yang pesat, dan perubahan gaya hidup telah menggeser pola konsumsi masyarakat ke arah makanan olahan yang tinggi lemak jenuh, gula, dan natrium, serta rendah asupan buah dan sayur.

Project ini dibuat karena banyak konsumen khususnya Gen-Z di tahun 2026 ini yang mulai berolahraga berdasarkan trend sekarang (Jogging, Gym, Pilates, dll) yang mengalami kesulitan dalam memahami informasi nutrisi yang terdapat pada kemasan makanan. Akibatnya, konsumen sering memilih produk dengan kandungan gula, sodium, atau lemak yang tinggi tanpa menyadari dampaknya terhadap kesehatan.
Meningkatnya konsumsi makanan ultra-processed dan tingginya prevalensi obesitas, diabetes, serta penyakit kardiovaskular menunjukkan pentingnya akses informasi nutrisi yang mudah dipahami oleh masyarakat.

---

## Tujuan Project

Memanfaatkan PaddleOCR dan Gemini untuk membaca informasi nilai gizi secara otomatis dari label kemasan makanan, kemudian mengolahnya menjadi health score beserta rekomendasi konsumsi yang sederhana dan mudah dipahami.

---

## Arsitektur Pipeline

```
Upload Foto
    |
    v
PaddleOCR          --> Teks mentah hasil OCR
    |
    v
Gemini Extract     --> JSON data gizi terstruktur
    |
    v
Health Score Engine (rule-based, PerBPOM No.26/2021 + WHO)
    |
    v
Explanation & Recommendation (Gemini)
    |
    v
Output: Health Score / Status / Reason / Recommendation
```

---

## Fitur Utama

- **Upload interaktif** menggunakan `ipywidgets.FileUpload`, tidak perlu mengambil path file manual.
- **OCR lokal gratis** menggunakan PaddleOCR, tanpa API key dan tanpa limit request.
- **LLM hanya untuk parsing** - Gemini digunakan untuk mengubah teks OCR menjadi JSON terstruktur. LLM tidak menghitung skor.
- **Health Score transparan** berbasis rule-based %AKG sesuai PerBPOM No. 26 Tahun 2021 dan Permenkes No. 30 Tahun 2013 (G4G1L5).
- **Penjelasan AI** - Gemini menghasilkan narasi Reason dan Recommendation dalam Bahasa Indonesia.

---

## Tech Stack

| Komponen | Library | Keterangan |
|---|---|---|
| UI Upload | `ipywidgets` | Jalan di Jupyter / Colab / VSCode Notebook |
| OCR | `PaddleOCR` | `lang="en"`, model lokal pretrained |
| LLM | `google-generativeai` | Model: `gemini-2.5-flash` |
| Environment | `python-dotenv` | Membaca `GEMINI_API_KEY` dari file `.env` |

---

## Dasar Regulasi Health Score

Nilai ALG (Acuan Label Gizi) harian yang digunakan sebagai basis perhitungan, berdasarkan kebutuhan energi 2150 kkal:

| Zat Gizi | ALG Harian | Sumber |
|---|---|---|
| Gula | 50 g | Permenkes No. 30/2013 (G4G1L5) |
| Lemak Total | 60 g | PerBPOM No. 26/2021 |
| Lemak Jenuh | 20 g | PerBPOM No. 26/2021 |
| Natrium | 1500 mg | PerBPOM No. 26/2021 + WHO |
| Protein | 60 g | PerBPOM No. 26/2021 |
| Serat | 30 g | PerBPOM No. 26/2021 |

Suatu zat gizi dikategorikan "tinggi" jika satu sajian menyumbang lebih dari 20% ALG harian, sesuai ketentuan klaim gizi PerBPOM No. 1 Tahun 2022.

---

## Instalasi & Setup

### 1. Install Library

Jalankan perintah berikut di terminal atau cell pertama notebook. Download model PaddleOCR sekitar 1 GB pada pertama kali.

```bash
pip install paddlepaddle paddleocr==2.9.0 google-generativeai python-dotenv ipywidgets
```

### 2. Buat API Key Gemini

1. Buka [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Login menggunakan akun Google.
3. Klik **Create API key** > **Create API key in new project**.
4. Copy key yang muncul. Formatnya: `AIza...`

### 3. Buat File `.env`

File `.env` digunakan untuk menyimpan API key agar tidak ikut ter-push ke GitHub.

1. Buat file baru bernama `.env` di folder project. Nama file harus diawali titik: `.env`, bukan `env.txt`.
2. Buka file `.env` menggunakan VSCode atau Notepad, lalu isi dengan:

```
GEMINI_API_KEY=isi_api_key_kamu_disini
```

### 4. Struktur Project

```
p2-ftds-final-project-ftds-001-rmt-group-001/
├── tugasakhir.ipynb    # Notebook utama
├── .env                # API key Gemini (tidak di-push ke GitHub)
├── .gitignore          # Memastikan .env tidak ikut ter-upload
└── README.md           # Dokumentasi project
```

### 5. Cara Menjalankan

1. Buka `tugasakhir.ipynb` di Jupyter, VSCode, atau Google Colab.
2. Jalankan semua cell dari atas ke bawah secara berurutan.
3. Pada step **User Upload Photo**, klik tombol **Upload** yang muncul.
4. Pilih foto label gizi dari perangkat kamu.
5. Lanjutkan menjalankan cell berikutnya hingga output health score muncul.

---

## Referensi

- Peraturan BPOM No. 26 Tahun 2021 tentang Informasi Nilai Gizi pada Label Pangan Olahan - [https://tabel-gizi.pom.go.id](https://tabel-gizi.pom.go.id/regulasi/1_PerBPOM_Nomor_26_Tahun_2021_tentang_Informasi_Nilai_Gizi_pada_Label_Pangan_Olahan.pdf)
- Permenkes No. 30 Tahun 2013 tentang Pencantuman Informasi Kandungan Gula, Garam, dan Lemak (G4G1L5)
- Permenkes No. 28 Tahun 2019 tentang Angka Kecukupan Gizi (AKG)
- WHO Guideline: Sugars intake for adults and children - [https://www.who.int/news-room/fact-sheets/detail/healthy-diet](https://www.who.int/news-room/fact-sheets/detail/healthy-diet)

---

## Anggota Tim

| Nama | GitHub |
|---|---|
| Mochamad Firdaus | [github.com/crimson-lotus](https://github.com/crimson-lotus) |
| Ramadani A. M. Taufik | [github.com/RamdaniTaufik88](https://github.com/RamdaniTaufik88) |

Batch: FTDS 055 — Group 01
