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
st.markdown("<div class='section-title' style='margin-top:0;'>🔬 Metodologi dan Transparansi Analisis</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'><i>Whitepaper</i> ini mendokumentasikan tujuh tahapan komprehensif di balik arsitektur analitik yang dilakukan. Setiap langkah pembersihan data, pengujian statistik, hingga <i>machine learning</i> dieksekusi dengan prinsip transparansi serta kehati-hatian metodologis yang sangat ketat.</p>", unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# BAGIAN 1: ALUR PENGERJAAN
# ==========================================
st.markdown("### 1. Rekam Jejak Pemodelan Analitik")
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 1 & 2</span> Audit Kualitas dan Strategi Data Dual-Track
    </div>
    <div class="method-text">
        Proses prapemrosesan awal dari populasi 276 rumah sakit tidak dilakukan dengan menghapus anomali secara diam-diam, melainkan melalui dokumentasi jejak audit terbuka:
        <ul>
            <li><b>Penanganan Anomali:</b> Data yang tidak logis seperti durasi rawat inap negatif atau waktu respons nol menit dikonversi menjadi <i>missing value</i>. Kondisi <i>overcapacity</i> dengan rasio keterisian di atas seratus persen tetap dipertahankan melalui penambahan kolom <i>flagging</i>.</li>
            <li><b>Rekayasa Fitur:</b> Pembentukan metrik rasio baru mencakup kepadatan beban staf teknisi per seratus bangsal serta indeks ROI teknologi, agar fasilitas medis dengan skala kapasitas berbeda dapat dikomparasikan secara setara.</li>
            <li><b>Strategi Dual-Track:</b> Konsekuensi dari kekosongan rekaman data diatasi secara presisi melalui pemisahan dua alur:
                <ol style="margin-top: 5px; margin-bottom: 0px; padding-left: 20px;">
                    <li><b>Alur Pertama (<code>df_inferensial</code>):</b> Mengaplikasikan eliminasi data kosong atau <i>Listwise Deletion</i> demi menjaga kemurnian pengujian statistik tanpa bias imputasi.</li>
                    <li><b>Alur Kedua (<code>df_dashboard</code>):</b> Diisi menggunakan metode substitusi <i>Grouped Median Imputation</i> berbasis kelas agar seluruh populasi titik penyebaran data untuk visualisasi klasterisasi tetap utuh.</li>
                </ol>
            </li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 3 & 4</span> Pengujian Asumsi dan Sensitivity Check
    </div>
    <div class="method-text">
        Setiap kesimpulan operasional diuji menggunakan instrumen statistik parametrik maupun non-parametrik secara berdampingan:
        <ul>
            <li><b>Uji Normalitas Kolmogorov-Smirnov:</b> Mengingat ukuran sampel observasi cukup besar di atas batas lima puluh, uji Kolmogorov-Smirnov dieksekusi alih-alih Shapiro-Wilk karena karakternya yang sangat solid dan kebal terhadap fluktuasi pencilan acak.</li>
            <li><b>Validasi Sensitivitas Komparasi:</b> Uji ketimpangan digital antarkelas dieksekusi menggunakan metode parametrik ANOVA dan divalidasi silang menggunakan metode non-parametrik Kruskal-Wallis. Konsistensi hasil pada kedua metode tersebut membuktikan kokohnya temuan jurang digital.</li>
            <li><b>Koreksi Welch's T-Test:</b> Pada uji komparasi dampak integrasi ekosistem SatuSehat, sampel terbukti sangat timpang dengan rasio 237 berbanding 39. Metode Uji-T standar ditolak penggunaannya. Parameter <i>equal_var False</i> pada metode <i>Welch's T-Test</i> dipilih secara spesifik karena mampu mengakomodasi ketidaksamaan varians akibat rasio sampel ekstrem.</li>
            <li><b>Regresi OLS dengan Robust HC3:</b> Pemodelan regresi diamankan melalui injeksi matriks standar eror HC3 guna menetralisir bias heteroskedastisitas pada variasi skala rumah sakit, sembari mengonversi seluruh variabel independen ke dalam wujud Skor-Z agar bobot koefisien antarvariabel dapat diadu secara proporsional.</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 5</span> Segmentasi Rumah Sakit (Unsupervised Learning)
    </div>
    <div class="method-text">
        Memetakan lanskap profil performa operasional menggunakan algoritma <i>K-Means Clustering</i> berdasarkan tiga dimensi utama yakni tingkat kematangan teknologi, kapasitas keterisian ranjang, serta waktu penyelesaian rujukan.
        <ul>
            <li><b>Standardisasi Metrik:</b> Modul komputasi <i>StandardScaler</i> dieksekusi secara wajib sebelum segmentasi spasial agar variabel rasio persentase keterisian bangsal tidak didominasi secara keliru oleh variabel durasi waktu rujukan.</li>
            <li><b>Kompromi Konfigurasi Klaster:</b> Walaupun evaluasi matematis pada uji <i>Silhouette Score</i> merekomendasikan pembagian biner untuk konfigurasi klaster k=2 sebagai struktur paling solid, segmentasi dua kutub tersebut terbukti terlalu general dan sempit untuk dieksekusi sebagai kebijakan bisnis. Oleh karena itu, empat gugusan klaster diputuskan sebagai titik resolusi diagnosis operasional terbaik berdasarkan perlambatan stabilitas kurva pada metode <i>Elbow Method</i>.</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="method-step">
    <div class="method-title">
        <span class="badge">TAHAP 6 & 7</span> Indeks Prioritas Eksekusi Preskriptif
    </div>
    <div class="method-text">
        Rekomendasi taktis berupa pengawasan struktural dan injeksi anggaran darurat dialokasikan secara eksklusif bagi 74 entitas terburuk pada kuadran Inefisiensi Ganda.
        <ul>
            <li><b>Sistem Penalti Berbasis Kuartil:</b> Akumulasi maksimal 12 poin prioritas didistribusikan menggunakan metode pemotongan posisi rentang persentil melalui modul komputasi <code>pd.qcut</code> yang terbukti kebal terhadap anomali pencilan atau <i>outliers</i>. Kepadatan ranjang terburuk dan waktu rujukan terlambat dikenakan penalti kuartil teratas, sementara skor digital terendah menerima penalti kuartil terbawah.</li>
            <li><b>Pencegahan Galat Komputasi:</b> Guna mengamankan sistem kalkulasi dari kegagalan fungsi saat mendapati nilai observasi rumah sakit yang identik secara persis, algoritma pendukung <code>rank method first</code> diinjeksikan secara berurutan tepat sebelum proses pembobotan kuartil dieksekusi.</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# BAGIAN 2: KETERBATASAN ANALISIS (3 KOLOM)
# ==========================================
st.markdown("### 2. Deklarasi Keterbatasan Pemodelan (Limitations)")
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="limit-card">
        <div class="limit-title">⏳ 1. Sifat Ekstraksi Linier</div>
        <div class="limit-text">
            Dataset Konsorsium yang dievaluasi bersifat <i>cross-sectional</i> atau merupakan potret rekaman pada satu titik waktu tunggal. Oleh karena itu, seluruh hasil regresi multivariat hanya menunjukkan kekuatan asosiasi empiris pada saat data ditarik, bukan sebuah jaminan kausalitas sebab-akibat mutlak berbasis runtun waktu.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="limit-card">
        <div class="limit-title">👻 2. Konsekuensi Imputasi Ganda</div>
        <div class="limit-text">
            Pendekatan penanganan kekosongan data melalui jalur ganda memiliki konsekuensi tersendiri. Alur eliminasi <i>Listwise Deletion</i> mengurangi jumlah ketersediaan observasi pada sejumlah pengujian, sedangkan alur pengisian median memaksa asumsi bahwa entitas yang tidak utuh tersebut memiliki karakteristik yang homogen.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="limit-card">
        <div class="limit-title">🔢 3. Limitasi Indeks Ordinal</div>
        <div class="limit-text">
            Indeks prioritas beroperasi sebagai metrik ordinal diskrit. Terdapat probabilitas munculnya skor akumulasi yang identik atau seri. Selain itu, rumah sakit dengan nilai keterpurukan paling ekstrem secara numerik akan tetap menerima bobot penalti yang ekuivalen dengan rumah sakit lain di dalam rentang pagar kuartil yang sama.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# TECH STACK
# ==========================================
st.markdown("""
<div class="tech-stack">
    <b>Pondasi Modul Komputasi:</b> 
    <code>Pandas</code> & <code>NumPy</code> (Data Manipulation) | 
    <code>SciPy</code> & <code>StatsModels</code> (Inferential Stats & HC3 Regression) | 
    <code>Scikit-Learn</code> (K-Means, StandardScaler) | 
    <code>Matplotlib</code> & <code>Plotly</code> (Data Visualization)
</div>
""", unsafe_allow_html=True)