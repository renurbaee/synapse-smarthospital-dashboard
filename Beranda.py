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
        Platform pemantauan efisiensi operasional dan kematangan digital rumah sakit di Indonesia. 
        Membantu Kementerian Kesehatan dalam <span class="hero-highlight">memetakan target intervensi kebijakan secara presisi dan berbasis data empiris.</span>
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
        <div class="stat-lbl">Rumah Sakit Dianalisis</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div class="stat-card" style="border-bottom-color:#0f766e;">
        <div class="stat-val">{df.shape[1]}</div>
        <div class="stat-lbl">Variabel Fitur Data</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="stat-card" style="border-bottom-color:#d05a4e;">
        <div class="stat-val" style="font-size:26px; padding-top:6px;">Digitalisasi & BOR</div>
        <div class="stat-lbl" style="margin-top:7px;">Fokus Metrik Utama</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# --- LATAR BELAKANG & TEMUAN (2 KOLOM) ---
col_masalah, col_temuan = st.columns(2)
with col_masalah:
    st.markdown("""
    <div class="note-box">
        <div class="note-title">🎯 Latar Belakang Masalah</div>
        <div class="note-content">
            Pemerintah terus mendorong transformasi digital RS (termasuk integrasi <b>SatuSehat</b>). Namun di lapangan, keluhan tentang lamanya birokrasi rujukan dan penumpukan pasien masih masif terjadi. 
            <br><br>
            Dashboard ini dirancang untuk menjawab satu pertanyaan kritis: <b>"Apakah status digitalisasi benar-benar selaras dengan percepatan layanan, atau hanya sebatas pemenuhan regulasi di atas kertas?"</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col_temuan:
    st.markdown("""
    <div class="note-box note-box-warn">
        <div class="note-title">💡 Cuplikan Temuan Utama</div>
        <div class="note-content">
            Berdasarkan pengujian statistik dan algoritma klastering, ditemukan fakta bahwa:
            <ul class="note-list">
                <li><span class="highlight-text">Ilusi Kepatuhan:</span> Status terhubung SatuSehat terbukti <b>tidak mempercepat</b> waktu respons rujukan secara signifikan.</li>
                <li><span class="highlight-text">Paradoks Anggaran:</span> Dana IT yang besar tidak akan efektif tanpa diimbangi oleh ketersediaan SDM (Brainware).</li>
                <li><span class="highlight-text">Krisis Timur:</span> 5 Rumah Sakit paling kritis dengan inefisiensi ganda seluruhnya berada di luar Pulau Jawa.</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# --- METHODOLOGY STEPS ---
st.markdown("<div class='section-title'>Bagaimana Analisis Ini Bekerja?</div>", unsafe_allow_html=True)

step1, step2, step3 = st.columns(3)
with step1:
    st.markdown("""
    <div class="step-card" style="border-top-color: #185FA5;">
        <div class="step-num">Track 1</div>
        <div class="step-title">Klasterisasi (ML)</div>
        <div class="step-desc">Menerapkan algoritma <b>K-Means Clustering</b> untuk memetakan rumah sakit ke dalam 4 kuadran diagnosis berdasarkan adopsi IT dan efisiensi operasional.</div>
    </div>
    """, unsafe_allow_html=True)
with step2:
    st.markdown("""
    <div class="step-card" style="border-top-color: #0f766e;">
        <div class="step-num">Track 2</div>
        <div class="step-title">Uji Inferensial</div>
        <div class="step-desc">Menggunakan uji statistik non-parametrik dan <b>Regresi Robust HC3</b> untuk membongkar dampak asli pendanaan dan ilusi kepatuhan birokrasi (SatuSehat).</div>
    </div>
    """, unsafe_allow_html=True)
with step3:
    st.markdown("""
    <div class="step-card" style="border-top-color: #d05a4e;">
        <div class="step-num">Langkah Akhir</div>
        <div class="step-title">Ekstraksi Prioritas</div>
        <div class="step-desc">Menggunakan pembobotan pinalti berbasis <b>Kuartil (Q1-Q4)</b> untuk menyaring Top 5 institusi paling kritis yang membutuhkan intervensi darurat.</div>
    </div>
    """, unsafe_allow_html=True)