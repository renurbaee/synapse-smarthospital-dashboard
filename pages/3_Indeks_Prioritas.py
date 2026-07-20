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
    /* Kotak Info Header */
    .header-card { background-color: #f8fafc; border: 1px solid #e2e8f0; border-top: 4px solid #3b82f6; padding: 16px 20px; border-radius: 6px; height: 100%; box-shadow: 0 1px 2px rgba(0,0,0,0.05); }
    .header-title { color: #1e3a8a; font-weight: 700; font-size: 14px; margin-bottom: 10px; display: flex; align-items: center; gap: 6px;}
    .header-text { color: #334155; font-size: 13.5px; line-height: 1.6; }
    .header-text ul { margin-top: 4px; margin-bottom: 0px; padding-left: 20px; }
    .header-text li { margin-bottom: 4px; }

    /* Kotak Insight Temuan Eksekutif */
    .insight-box { background-color: #ffffff; border-left: 4px solid #185FA5; padding: 20px; border-radius: 8px; margin-top: 16px; margin-bottom: 16px; box-shadow: 0 1px 3px rgba(16,32,48,.07); border-top: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; border-bottom: 1px solid #e2e8f0;}
    .insight-title { color: #0f172a; font-weight: 700; font-size: 15px; margin-bottom: 8px; display: flex; align-items: center; gap: 8px;}
    .insight-text { color: #475569; font-size: 13.5px; line-height: 1.6; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER HALAMAN
# ==========================================
st.markdown("<div class='section-title' style='margin-top:0;'>🎯 Indeks Prioritas dan Paradoks Geografis</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'>Mengubah wawasan analitik menjadi tindakan nyata. Menentukan target institusi yang paling membutuhkan intervensi darurat berupa inspeksi struktural dan injeksi anggaran secara adil serta terukur.</p>", unsafe_allow_html=True)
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
            Fase preskriptif ini difokuskan secara eksklusif pada subset <b>74 institusi medis</b> yang terperangkap di dalam klaster <i>Inefisiensi Ganda</i>.<br><br>
            Tujuannya adalah memfilter populasi tersebut guna mengekstrak segelintir fasilitas dengan tingkat kedaruratan operasional paling ekstrem agar intervensi kementerian dapat dieksekusi secara presisi dan tepat sasaran.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="header-card">
        <div class="header-title">📘 Metodologi Pemeringkatan (Maksimal 12 Poin)</div>
        <div class="header-text">
            Menggunakan metode pembobotan Kuartil (<code>pd.qcut</code>) yang kebal terhadap anomali pencilan (<i>outliers</i>) pada data. Logika sistem penalti disusun sebagai berikut:
            <ul>
                <li><b>Keterisian Bangsal:</b> Kuartil keempat bernilai 4 Poin.</li>
                <li><b>Waktu Rujukan:</b> Kuartil keempat bernilai 4 Poin.</li>
                <li><b>Kematangan Digital:</b> Kuartil pertama bernilai 4 Poin.</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)

# ==========================================
# 3. TABEL TOP 5 PRIORITAS
# ==========================================
st.markdown("### Tabel Target Eksekusi Utama (Top-5 Urgency)")
st.markdown("Menyajikan daftar fasilitas kesehatan dengan nilai komposit tertinggi. Institusi yang mencapai batas maksimal **12 Poin** merupakan entitas yang terkonfirmasi menanggung tiga krisis operasional secara simultan.")

if not df_prioritas.empty:
    st.dataframe(
        df_prioritas,
        use_container_width=True,
        hide_index=True
    )
else:
    st.warning("⚠️ Tabel rekapitulasi prioritas intervensi belum ditemukan pada direktori sistem.")

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# ==========================================
# 4. TEMUAN STRATEGIS & REKOMENDASI (3 KOTAK SERAGAM)
# ==========================================
st.markdown("### 📌 Rekomendasi Manajerial Kementerian Kesehatan")

st.markdown("""
<div class="insight-box">
    <div class="insight-title">🏥 1. Krisis Multidimensi Puncak (RS Permata Bunda 2)</div>
    <div class="insight-text">
        RS Permata Bunda 2 di Nusa Tenggara Barat menjadi target intervensi darurat <b>nomor satu nasional</b> melalui perolehan Skor Prioritas maksimal. Kondisi ini membuktikan bahwa institusi tersebut secara empiris menanggung krisis berlapis, mencakup rasio keterisian bangsal pada kuartil terparah, waktu penanganan birokrasi pada kelompok paling lambat, sekaligus skor ketersediaan fasilitas digital pada kuartil paling tertinggal.
    </div>
</div>

<div class="insight-box">
    <div class="insight-title">📍 2. Anomali Kedaruratan Spesifik Wilayah</div>
    <div class="insight-text">
        Pada matriks teratas juga ditemukan anomali kedaruratan yang berpusat pada krisis operasional spesifik. Di antaranya adalah kelumpuhan infrastruktur teknologi ekstrem yang menimpa <b>RS Karya Insani 5 di Kalimantan Utara</b>, serta krisis birokrasi penanganan sangat akut di <b>RS Bhakti Husada 2 Nusa Tenggara Timur</b> yang membutuhkan waktu tunggu sangat lama hanya untuk merespons rujukan satu orang pasien.
    </div>
</div>

<div class="insight-box">
    <div class="insight-title">🗺️ 3. Bukti Empiris Paradoks Geografis</div>
    <div class="insight-text">
        Temuan makro paling krusial dari pemodelan ini adalah fakta bahwa seluruh peringkat lima teratas instansi paling kritis secara eksklusif berlokasi di wilayah luar Pulau Jawa. Indeks tersebut menegaskan secara gamblang bahwa krisis operasional dan ketertinggalan infrastruktur terakumulasi secara masif pada wilayah kepulauan terluar, memberikan peringatan keras bahwa standarisasi layanan selama ini masih sangat bias wilayah.
    </div>
</div>

<div style='background-color:#f1f5f9; border-left:4px solid #475569; padding:16px 20px; border-radius:4px; margin-top:24px;'>
    <b style='color:#334155;'>Kesimpulan Akhir:</b> Pendekatan matematis ini sukses mereduksi perdebatan subjektif terkait penentuan skala prioritas penanganan. Seluruh fasilitas kesehatan pada daftar di atas merupakan target absolut yang wajib segera mendapatkan <b>injeksi anggaran afirmasi serta pengawasan operasional secara ketat</b> sebelum ekosistem layanan medis mereka mengalami kelumpuhan total.
</div>
""", unsafe_allow_html=True)