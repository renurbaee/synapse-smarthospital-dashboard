import streamlit as st
from lib.theme import setup
from lib.data import load_data

# Panggil setup tema dari lib
setup("Beranda")

# Load data
df = load_data()

# Injeksi CSS tambahan khusus untuk kotak catatan di Beranda
st.markdown("""
<style>
    .note-box { background: #f8fafc; border-left: 4px solid #185FA5; padding: 18px 22px; border-radius: 0 14px 14px 0; height: 100%; box-shadow: 0 1px 2px rgba(0,0,0,0.05); }
    .note-title { font-size: 14px; font-weight: 700; color: #1e293b; margin-bottom: 8px; display: flex; align-items: center; gap: 8px; }
    .note-content { font-size: 13px; color: #475569; line-height: 1.6; }
    .note-list { margin: 8px 0 0 18px; padding: 0; }
    
    .note-box-warn { background: #fdf6ec; border-left: 4px solid #d05a4e; }
    .note-box-warn .note-title { color: #8a2a21; }
    .note-box-warn .note-content { color: #6b3631; }
    
    .highlight-text { font-weight: 600; color: #16202b; }
</style>
""", unsafe_allow_html=True)

# --- HERO SECTION ---
st.markdown("""
<div class="hero-container">
    <div class="hero-title">🏥 Smart Hospital Analytics</div>
    <div class="hero-sub">
        Platform preskriptif pemantauan efisiensi operasional dan kematangan digital institusi kesehatan. 
        Membantu pembuat kebijakan dalam <span class="hero-highlight">merumuskan intervensi infrastruktur dan alokasi anggaran penyehatan secara presisi berbasis bukti empiris.</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

# --- STAT CARDS ---
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f"""
    <div class="stat-card" style="border-bottom-color:#185FA5;">
        <div class="stat-val">{df.shape[0]}</div>
        <div class="stat-lbl">Institusi Medis Dianalisis</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="stat-card" style="border-bottom-color:#0f766e;">
        <div class="stat-val">4</div>
        <div class="stat-lbl">Klaster Profil Operasional</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="stat-card" style="border-bottom-color:#d05a4e;">
        <div class="stat-val" style="font-size:26px; padding-top:6px;">Inefisiensi Ganda</div>
        <div class="stat-lbl" style="margin-top:7px;">Fokus Kedaruratan Utama</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# --- LATAR BELAKANG & TEMUAN (2 KOLOM) ---
col_masalah, col_temuan = st.columns(2)
with col_masalah:
    st.markdown("""
    <div class="note-box">
        <div class="note-title">🎯 Fenomena Pseudo-Digitalization</div>
        <div class="note-content">
            Transformasi kesehatan seringkali terjebak pada ilusi kepatuhan administratif. Masih marak ditemukan institusi medis dengan investasi teknologi berskala raksasa, namun secara operasional tetap gagal mengurai antrean rujukan maupun kepadatan bangsal secara nyata. 
            <br><br>
            Dasbor analitik ini dirancang secara khusus sebagai pusat kendali guna menjawab satu pertanyaan evaluatif yang sangat krusial: <b>"Apakah status kematangan digital benar-benar berdampak langsung pada akselerasi layanan pasien, atau sekadar wujud pemenuhan regulasi di atas kertas belaka?"</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col_temuan:
    st.markdown("""
    <div class="note-box note-box-warn">
        <div class="note-title">💡 Rangkuman Temuan Eksekutif</div>
        <div class="note-content">
            Pengujian statistik multivariat membongkar empat realita krusial:
            <ul class="note-list">
                <li><span class="highlight-text">Dikotomi Digital:</span> Teknologi terbukti memangkas waktu rujukan, namun gagal total mengatasi krisis kapasitas fisik.</li>
                <li><span class="highlight-text">Ilusi SatuSehat:</span> Status terhubung ke sistem pusat tidak memberikan percepatan layanan secara signifikan.</li>
                <li><span class="highlight-text">Realita Kapital:</span> Anggaran finansial adalah penggerak mutlak, melampaui urgensi ketersediaan perangkat.</li>
                <li><span class="highlight-text">Paradoks Geografis:</span> Lima institusi target darurat paling kritis seluruhnya berada di wilayah luar Pulau Jawa.</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# --- METHODOLOGY STEPS ---
st.markdown("<div class='section-title'>Transparansi Jejak Audit Analitik</div>", unsafe_allow_html=True)

step1, step2, step3 = st.columns(3)
with step1:
    st.markdown("""
    <div class="step-card" style="border-top-color: #185FA5;">
        <div class="step-num">Modul 1</div>
        <div class="step-title">Validasi Inferensial</div>
        <div class="step-desc">Menerapkan <b>Regresi OLS HC3</b> dan korelasi <b>Spearman</b> untuk membuktikan dampak nyata kapital serta keterbatasan transformasi digital secara presisi.</div>
    </div>
    """, unsafe_allow_html=True)
with step2:
    st.markdown("""
    <div class="step-card" style="border-top-color: #0f766e;">
        <div class="step-num">Modul 2</div>
        <div class="step-title">Segmentasi Kuadran</div>
        <div class="step-desc">Mengeksekusi algoritma <b>K-Means</b> guna membedah fasilitas kesehatan ke dalam empat profil operasional berskala makro.</div>
    </div>
    """, unsafe_allow_html=True)
with step3:
    st.markdown("""
    <div class="step-card" style="border-top-color: #d05a4e;">
        <div class="step-num">Modul 3</div>
        <div class="step-title">Skor Preskriptif</div>
        <div class="step-desc">Mengkalkulasi komposit kedaruratan berbasis pembobotan <b>Kuartil</b> guna mengunci daftar spesifik institusi yang wajib menerima injeksi dana darurat.</div>
    </div>
    """, unsafe_allow_html=True)