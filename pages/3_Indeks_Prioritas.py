import streamlit as st
import pandas as pd
import os
from lib.theme import setup
from lib.data import load_stat_tables

# 1. Setup Tema Halaman
setup("Indeks Prioritas")

# 2. Load Data Indeks Prioritas
tables = load_stat_tables()
df_prioritas = tables.get('top5_prioritas', pd.DataFrame())

if df_prioritas.empty:
    file_path = os.path.join("output", "tabel_top5_prioritas_intervensi.csv")
    if os.path.exists(file_path):
        df_prioritas = pd.read_csv(file_path)

# Injeksi CSS Khusus untuk Insight Box & Header Cards
st.markdown("""
<style>
    /* Kotak Info Header (Kiri-Kanan) */
    .header-card { background-color: #f8fafc; border: 1px solid #e2e8f0; border-top: 4px solid #3b82f6; padding: 16px 20px; border-radius: 6px; height: 100%; box-shadow: 0 1px 2px rgba(0,0,0,0.05); }
    .header-title { color: #1e3a8a; font-weight: 700; font-size: 14px; margin-bottom: 10px; display: flex; align-items: center; gap: 6px;}
    .header-text { color: #334155; font-size: 13.5px; line-height: 1.6; }
    .header-text ul { margin-top: 4px; margin-bottom: 0px; padding-left: 20px; }
    .header-text li { margin-bottom: 4px; }

    /* Kotak Insight Temuan Eksekutif (Seragam Biru) */
    .insight-box { background-color: #ffffff; border-left: 4px solid #185FA5; padding: 20px; border-radius: 8px; margin-top: 16px; margin-bottom: 16px; box-shadow: 0 1px 3px rgba(16,32,48,.07); border-top: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; border-bottom: 1px solid #e2e8f0;}
    .insight-title { color: #0f172a; font-weight: 700; font-size: 15px; margin-bottom: 8px; display: flex; align-items: center; gap: 8px;}
    .insight-text { color: #475569; font-size: 13.5px; line-height: 1.6; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER HALAMAN
# ==========================================
st.markdown("<div class='section-title' style='margin-top:0;'>🎯 Indeks Prioritas Eksekusi (Preskriptif)</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'>Mengubah wawasan analitik menjadi tindakan nyata. Menentukan target rumah sakit yang paling membutuhkan intervensi darurat (Sidak & Suntikan Anggaran) secara adil dan terukur.</p>", unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# 1 & 2. SCOPE OF ANALYSIS & METODOLOGI (2 KOLOM)
# ==========================================
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="header-card">
        <div class="header-title">🔍 Ruang Lingkup Analisis</div>
        <div class="header-text">
            Fase preskriptif ini difokuskan secara eksklusif pada subset <b>74 rumah sakit</b> dari klaster <i>Inefisiensi Ganda (Laggard)</i>.<br><br>
            Tujuannya adalah memfilter populasi tersebut untuk mengekstrak segelintir instansi dengan tingkat kedaruratan paling ekstrem agar intervensi prioritas pemerintah dapat dieksekusi tepat sasaran.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="header-card">
        <div class="header-title">📘 Metodologi Skoring (Maks 12 Poin)</div>
        <div class="header-text">
            Menggunakan metode pemotongan Kuartil (<i>pd.qcut</i>) yang <b>kebal dari nilai ekstrem (outliers)</b>. Logika sistem penalti:
            <ul>
                <li><b>BOR (Ranjang):</b> Makin sesak (Q4) = 4 Poin.</li>
                <li><b>Waktu Rujukan:</b> Makin lambat (Q4) = 4 Poin.</li>
                <li><b>Digital:</b> Makin tertinggal (Q1) = 4 Poin.</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)

# ==========================================
# 3. TABEL TOP 5 PRIORITAS
# ==========================================
st.markdown("### Tabel Target Eksekusi Utama (Top Urgency)")
st.markdown("Mengurutkan (*descending*) instansi dengan nilai komposit tertinggi. Rumah sakit yang mendekati atau mencapai **12 Poin** adalah mereka yang menanggung beban tiga krisis secara simultan.")

if not df_prioritas.empty:
    st.dataframe(
        df_prioritas,
        use_container_width=True,
        hide_index=True
    )
else:
    st.warning("⚠️ Tabel tabel_top5_prioritas_intervensi.csv belum ditemukan di folder output.")

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# ==========================================
# 4. TEMUAN STRATEGIS & REKOMENDASI (3 KOTAK SERAGAM)
# ==========================================
st.markdown("### 📌 Rekomendasi Manajerial Kementerian Kesehatan")

st.markdown("""
<div class="insight-box">
    <div class="insight-title">🏥 1. Krisis Multidimensi Puncak (RS Permata Bunda 2)</div>
    <div class="insight-text">
        RS Permata Bunda 2 (NTB) menjadi prioritas intervensi <b>nomor satu nasional</b> dengan perolehan Skor Prioritas maksimal (12 Poin). Hal ini menandakan institusi tersebut secara tragis menanggung tiga krisis secara simultan: berada di Kuartil 4/Terparah untuk kapasitas ranjang (78.6%), Kuartil 4/Terlambat untuk birokrasi rujukan (81.6 menit), sekaligus Kuartil 1/Paling Tertinggal untuk fasilitas digital (Skor 20.1).
    </div>
</div>

<div class="insight-box">
    <div class="insight-title">📍 2. Krisis Spesifik Wilayah (Anomali Kedaruratan)</div>
    <div class="insight-text">
        Dalam matriks teratas juga ditemukan anomali kedaruratan yang spesifik. Di antaranya adalah kelumpuhan infrastruktur teknologi ekstrem di <b>RS Karya Insani 5 (Kalimantan Utara)</b> yang skor digitalnya hancur di angka 7.3, serta krisis birokrasi akut di <b>RS Bhakti Husada 2 (NTT)</b> yang membutuhkan waktu hingga nyaris 2 jam (111.2 menit) hanya untuk merespons rujukan satu pasien.
    </div>
</div>

<div class="insight-box">
    <div class="insight-title">🗺️ 3. Bukti Empiris Ketimpangan Geografis (Indonesia-Sentris)</div>
    <div class="insight-text">
        Temuan makro paling mencolok dari model ini adalah: seluruh target intervensi utama berada di luar Pulau Jawa, didominasi secara mutlak oleh wilayah kepulauan Timur (NTT menyumbang 3 dari 5 RS terburuk, disusul NTB dan Kalimantan Utara). Algoritma ini secara kuantitatif membuktikan besarnya ketimpangan kualitas fasilitas kesehatan dan penetrasi digitalisasi antara wilayah pusat dan kepulauan terluar.
    </div>
</div>

<div style='background-color:#f1f5f9; border-left:4px solid #475569; padding:16px 20px; border-radius:4px; margin-top:24px;'>
    <b style='color:#334155;'>Kesimpulan Akhir:</b> Pendekatan matematis ini sukses mereduksi perdebatan subjektif mengenai <i>"rumah sakit mana yang harus ditolong lebih dulu"</i>. Instansi-instansi di atas adalah target absolut prioritas pertama yang harus segera mendapatkan <b>injeksi anggaran darurat serta inspeksi langsung (sidak)</b> sebelum sistem operasional mereka benar-benar kolaps.
</div>
""", unsafe_allow_html=True)