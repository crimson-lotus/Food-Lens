## 📌 Tentang Projek 🥗 Food Lens

**Food Lens adalah sistem rekomendasi nilai gizi berbasis AI.** 
User cukup meng-upload foto dari teks yang terdapat pada bungkus makanan atau minuman, lalu sistem akan otomatis mengekstrak, menghitung, dan memberikan skor kesehatan beserta rekomendasi.

## 📖 Latar Belakang

Konsumsi makanan bergizi seimbang berperan penting dalam mencegah stunting, kekurangan gizi, serta menurunkan risiko berbagai penyakit dengan memperkuat sistem imun tubuh. Namun, perubahan sistem produksi pangan, urbanisasi yang pesat, dan perubahan gaya hidup telah menggeser pola konsumsi masyarakat ke arah makanan olahan yang tinggi lemak jenuh, gula, dan natrium, serta rendah asupan buah dan sayur. Selain itu, kebutuhan gizi setiap individu berbeda-beda, bergantung pada usia, jenis kelamin, gaya hidup, dan tingkat aktivitas fisik.

## 🎯 Tujuan Projek

project ini memanfaatkan sebuah sistem yang memanfaatkan Google Vision API dan Gemini untuk membaca informasi nilai gizi secara otomatis dari label kemasan makanan. Informasi yang diperoleh kemudian diolah untuk menghasilkan *health score* beserta rekomendasi konsumsi yang sederhana dan mudah dipahami, sehingga dapat membantu masyarakat dalam memilih makanan yang lebih sehat.

## AI Cek Skor Gizi Label - PaddleOCR + Gemini 2.5 Flash

Notebook Python untuk mengekstrak data gizi dari foto label makanan langsung di Jupyter/Colab. 
Fitur utama: upload foto via UI, OCR lokal gratis, konversi `% AKG -> gram`, dan scoring berbasis aturan.

Dibuat untuk menyelesaikan masalah label yang hanya mencantumkan nilai `%` tanpa nilai `gram`.

## ✨ Fitur Utama

- **Upload Interaktif**: Menggunakan `ipywidgets.FileUpload` jadi gak perlu mengambil path file manual.
- **OCR Gratis 100%**: Menggunakan PaddleOCR yang jalan lokal, tanpa API Key & tanpa limit request.
- **LLM Ekstrak Saja**: Gemini 2.5 Flash hanya untuk parsing teks -> JSON. `LLM tidak menghitung`.
- **Rule Engine `% -> Gram`**: Python menghitung `Gram = Persen x Berat_Acuan / 100`. Fallback asumsi 100g jika berat tidak ada.
- **Health Score Transparan**: Skor 0-100: Minus Gula/Lemak/Natrium tinggi, Plus Protein.
- **Penjelasan AI**: Gemini membuat narasi `Reason` & `Recommendation` Bahasa Indonesia.

## 🏗️ Arsitektur Pipeline

`Upload Foto` -> 
`[1. PaddleOCR]` -> Teks Mentah -> 
`[2. Gemini 2.5 Extract]` -> JSON Mentah -> 
`[3. Rule Engine: Python]` -> JSON Gram -> 
`[4. Scoring: Python]` -> Skor + Alasan -> 
`[5. Gemini 2.5 Explain]` -> Narasi Final

## 🛠️ Tech Stack

| Komponen | Library | Catatan |
| --- | --- | --- |
| **UI Upload** | `ipywidgets` | Jalan di Jupyter/Colab/VSCode Notebook |
| **OCR** | `PaddleOCR` | `lang="en"` karena label gizi bahasa Inggris |
| **LLM** | `google-generativeai` | Model: `gemini-2.5-flash` |
| **Environment** | `python-dotenv` | Baca `GEMINI_API_KEY` dari file `.env` |

## 🚀 Cara Instalasi & Setup

### 1. Install Library

Jalankan di terminal/Notebook. Download Paddle ~1GB pertama kali.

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
├── tugasakhir.ipynb  # File utama Notebook
├── .env             # File berisi API Key.
├── .gitignore       # Biar .env gak ke-upload.
└── README.md        # File ini
```

### 5. Jalankan NotebookBuka Food_Lens.ipynb di Jupyter / VSCode / Colab.
1. Run semua cell dari atas ke bawah.
2. Akan muncul tombol Upload. 
3. Upload foto label gizi kamu.
4. Tunggu hasil Skor Gizi keluar.