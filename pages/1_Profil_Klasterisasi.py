import streamlit as st
import pandas as pd
import os
import plotly.express as px
from lib.theme import setup
from lib.data import load_stat_tables

# 1. Setup Tema Halaman
setup("Profil Klasterisasi")

# 2. Load Data Utama dan Data Profil Klaster
# Load dataset utama untuk menggambar scatter plot 3D Interaktif
file_path_utama = os.path.join("output", "dataset_smart_hospital_dashboard_FINAL.csv")
try:
    df_utama = pd.read_csv(file_path_utama)
except FileNotFoundError:
    df_utama = pd.DataFrame()

# Load tabel profil untuk Tooltip
tables = load_stat_tables()
df_profil = tables.get('profil_klaster', pd.DataFrame())

def get_tooltip_html(nama_klaster):
    if not df_profil.empty and nama_klaster in df_profil['Nama_Klaster'].values:
        row = df_profil[df_profil['Nama_Klaster'] == nama_klaster].iloc[0]
        return f"<span style='color:#94a3b8;'>Agregasi Rata-rata ({int(row['jumlah_rs'])} RS):</span><br>• Skor Digital: <b>{row['skor_kematangan_digital']}</b><br>• BOR Keterisian: <b>{row['tingkat_keterisian_tempat_tidur_persen']}%</b><br>• Waktu Respons: <b>{row['rata_rata_waktu_respons_rujukan_menit']} menit</b>"
    return "Data agregasi tidak tersedia."

# Injeksi CSS Khusus
st.markdown("""
<style>
    .cluster-card { background: #ffffff; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(16,32,48,.07); margin-bottom: 16px; height: 100%; border-left: 5px solid #ccc; }
    
    /* Layout Baru: Judul di Kiri, Badge di Kanan Atas */
    .card-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px; gap: 10px; }
    
    .cluster-title { font-size: 16px; font-weight: 700; display: flex; align-items: center; gap: 8px; margin: 0; }
    .cluster-desc { font-size: 13px; color: #64748b; line-height: 1.5; margin-bottom: 0;}
    
    /* Tombol Badge Induk */
    .stat-badge { 
        position: relative; 
        display: inline-block; 
        padding: 4px 8px; 
        font-size: 11px; 
        font-weight: 600; 
        color: #475569; 
        background: #f1f5f9; 
        border-radius: 6px; 
        border: 1px solid #cbd5e1; 
        cursor: pointer; 
        white-space: nowrap; /* Mencegah tombol terlipat */
        transition: 0.2s ease; 
    }
    .stat-badge:hover { background: #e2e8f0; border-color: #94a3b8; color: #0f172a; }
    
    /* Desain Bubble Tooltip (Muncul ke Bawah) */
    .stat-badge .tooltip-text {
        visibility: hidden;
        width: max-content;
        background-color: #1e293b;
        color: #f8fafc;
        text-align: left;
        border-radius: 8px;
        padding: 10px 14px;
        position: absolute;
        z-index: 999;
        
        /* Posisi di bawah tombol & rata kanan */
        top: 120%; 
        right: 0;
        
        opacity: 0;
        transition: opacity 0.3s, top 0.3s;
        font-size: 12px;
        font-weight: 400;
        line-height: 1.6;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    }
    
    /* Panah Segitiga (Menghadap ke Atas, nempel ke tombol) */
    .stat-badge .tooltip-text::after {
        content: "";
        position: absolute;
        bottom: 100%; /* Taruh di pucuk bubble */
        right: 15px; /* Sejajar dengan badan tombol */
        border-width: 6px;
        border-style: solid;
        border-color: transparent transparent #1e293b transparent;
    }
    
    /* Animasi saat dihover */
    .stat-badge:hover .tooltip-text {
        visibility: visible;
        opacity: 1;
        top: 135%; /* Efek melayang turun */
    }
    
    /* Warna Klaster */
    .c-ideal { border-left-color: #2f9e6f; }
    .c-ideal .cluster-title { color: #1e704d; }
    
    .c-pseudo { border-left-color: #c98a2b; }
    .c-pseudo .cluster-title { color: #8f601a; }
    
    .c-over { border-left-color: #185FA5; }
    .c-over .cluster-title { color: #104275; }
    
    .c-laggard { border-left-color: #d05a4e; }
    .c-laggard .cluster-title { color: #8f3b32; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER HALAMAN
# ==========================================
st.markdown("<div class='section-title' style='margin-top:0;'>📊 Profil Klasterisasi Rumah Sakit</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'>Memetakan rumah sakit ke dalam kuadran operasional menggunakan algoritma <b>K-Means Clustering</b> untuk mengidentifikasi kesenjangan antara kematangan digital dan efisiensi layanan rujukan.</p>", unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# 1. VISUALISASI UTAMA (3D INTERAKTIF)
# ==========================================
st.markdown("### Peta Spasial 3D: Kuadran Digitalisasi & Operasional")

if not df_utama.empty and 'nama_klaster' in df_utama.columns:
    # Definisi warna custom untuk tiap klaster
    color_map = {
        'Ideal / Smart Hospital': '#2ca02c',       
        'Pseudo-Digital': '#1f77b4',               
        'Overcapacity': '#ff7f0e',                 
        'Inefisiensi Ganda (Laggard)': '#d62728' 
    }
    
    # Render Plotly 3D Scatter Plot
    fig_3d = px.scatter_3d(
        df_utama, 
        x='skor_kematangan_digital', 
        y='tingkat_keterisian_tempat_tidur_persen', 
        z='rata_rata_waktu_respons_rujukan_menit',
        color='nama_klaster',
        color_discrete_map=color_map,
        opacity=0.85,
        hover_data={'nama_rumah_sakit': True, 'kelas_rumah_sakit': True, 'nama_klaster': False} 
    )
    
    # Kustomisasi Layout dan Sumbu 3D
    fig_3d.update_layout(
        scene=dict(
            xaxis_title='Skor Digital',
            yaxis_title='BOR (%)',
            zaxis_title='Waktu Respons (Mnt)'
        ),
        margin=dict(l=0, r=0, b=0, t=0),
        legend_title_text='Diagnosis Klaster',
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
    )
    
    st.plotly_chart(fig_3d, use_container_width=True)
else:
    st.warning("⚠️ Dataset utama untuk visualisasi 3D tidak ditemukan. Pastikan Notebook sudah dijalankan.")

# Teks Penjelasan dari User (Ditambah hint interaktif)
st.markdown("""
<div style='background-color:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:16px; margin-top:8px;'>
    <p style='font-size:13.5px; color:#334155; line-height:1.6; margin:0;'>
        <b>Analisis Tata Ruang Visual:</b> <i>(Grafik interaktif: Anda dapat memutar, memperbesar, dan mengarahkan kursor pada titik data)</i>. Proyeksi spasial 3D ini secara tegas memetakan empat klaster rumah sakit. Di area dasar-depan, gugusan Ideal tampil dengan skor digital matang dan respons cepat. Tepat di atasnya, kelompok Pseudo-Digital melayang tinggi sebagai bukti nyata birokrasi yang lambat (Sumbu Z) meskipun infrastruktur IT sudah memadai. Pada sisi belakang, kelompok Overcapacity menyebar menembus batas kritis ranjang fisik (Sumbu Y). Sementara itu, gugusan Inefisiensi Ganda bertumpuk di sudut kiri-atas (skor terendah, respons terlambat), mengonfirmasi posisinya sebagai area paling darurat. Tata ruang visual ini secara instan membongkar akar masalah yang berbeda di tiap klaster tanpa tumpang tindih.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:30px'></div>", unsafe_allow_html=True)

# ==========================================
# 2. PENJELASAN 4 KLASTER DENGAN TOOLTIP
# ==========================================
st.markdown("### Karakteristik Diagnosis Klaster")

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="cluster-card c-ideal">
        <div class="card-header">
            <div class="cluster-title">🌟 1. Ideal / Smart Hospital</div>
            <div class="stat-badge">
                Lihat Profil Statistik ⓘ
                <span class="tooltip-text">{get_tooltip_html('Ideal / Smart Hospital')}</span>
            </div>
        </div>
        <div class="cluster-desc">
            Rumah sakit dengan kematangan digital optimal. Investasi IT dan manajemen SDM berhasil menekan waktu respons rujukan secara signifikan dengan tingkat keterisian (BOR) yang stabil.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="cluster-card c-pseudo">
        <div class="card-header">
            <div class="cluster-title">🎭 2. Pseudo-Digital</div>
            <div class="stat-badge">
                Lihat Profil Statistik ⓘ
                <span class="tooltip-text">{get_tooltip_html('Pseudo-Digital')}</span>
            </div>
        </div>
        <div class="cluster-desc">
            Mengalami sindrom "Ilusi Kepatuhan". Memiliki infrastruktur IT canggih dan terhubung SatuSehat, namun efisiensi layanan belum meningkat akibat hambatan adaptasi proses bisnis (Brainware).
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="cluster-card c-over">
        <div class="card-header">
            <div class="cluster-title">⚙️ 3. Overcapacity</div>
            <div class="stat-badge">
                Lihat Profil Statistik ⓘ
                <span class="tooltip-text">{get_tooltip_html('Overcapacity')}</span>
            </div>
        </div>
        <div class="cluster-desc">
            Ketergantungan ekstrim pada efisiensi manual SDM. Layanan rujukan tetap cepat meski dukungan infrastruktur digital masih minim, sangat rentan terhadap <i>burnout</i> jika volume pasien melonjak.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="cluster-card c-laggard">
        <div class="card-header">
            <div class="cluster-title">🚨 4. Inefisiensi Ganda (Laggard)</div>
            <div class="stat-badge">
                Lihat Profil Statistik ⓘ
                <span class="tooltip-text">{get_tooltip_html('Inefisiensi Ganda (Laggard)')}</span>
            </div>
        </div>
        <div class="cluster-desc">
            Kondisi paling kritis. Infrastruktur digital sangat tertinggal disertai waktu respons rujukan yang lambat dan kapasitas ruangan yang selalu penuh. Target prioritas intervensi afirmatif!
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:30px'></div>", unsafe_allow_html=True)

# ==========================================
# 3. EVALUASI & JUSTIFIKASI MODEL (INTERAKTIF)
# ==========================================
st.markdown("---")
st.markdown("### 🛠️ Validasi Model: Mengapa Memilih K=4?")
st.markdown("""
Pemilihan jumlah klaster ($K=4$) tidak dilakukan secara acak, melainkan didasarkan pada perhitungan matematis objektif untuk menyeimbangkan validitas statistik dan interpretasi bisnis:
*   **Metode Elbow (Inertia):** Penurunan *Within-Cluster Sum of Square* (WCSS) mulai melandai secara signifikan (membentuk siku) pada titik $K=4$. Menambah klaster setelah titik ini tidak lagi memberikan variansi informasi yang efisien.
*   **Silhouette Score:** Titik $K=4$ mempertahankan nilai kohesi (kedekatan intra-klaster) dan separasi (jarak antar-klaster) yang solid. Secara konteks, pembagian 4 klaster paling ideal untuk merepresentasikan 4 kuadran matriks strategi bisnis (Tinggi/Rendah Digital vs Tinggi/Rendah Efisiensi).
""")

# Render Grafik Evaluasi secara Interaktif dari CSV
file_eval = os.path.join("output", "tabel_evaluasi_kmeans.csv")
try:
    df_eval = pd.read_csv(file_eval)
    
    col_plot1, col_plot2 = st.columns(2)
    
    with col_plot1:
        # Plot Elbow
        fig_elbow = px.line(df_eval, x='K', y='Inertia (WCSS)', markers=True, title="Elbow Method (Inertia)")
        fig_elbow.add_vline(x=4, line_dash="dot", line_color="red", annotation_text="Titik K=4")
        fig_elbow.update_traces(line_color="teal")
        st.plotly_chart(fig_elbow, use_container_width=True)
        
    with col_plot2:
        # Plot Silhouette
        fig_sil = px.line(df_eval, x='K', y='Silhouette Score', markers=True, title="Silhouette Score")
        fig_sil.add_vline(x=4, line_dash="dot", line_color="red", annotation_text="Titik K=4")
        fig_sil.update_traces(line_color="coral")
        st.plotly_chart(fig_sil, use_container_width=True)
        
except FileNotFoundError:
    st.info("💡 Data metrik evaluasi belum ditemukan di folder output.")