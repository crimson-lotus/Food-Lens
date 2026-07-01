import os
os.environ["SSL_CERT_FILE"] = r"C:\Users\core i7\anaconda3\envs\tf210\Lib\site-packages\certifi\cacert.pem" #ganti sesuai lokasi certifi di komputer kamu
import json
import re
import streamlit as st
import google.genai as genai
from paddleocr import PaddleOCR
from dotenv import load_dotenv
from PIL import Image
import tempfile
from typing import Dict, List, Tuple 

load_dotenv()

st.set_page_config(page_title="Nutrition Label Scanner", layout="centered")

# === Acuan ALG Harian BPOM No.26/2021 + Permenkes No.30/2013 ===
ALG: Dict[str, int] = {
    "gula" : 50,
    "lemak_total": 60,
    "lemak_jenuh": 20,
    "natrium" : 1500,
    "protein" : 60,
    "serat" : 30,
}
# ================================================================

@st.cache_resource
def load_models():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("GEMINI_API_KEY belum diset di.env/Secrets")
        st.stop()

    client = genai.Client(api_key=api_key)
    ocr_model = PaddleOCR(lang="en", show_log=False) 

    return ocr_model, client, "gemini-2.5-flash"

ocr, client, model_name = load_models()

st.title("📸 Nutrition Facts Scanner + Health Score")
st.write("Upload foto label nutrisi, AI bakal ekstrak + kasih skor kesehatan sesuai BPOM")

uploaded_file = st.file_uploader("Upload gambar label nutrisi", type=["png", "jpg", "jpeg"])

def paddle_ocr(path_gambar: str) -> str:
    result = ocr.ocr(path_gambar, cls=True)
    if not result or not result[0]:
        raise ValueError("OCR tidak menemukan teks.")
    teks = [line[1][0] for line in result[0]]
    hasil = "\n".join(teks)
    if not hasil.strip():
        raise ValueError("OCR tidak menemukan teks. Coba foto lebih jelas.")
    return hasil

def gemini_extract(teks_kotor: str) -> Dict[str, float]:
    prompt = f"""
Kamu adalah AI ahli gizi.
Tugasmu adalah membaca hasil OCR label Nutrition Facts dan mengubahnya menjadi JSON.
Aturan:
1. Perbaiki typo OCR secara otomatis.
2. Cari nilai PER 100 g jika tersedia. Jika hanya ada per sajian, pakai itu.
3. Jangan mengira-ngira angka. Jika tidak ada, isi 0.
4. Key JSON HARUS: gula, lemak_total, lemak_jenuh, natrium, protein, serat
5. Output HARUS berupa JSON VALID tanpa markdown, tanpa ```json.
OCR:
{teks_kotor}
"""
    response = client.models.generate_content(model=model_name, contents=prompt)
    hasil = response.text.strip().replace("```json", "").replace("```", "").strip()
    match = re.search(r"\{.*\}", hasil, re.DOTALL)
    if match is None:
        raise ValueError(f"Gemini tidak mengembalikan JSON valid.\n\nOutput:\n{hasil}")
    return json.loads(match.group())

# === LOGIKA SCORING BARU PAKAI %AKG ===
def hitung_persen_akg(nilai: float, zat_gizi: str) -> float:
    """Hitung %AKG dari nilai per sajian terhadap ALG harian"""
    return (nilai / ALG[zat_gizi]) * 100 if ALG.get(zat_gizi, 0) > 0 else 0.0

def deduksi_negatif(persen_akg: float) -> int:
    """>20%=-15, >30%=-30, >50%=-45"""
    if persen_akg > 50: return 45
    if persen_akg > 30: return 30
    if persen_akg > 20: return 15
    return 0

def health_score_engine(gizi: Dict[str, float]) -> Tuple[int, str, List[str]]:
    """
    Skor 100 dikurangi berdasarkan %AKG nutrisi negatif: gula, lemak_total, lemak_jenuh, natrium.
    Protein & Serat <10% AKG hanya jadi info, tidak potong/tambah skor.
    """
    score = 100
    reasons: List[str] = []

    # 1. Nutrisi Negatif -> Dipotong skor
    for zat, label in [("gula", "Gula"), ("lemak_total", "Lemak"), ("lemak_jenuh", "Lemak jenuh"), ("natrium", "Sodium")]:
        nilai = gizi.get(zat, 0)
        if nilai <= 0: continue
        pct = hitung_persen_akg(nilai, zat)
        ded = deduksi_negatif(pct)
        if ded > 0:
            score -= ded
            satuan = "mg" if zat == "natrium" else "g"
            reasons.append(f"{label} tinggi ({nilai}{satuan} = {pct:.0f}% AKG)")

    # 2. Nutrisi Positif -> Info saja
    for zat, label in [("protein", "Protein"), ("serat", "Serat")]:
        nilai = gizi.get(zat, 0)
        if nilai > 0:
            pct = hitung_persen_akg(nilai, zat)
            if pct < 10:
                reasons.append(f"{label} rendah ({nilai}g = {pct:.0f}% AKG)")

    score = max(0, min(100, round(score)))
    kategori = "Sangat Sehat" if score >= 80 else "Sehat" if score >= 60 else "Cukup" if score >= 40 else "Kurang Sehat"
    return score, kategori, reasons
# ========================================

def gemini_explain(score: int, kategori: str, reasons: List[str], gizi: Dict[str, float]) -> str:
    prompt = f"""
    Bertindak sebagai ahli gizi. Data: {gizi}, Skor: {score}/100, Kategori: {kategori}, Alasan: {reasons}
    Buat output 2 bagian: Reason:... Recommendation:...
    Bahasa Indonesia, 3-4 baris, nada positif dan mendidik.
    """
    res = client.models.generate_content(model=model_name, contents=prompt)
    return res.text

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        tmp.write(uploaded_file.getvalue())
        path_foto = tmp.name

    col1, col2 = st.columns(2)
    with col1:
        st.image(Image.open(path_foto), caption="Gambar Upload", use_container_width=True) 

    with st.spinner("Memproses OCR + AI..."):
        try:
            teks_ocr = paddle_ocr(path_foto)
            with col2:
                st.subheader("Hasil OCR")
                st.code(teks_ocr)

            gizi_json = gemini_extract(teks_ocr)
            st.subheader("Data Gizi")
            st.json(gizi_json)

            skor, kategori, reasons = health_score_engine(gizi_json) 
            st.metric("Health Score", f"{skor}/100", kategori)

            penjelasan = gemini_explain(skor, kategori, reasons, gizi_json)
            st.subheader("Penjelasan AI")
            st.write(penjelasan)

        except Exception as e:
            st.error(f"Error: {e}")