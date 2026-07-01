## Food Lens

![Logo](Logo/FOOD-LENS.png)

**Food Lens** adalah sistem penilaian nilai gizi berbasis AI. User cukup mengupload foto label kemasan makanan atau minuman, lalu sistem akan otomatis mengekstrak data gizi, menghitung health score, dan memberikan rekomendasi konsumsi yang mudah dipahami.

---

## Latar Belakang

Konsumsi makanan bergizi seimbang berperan penting dalam mencegah stunting, kekurangan gizi, serta menurunkan risiko berbagai penyakit dengan memperkuat sistem imun tubuh. Namun, perubahan sistem produksi pangan, urbanisasi yang pesat, dan perubahan gaya hidup telah menggeser pola konsumsi masyarakat ke arah makanan olahan yang tinggi lemak jenuh, gula, dan natrium, serta rendah asupan buah dan sayur. Selain itu, kebutuhan gizi setiap individu berbeda-beda, bergantung pada usia, jenis kelamin, gaya hidup, dan tingkat aktivitas fisik.

---

## Tujuan Projek

Memanfaatkan PaddleOCR dan Gemini untuk membaca informasi nilai gizi secara otomatis dari label kemasan makanan, kemudian mengolahnya menjadi health score beserta rekomendasi konsumsi yang sederhana dan mudah dipahami.

---

## AI Cek Skor Gizi Label - PaddleOCR + Gemini 2.5 Flash

Notebook Python untuk mengekstrak data gizi dari foto label makanan langsung di Jupyter/Colab. 
Fitur utama: upload foto via UI, OCR lokal gratis, konversi `% AKG -> gram`, dan scoring berbasis aturan.

Dibuat untuk menyelesaikan masalah label yang hanya mencantumkan nilai `%` tanpa nilai `gram`.

---

## Fitur Utama

- **Upload interaktif** menggunakan `ipywidgets.FileUpload`, tidak perlu mengambil path file manual.
- **OCR lokal gratis** menggunakan PaddleOCR, tanpa API key dan tanpa limit request.
- **LLM hanya untuk parsing** — Gemini 2.5 Flash digunakan untuk mengubah teks OCR menjadi JSON terstruktur. LLM tidak menghitung skor.
- **Health Score transparan** berbasis rule-based %AKG sesuai PerBPOM No. 26 Tahun 2021 dan Permenkes No. 30 Tahun 2013 (G4G1L5).
- **Penjelasan AI** — Gemini menghasilkan narasi Reason dan Recommendation dalam Bahasa Indonesia.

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

## Tech Stack

| Komponen | Library | Keterangan |
|---|---|---|
| UI Upload | `ipywidgets` | Jalan di Jupyter / Colab / VSCode Notebook |
| OCR | `PaddleOCR` | `lang="en"`, model lokal pretrained |
| LLM | `google-generativeai` | Model: `gemini-2.5-flash` |
| Environment | `python-dotenv` | Membaca `GEMINI_API_KEY` dari file `.env` |

---

## Instalasi & Setup

### 1. Install Library

Jalankan di terminal atau cell pertama notebook. Download model PaddleOCR sekitar 1 GB pada pertama kali.

```bash
pip install paddlepaddle paddleocr==2.9.0 google-generativeai python-dotenv ipywidgets

### 2. Food Lens membutuhkan API Key Gemini untuk bagian LLM.

1. Buka: https://aistudio.google.com/app/apikey 
2. Login menggunakan akun Google kamu.
3. Klik Create API key > Create API key in new project.
4. Copy key yang muncul. Formatnya: AIzaSyA...

### 3. Cara Membuat File .env [WAJIB]

File .env dipake buat menyimpan API Key biar aman & gak ke-push ke Github.
1. Di folder project Food-Lens kamu, buat file baru bernama: .env
    Catatan: Nama file harus titik dulu .env, bukan env.txt
2. Buka file .env pakai VSCode/Notepad. Paste key di dalam file .env

### 4. Struktur Projek
```
p2-ftds-final-project-ftds-001-rmt-group-001/
├── deployment 
    └── src/                       
       └── streamlit_app.py
    ├── .gitatributes
    ├── Dockerfile
    ├── README.md 
    └── requirements.txt
├── .env          
├── .gitignore                  
├── README.md 
└── tugasakhir.ipynb
```

### 2. Buat API Key Gemini

1. Buka [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Login menggunakan akun Google.
3. Klik **Create API key** > **Create API key in new project**.
4. Copy key yang muncul. Formatnya: `AIzaSyA...`

### 3. Buat File `.env`

File `.env` digunakan untuk menyimpan API key agar tidak ikut ter-push ke GitHub.

1. Buat file baru bernama `.env` di folder project (nama file harus diawali titik: `.env`, bukan `env.txt`).
2. Buka file `.env` menggunakan VSCode atau Notepad, lalu isi dengan:

```
GEMINI_API_KEY=isi_api_key_kamu_disini
```

### 4. Struktur Project

```
food-lens/
├── tugasakhir.ipynb   # Notebook utama
├── .env               # API key Gemini (tidak di-push ke GitHub)
├── .gitignore         # Memastikan .env tidak ikut ter-upload
└── README.md          # Dokumentasi project
```

### 5. Cara Menjalankan

1. Buka `tugasakhir.ipynb` di Jupyter, VSCode, atau Google Colab.
2. Jalankan semua cell dari atas ke bawah secara berurutan.
3. Pada step **User Upload Photo**, klik tombol **Upload** yang muncul.
4. Pilih foto label gizi dari perangkat kamu.
5. Lanjutkan menjalankan cell berikutnya hingga output health score muncul.

---

## Referensi

- Peraturan BPOM No. 26 Tahun 2021 tentang Informasi Nilai Gizi pada Label Pangan Olahan — https://tabel-gizi.pom.go.id/regulasi/1_PerBPOM_Nomor_26_Tahun_2021_tentang_Informasi_Nilai_Gizi_pada_Label_Pangan_Olahan.pdf
- Permenkes No. 30 Tahun 2013 tentang Pencantuman Informasi Kandungan Gula, Garam, dan Lemak (G4G1L5)
- Permenkes No. 28 Tahun 2019 tentang Angka Kecukupan Gizi (AKG)
- WHO Guideline: Sugars intake for adults and children — https://www.who.int/news-room/fact-sheets/detail/healthy-diet

---

## Anggota Tim

| Nama | GitHub |
|---|---|
| Mochamad Firdaus | https://github.com/Arch-Azel |
| Ramadani A. M. Taufik | https://github.com/RamdaniTaufik88 |

Batch: FTDS 055 — Group 01