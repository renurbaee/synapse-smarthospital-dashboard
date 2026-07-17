import streamlit as st
from lib.theme import setup

# 1. Setup Tema Halaman
setup("Metodologi Analisis")

# Injeksi CSS Khusus untuk Timeline, Cards, dan Warning Box
st.markdown("""
<style>
    .method-step { background-color: #ffffff; border-left: 4px solid #185fa5; padding: 20px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(16,32,48,.07); border-top: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; border-bottom: 1px solid #e2e8f0; }
    .method-title { color: #0f172a; font-weight: 700; font-size: 16px; margin-bottom: 10px; display: flex; align-items: center; gap: 8px; border-bottom: 1px solid #f1f5f9; padding-bottom: 8px;}
    .method-text { color: #475569; font-size: 14px; line-height: 1.6; }
    .method-text ul { padding-left: 20px; margin-top: 8px; }
    .method-text li { margin-bottom: 6px; }
    
    .badge { background-color: #f1f5f9; color: #334155; padding: 4px 10px; border-radius: 4px; font-size: 12px; font-weight: 600; letter-spacing: 0.05em; margin-right: 8px; border: 1px solid #e2e8f0;}
    
    /* CSS Baru untuk 3 Card Keterbatasan Horizontal (Background Putih, Border Oranye) */
    .limit-card { background-color: #ffffff; border-top: 4px solid #f59e0b; padding: 16px 20px; border-radius: 8px; height: 100%; box-shadow: 0 1px 3px rgba(16,32,48,.07); border-left: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; border-bottom: 1px solid #e2e8f0;}
    .limit-title { color: #0f172a; font-weight: 700; font-size: 14px; margin-bottom: 10px; display: flex; align-items: center; gap: 6px;}
    .limit-text { color: #475569; font-size: 13px; line-height: 1.55; }
    
    .tech-stack { background-color: #f8fafc; padding: 16px; border-radius: 6px; font-size: 13px; color: #475569; border: 1px solid #e2e8f0; text-align: center; margin-top: 32px;}
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER HALAMAN
# ==========================================
st.markdown("<div class='section-title' style='margin-top:0;'>🔬 Metodologi & Transparansi Analisis</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'><i>Whitepaper</i> ini mendokumentasikan 7 tahapan komprehensif di balik <i>dashboard</i> SYNAPSE. Setiap langkah pembersihan, uji statistik, hingga <i>machine learning</i> dilakukan dengan prinsip transparansi dan kehati-hatian metodologis.</p>", unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# BAGIAN 1: ALUR PENGERJAAN
# ==========================================
st.markdown("### 1. Alur Pengerjaan Analisis")
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 1 & 2</span> Audit Kualitas & Strategi <i>Dual-Track Dataset</i>
    </div>
    <div class="method-text">
        Proses pembersihan data dari 276 rumah sakit tidak dilakukan dengan menghapus anomali secara diam-diam, melainkan melalui <b>Jejak Audit</b> yang transparan:
        <ul>
            <li><b>Penanganan Anomali:</b> Data yang tidak logis (LOS negatif, Waktu Respons 0 menit) dikonversi menjadi <i>missing value</i>. Data <i>overcapacity</i> (BOR > 100%) dipertahankan dengan penambahan kolom <i>flagging</i>.</li>
            <li><b>Feature Engineering:</b> Pembentukan rasio baru (misal: <i>Staf IT per 100 Bed, IT ROI Index</i>) agar RS dengan skala berbeda dapat dikomparasikan secara setara.</li>
            <li><b>Strategi <i>Dual-Track</i> (Krusial):</b> Karena terdapat <i>missing value</i>, data sengaja dipecah menjadi dua alur penanganan:
                <br>1. <b><code>df_inferensial</code> (<i>Listwise Deletion</i>):</b> Baris tidak lengkap dibuang demi menjaga kemurnian data uji statistik (menghindari bias imputasi).
                <br>2. <b><code>df_dashboard</code> (<i>Grouped Median Imputation</i>):</b> Kekosongan diisi nilai median berdasarkan Kelas RS masing-masing agar populasi 276 RS tetap utuh untuk kebutuhan <i>Clustering</i> dan representasi visual.
            </li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 3 & 4</span> Pengujian Asumsi & <i>Sensitivity Check</i>
    </div>
    <div class="method-text">
        Setiap kesimpulan operasional diuji menggunakan instrumen statistik parametrik maupun non-parametrik secara berdampingan:
        <ul>
            <li><b>Uji Normalitas KS:</b> Mengingat sampel besar (N > 50), uji Kolmogorov-Smirnov digunakan alih-alih Shapiro-Wilk karena lebih kebal (<i>robust</i>) terhadap fluktuasi acak.</li>
            <li><b><i>Sensitivity Check</i> (ANOVA & Kruskal-Wallis):</b> Uji ketimpangan digital antar Kelas RS dieksekusi menggunakan metode parametrik (ANOVA) dan non-parametrik (Kruskal-Wallis) secara bersamaan. Konsistensi hasil keduanya memvalidasi kuatnya temuan tersebut.</li>
            <li><b>Welch's T-Test (Anti-Bias):</b> Pada uji dampak SatuSehat, sampel sangat timpang (237 Terhubung vs 39 Belum). <i>Student's T-Test</i> standar ditolak penggunaannya. Welch's T-Test (<i>equal_var=False</i>) dipilih karena secara matematis mengakomodasi ketidaksamaan varians akibat rasio sampel yang ekstrem.</li>
            <li><b>Regresi OLS dengan <i>Robust HC3</i>:</b> Variabel prediktor distandardisasi (Z-Score) agar koefisiennya dapat diadu bobotnya secara langsung. Model diamankan dengan standar eror HC3 untuk menetralisir bias heteroskedastisitas pada variasi skala RS.</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 5</span> Segmentasi Institusi (<i>Unsupervised Learning</i>)
    </div>
    <div class="method-text">
        Memetakan lanskap performa menggunakan algoritma K-Means berdasarkan tiga dimensi: Kesiapan Digital, Kapasitas Fisik (BOR), dan Efisiensi Pelayanan (Waktu Respons).
        <ul>
            <li><b><i>StandardScaler</i>:</b> Standardisasi wajib dilakukan sebelum <i>clustering</i> agar variabel berskala persen (BOR) tidak didominasi oleh variabel menit (Waktu).</li>
            <li><b>Pemilihan K=4 yang Berorientasi Bisnis:</b> Secara metrik matematis murni (<i>Silhouette Score</i>), K=2 memang tertinggi. Namun, secara arsitektur kebijakan, K=2 terlalu general (hanya memisahkan "Baik vs Buruk"). Oleh karena itu, <b>K=4 dipilih</b> berdasar <i>Elbow Method</i> karena memberikan resolusi diagnosis yang <i>actionable</i> (menghasilkan profil: <i>Ideal, Pseudo-Digital, Overcapacity, dan Laggard</i>).</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 6 & 7</span> Indeks Prioritas Preskriptif
    </div>
    <div class="method-text">
        Rekomendasi kebijakan (Sidak & Anggaran Darurat) hanya ditujukan pada 74 RS di klaster terbawah (<i>Inefisiensi Ganda</i>).
        <ul>
            <li><b>Sistem Penalti Berbasis Kuartil:</b> Skor 1 hingga 4 poin didistribusikan secara adil dan kebal pencilan (<i>outliers</i>). BOR penuh dan Waktu Rujukan lambat dikenakan penalti (Kuartil 4 = 4 Poin). Skor Digital rendah menerima kebalikan (Kuartil 1 = 4 Poin).</li>
            <li><b>Pencegahan <i>Error</i> Komputasi:</b> Algoritma <code>.rank(method='first')</code> diinjeksikan sebelum pemotongan <code>pd.qcut</code> untuk mengamankan proses pembobotan dari kegagalan fungsi ketika terdapat instansi dengan nilai observasi yang identik secara persis.</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# BAGIAN 2: KETERBATASAN ANALISIS (3 KOLOM)
# ==========================================
st.markdown("### 2. Transparansi & Keterbatasan Analisis (Limitations)")
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="limit-card">
        <div class="limit-title">🔢 1. Pemeringkatan Ordinal</div>
        <div class="limit-text">
            Indeks prioritas bersifat ordinal diskrit (akumulasi 3-12 poin). Terdapat probabilitas beberapa institusi memiliki skor komposit yang sama persis (<i>tie</i>). Jika terjadi <i>tie</i> pada batas <i>Top-5</i>, urutan akhir secara teknis dipengaruhi oleh urutan baris data awal (<i>first-seen</i>). Ini adalah perilaku bawaan pd.qcut, bukan <i>error</i> algoritma.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="limit-card">
        <div class="limit-title">⏳ 2. Batas Kausalitas</div>
        <div class="limit-text">
            Analisis ini menggunakan data <i>cross-sectional</i> (potret satu waktu). Meskipun regresi multivariat (HC3) membuktikan signifikansi pengaruh secara statistik, pembuktian "Kausalitas Sebab-Akibat Absolut" secara waktu nyata (<i>time-series</i>) berada di luar cakupan studi dan <i>dataset</i> ini.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="limit-card">
        <div class="limit-title">👻 3. Variabel Laten</div>
        <div class="limit-text">
            Efisiensi operasional rumah sakit di dunia nyata turut dipengaruhi oleh budaya kerja, gaya kepemimpinan direktur, hingga demografi pasien—yang mana seluruhnya merupakan variabel tidak terukur (<i>unobserved heterogeneity</i>) yang tidak terekam dalam parameter data kuantitatif Kemenkes ini.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# TECH STACK
# ==========================================
st.markdown("""
<div class="tech-stack">
    <b>Library & Instrumen Komputasi:</b> 
    <code>Pandas</code> & <code>NumPy</code> (Data Manipulation) | 
    <code>SciPy</code> & <code>StatsModels</code> (Inferential Stats & HC3 Regression) | 
    <code>Scikit-Learn</code> (K-Means, PCA, StandardScaler) | 
    <code>Matplotlib</code> & <code>Seaborn</code> (Data Visualization)
</div>
""", unsafe_allow_html=True)