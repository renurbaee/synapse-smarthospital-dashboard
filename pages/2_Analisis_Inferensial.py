import streamlit as st
import pandas as pd
import os
import plotly.express as px
from lib.theme import setup
from lib.data import load_stat_tables

# 1. Setup Tema Halaman
setup("Analisis Inferensial")

# 2. Load Semua Data Utama (Otomatis dari data.py)
tables = load_stat_tables()
df_korelasi_inv = tables.get('korelasi_inv', pd.DataFrame())
df_korelasi_ops = tables.get('korelasi_ops', pd.DataFrame())
df_regresi = tables.get('regresi', pd.DataFrame())
df_uji_beda = tables.get('uji_beda', pd.DataFrame())
df_satusehat = tables.get('satusehat', pd.DataFrame())

# Load Data Baru untuk Analisis ROI (Investment Gap)
df_roi_gap = tables.get('roi_gap', pd.DataFrame())
df_roi_scatter = tables.get('roi_scatter', pd.DataFrame())

# Injeksi CSS Khusus untuk Insight Box
st.markdown("""
<style>
    .insight-box { background-color: #ffffff; border-left: 4px solid #185FA5; padding: 16px 20px; border-radius: 8px; margin-top: 16px; margin-bottom: 24px; box-shadow: 0 1px 3px rgba(16,32,48,.07); border-top: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; border-bottom: 1px solid #e2e8f0;}
    .insight-title { color: #0f172a; font-weight: 700; font-size: 14px; margin-bottom: 12px; display: flex; align-items: center; gap: 8px; text-transform: uppercase; letter-spacing: 0.05em;}
    .insight-text { color: #475569; font-size: 13.5px; line-height: 1.6; }
    .insight-text ul { margin-top: 4px; margin-bottom: 4px; padding-left: 20px; }
    .insight-text li { margin-bottom: 6px; }
    
    .critical-box { background-color: #ffffff; border-left: 4px solid #d05a4e; padding: 16px 20px; border-radius: 8px; margin-top: 16px; margin-bottom: 24px; box-shadow: 0 1px 3px rgba(16,32,48,.07); border-top: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; border-bottom: 1px solid #e2e8f0;}
    .critical-title { color: #8f3b32; font-weight: 700; font-size: 14px; margin-bottom: 12px; display: flex; align-items: center; gap: 8px; text-transform: uppercase; letter-spacing: 0.05em;}
    .critical-text { color: #475569; font-size: 13.5px; line-height: 1.6; }
    .critical-text ul { margin-top: 4px; margin-bottom: 4px; padding-left: 20px; }
    .critical-text li { margin-bottom: 6px; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER HALAMAN
# ==========================================
st.markdown("<div class='section-title' style='margin-top:0;'>🔬 Analisis Inferensial dan Uji Hipotesis</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'>Validasi statistik multivariat guna memetakan disrupsi struktural, uji kepatuhan integrasi, serta evaluasi pengaruh investasi terhadap efisiensi operasional institusi medis.</p>", unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# PEMBUATAN 4 TABS (ALUR CERITA DISESUAIKAN DENGAN LAPORAN)
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs(["🏢 1. Ketimpangan Digital", "🏥 2. Realita Operasional", "💰 3. Realita Kapital", "🎯 4. Kebocoran Investasi"])

# ------------------------------------------
# TAB 1: KETIMPANGAN DIGITAL (ANOVA & KRUSKAL)
# ------------------------------------------
with tab1:
    st.markdown("### Uji Signifikansi Ketimpangan Digital Berdasarkan Kategori")
    
    with st.expander("📘 Panduan Membaca Metrik Komparasi"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Mengingat jumlah sampel tergolong besar, pengujian distribusi normal menggunakan metode <b>Kolmogorov-Smirnov</b>. Setelah validasi asumsi terpenuhi, komparasi antar-kelompok diuji menggunakan parametrik <b>ANOVA</b> (<i>Analysis of Variance</i>) beserta validasi non-parametrik <b>Kruskal-Wallis</b>:
        <ul>
            <li><b><span style='color:#16a34a; font-weight:bold;'>P-value < 0.05:</span></b> Signifikan. Terdapat perbedaan nyata atau ketimpangan yang terbukti secara statistik antar-kelompok.</li>
            <li><b><span style='color:#dc2626; font-weight:bold;'>P-value &ge; 0.05:</span></b> Tidak signifikan. Kategori tersebut secara empiris memiliki rata-rata performa yang setara.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    if not df_uji_beda.empty:
        def color_pvalue(val):
            if isinstance(val, (int, float)):
                color = '#16a34a' if val < 0.05 else '#dc2626'
                return f'color: {color}; font-weight: bold;'
            return ''
            
        st.dataframe(
            df_uji_beda.style.format({
                'P_Value_ANOVA': '{:.5f}',
                'P_Value_Kruskal': '{:.5f}'
            }).map(color_pvalue, subset=['P_Value_ANOVA', 'P_Value_Kruskal']),
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("""
        <div class="insight-box">
            <div class="insight-title">📋 Temuan Strategis Ketimpangan Digital</div>
            <div class="insight-text">
                <ul>
                    <li><b>Jurang Kelas Layanan:</b> Pengujian statistik secara konsisten membuktikan adanya jurang digital yang tajam antar-kelas rumah sakit dengan <i>p-value</i> 0.00001, di mana tingkatan kelas layanan yang lebih tinggi secara mutlak mendominasi penguasaan teknologi.</li>
                    <li><b>Menepis Mitos Kepemilikan:</b> Sebaliknya, pengujian berdasarkan kepemilikan menghasilkan <i>p-value</i> 0.39073, yang mengindikasikan tidak adanya perbedaan signifikan antar-latar belakang instansi. Fakta empiris ini secara lugas menepis mitos bahwa institusi swasta selalu lebih unggul secara teknologi.</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Menunggu injeksi data pada tabel uji komparasi kematangan.")

# ------------------------------------------
# TAB 2: REALITA OPERASIONAL (ILUSI SATUSEHAT & DIKOTOMI DIGITAL)
# ------------------------------------------
with tab2:
    st.markdown("### A. Signifikansi Status Integrasi SatuSehat terhadap Kecepatan Layanan")
    
    with st.expander("📘 Panduan Metrik Welch's T-Test"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Kondisi sampel di lapangan mengalami asimetri drastis di mana kelompok Terhubung SatuSehat berjumlah <b>237 RS</b>, sedangkan yang Belum Terhubung hanya tersisa <b>39 RS</b>. Pengujian komparatif ini mengimplementasikan <b>Welch's T-Test</b> karena sifatnya yang sangat kebal (<i>robust</i>) terhadap sampel yang tidak seimbang guna mencegah pelanggaran asumsi kesamaan varians.
        </div>
        """, unsafe_allow_html=True)
        
    if not df_satusehat.empty:
        st.dataframe(
            df_satusehat.style.format({
                'Rata_Rata_Waktu_Respons_Menit': '{:.2f}',
                'T_Statistik': '{:.4f}',
                'P_Value_Welch': '{:.5f}'
            }),
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("""
        <div class="critical-box">
            <div class="critical-title">🧱 Realita Ilusi SatuSehat</div>
            <div class="critical-text">
                Pengujian statistik komparatif terhadap metrik waktu respons rujukan menghasilkan <i>p-value</i> sebesar 0.71465 (jauh di atas 0.05). Angka signifikansi tersebut membuktikan secara empiris bahwa status integrasi SatuSehat <b>tidak memberikan percepatan layanan secara nyata</b> di lapangan. Fenomena ini menyingkap realita digitalisasi semu, di mana sekadar terhubung ke sistem pusat gagal memangkas birokrasi penanganan tanpa adanya peningkatan mutu teknologi internal secara menyeluruh.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Menunggu injeksi data pada tabel dampak integrasi.")
    
    st.markdown("---")
    
    st.markdown("### B. Batasan Dampak Transformasi Digital (Dikotomi Digital)")
    
    with st.expander("📘 Panduan Metrik Korelasi Spearman"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Pengujian statistik diimplementasikan menggunakan metode korelasi <i>Rank-Order</i> Spearman guna mengakomodasi karakteristik distribusi data operasional yang asimetris serta rentan terhadap anomali pencilan. Arah korelasi negatif menunjukkan hubungan terbalik (contoh: skor kematangan naik, maka waktu tunggu turun).
        </div>
        """, unsafe_allow_html=True)

    if not df_korelasi_ops.empty:
        def color_pvalue_ops(val):
            color = '#16a34a' if val < 0.05 else '#dc2626'
            return f'color: {color}; font-weight: bold;'
            
        st.dataframe(
            df_korelasi_ops.style.format({
                'Spearman_rho': '{:.3f}',
                'P_Value': '{:.5f}'
            }).map(color_pvalue_ops, subset=['P_Value']),
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("""
        <div class="insight-box">
            <div class="insight-title">🚀 Limitasi Fisik Institusi Kesehatan</div>
            <div class="insight-text">
                <ul>
                    <li><b>Akselerasi Layanan Valid:</b> Ekosistem digital terbukti secara nyata memangkas birokrasi penanganan rujukan, terindikasi dari korelasi negatif yang signifikan pada angka -0.281, di mana semakin tinggi kematangan teknologi maka waktu tunggu pasien menjadi semakin singkat.</li>
                    <li><b>Krisis Beban Ekstrem:</b> Pada spektrum sebaliknya, kecanggihan sistem informasi terbukti <b>gagal mengintervensi efisiensi beban fisik</b> fasilitas kesehatan. Hal tersebut divalidasi oleh tidak adanya hubungan yang signifikan terhadap durasi lama rawat inap (LOS) serta persentase keterisian bangsal (BOR). Krisis kepenuhan ranjang murni merupakan defisit infrastruktur medis dasar.</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Menunggu injeksi data pada tabel korelasi metrik operasional.")

# ------------------------------------------
# TAB 3: REALITA KAPITAL (REGRESI MULTIVARIAT & KORELASI)
# ------------------------------------------
with tab3:
    st.markdown("### Uji Faktor Penggerak Kematangan Digital (Regresi OLS HC3)")
    
    with st.expander("📘 Panduan Membaca Metrik Koefisien Beta"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Analisis regresi multivariat ini menggunakan pendekatan <i>robust standard error</i> HC3 untuk mengatasi heteroskedastisitas. Seluruh variabel telah distandardisasi ke dalam wujud <i>Z-Score</i> sehingga koefisien absolutnya dapat saling dikomparasikan secara adil guna menentukan kekuatan pengaruh paling dominan:
        <ul>
            <li><b>Koefisien Beta (<code>Koefisien_Beta</code>):</b> Semakin besar nilai absolutnya, semakin dominan daya ungkit prediktor tersebut.</li>
            <li><b>Signifikansi (<code>P_Value</code>):</b> Jika <i>p-value</i> < 0.05, variabel terbukti berdampak signifikan secara statistik.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    if not df_regresi.empty:
        st.dataframe(
            df_regresi.style.format(precision=4),
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("""
        <div class="insight-box">
            <div class="insight-title">🎯 Realita Dominasi Kapital</div>
            <div class="insight-text">
                <ul>
                    <li><b>Injeksi Pendanaan Mutlak:</b> Hasil pengujian memvalidasi bahwa alokasi anggaran teknologi memiliki kekuatan pengaruh paling dominan secara absolut dengan nilai koefisien beta sebesar 0.5797.</li>
                    <li><b>Hierarki Prioritas:</b> Kekuatan finansial terbukti memegang peranan krusial yang jauh melampaui variabel fisik berupa pengadaan infrastruktur perangkat cerdas (0.2798) serta kesiapan operasional dari staf teknisi (0.1897). Ketersediaan perangkat tidak akan mampu mendorong kematangan optimal tanpa ditopang oleh injeksi pendanaan yang proporsional.</li>
                </ul>
            </div>  
        </div>
        """, unsafe_allow_html=True)

    if not df_korelasi_inv.empty:
        st.markdown("---")
        st.markdown("### Validasi Hubungan Bivariat Tambahan (Korelasi)")
        
        with st.expander("📘 Panduan Membaca Metrik Korelasi"):
            st.markdown("""
            <div style='font-size: 13.5px; color: #334155;'>
            Mengukur seberapa kuat dua variabel bergerak bersamaan. Pengujian menggunakan korelasi Pearson untuk asumsi hubungan linier parametrik dan Spearman untuk distribusi asimetris non-parametrik:
            <ul>
                <li><b>0.80 hingga 1.00:</b> Sangat Kuat (Pergerakan variabel hampir identik)</li>
                <li><b>0.60 hingga 0.79:</b> Kuat</li>
                <li><b>0.40 hingga 0.59:</b> Sedang</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)
            
        st.dataframe(
            df_korelasi_inv.style.format({
                'Pearson_r': '{:.3f}',
                'Spearman_rho': '{:.3f}'
            }),
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("""
        <div class="insight-box">
            <div class="insight-title">🔗 Pembuktian Ganda Kekuatan Modal</div>
            <div class="insight-text">
                Pengujian korelasi bivariat di atas berfungsi sebagai lapis validasi tambahan guna memperkuat temuan regresi sebelumnya. Hasil pengujian Pearson dan Spearman secara konsisten menegaskan bahwa seluruh metrik investasi memiliki korelasi positif yang sangat kuat terhadap skor kematangan digital. Anggaran teknologi tahunan secara absolut mencatatkan kekuatan korelasi tertinggi, membuktikan secara bivariat bahwa fondasi utama keberhasilan digitalisasi institusi kesehatan terletak mutlak pada likuiditas kapital, bukan sekadar ketersediaan perangkat keras.
            </div>
        </div>
        """, unsafe_allow_html=True)

# ------------------------------------------
# TAB 4: KEBOCORAN INVESTASI (ROI GAP)
# ------------------------------------------
with tab4:
    st.markdown("### Audit Kuadran Inefisiensi Anggaran Teknologi")
    st.markdown("<p style='font-size: 14px; color: #475569;'>Visualisasi di bawah memetakan efisiensi injeksi modal terhadap hasil kematangan digital (<i>Investment-to-Maturity Gap</i>). Arahkan kursor pada area <b>blok merah muda</b> untuk melihat daftar institusi yang menyerap alokasi pendanaan jauh di atas rata-rata nasional namun secara paradoks mencatatkan skor digital di bawah rata-rata keseluruhan.</p>", unsafe_allow_html=True)
    
    # 1. Render Plotly Interaktif
    if not df_roi_scatter.empty:
        avg_budget = df_roi_scatter['anggaran_it_tahunan_juta_rupiah'].mean()
        avg_score = df_roi_scatter['skor_kematangan_digital'].mean()
        
        fig = px.scatter(
            df_roi_scatter, 
            x='anggaran_it_tahunan_juta_rupiah', 
            y='skor_kematangan_digital',
            color='kelas_rumah_sakit',
            hover_name='nama_rumah_sakit',
            hover_data={
                'anggaran_it_tahunan_juta_rupiah': ':.1f', 
                'skor_kematangan_digital': ':.1f', 
                'it_roi_index': ':.3f',
                'kelas_rumah_sakit': False
            },
            color_discrete_sequence=px.colors.qualitative.Set1,
            labels={
                'anggaran_it_tahunan_juta_rupiah': 'Alokasi Anggaran Tahunan',
                'skor_kematangan_digital': 'Skor Kematangan Digital'
            }
        )
        
        fig.add_vline(x=avg_budget, line_dash="dash", line_color="red", 
                      annotation_text=f"Rata-rata (Rp {avg_budget:.1f} Juta)", 
                      annotation_position="top right")
        fig.add_hline(y=avg_score, line_dash="dash", line_color="orange", 
                      annotation_text=f"Rata-rata Skor ({avg_score:.1f})", 
                      annotation_position="bottom right")
        
        fig.add_shape(
            type="rect",
            x0=avg_budget, y0=df_roi_scatter['skor_kematangan_digital'].min() - 5,
            x1=df_roi_scatter['anggaran_it_tahunan_juta_rupiah'].max() + 10, y1=avg_score,
            fillcolor="red", opacity=0.1, line_width=0, layer="below"
        )
        
        fig.update_layout(margin=dict(l=20, r=20, t=30, b=20), hovermode="closest")
        st.plotly_chart(fig, use_container_width=True)

    # 2. Render Tabel Top 5
    if not df_roi_gap.empty:
        st.markdown("**Rincian Fasilitas Kesehatan pada Kuadran Inefisiensi Terparah:**")
        st.dataframe(
            df_roi_gap.style.format({
                'anggaran_it_tahunan_juta_rupiah': 'Rp {:.1f} Juta',
                'skor_kematangan_digital': '{:.1f}',
                'it_roi_index': '{:.4f}'
            }),
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("""
        <div class="critical-box">
            <div class="critical-title">⚠️ Bukti Empiris Kebocoran Modal</div>
            <div class="critical-text">
                Analisis spasial di atas secara nyata mengonfirmasi terjadinya kebocoran modal akibat lemahnya tata kelola manajerial. Fakta tersebut sekaligus memberikan peringatan keras kepada pembuat kebijakan bahwa <b>besarnya injeksi finansial tidak akan menjamin keberhasilan transformasi digital</b> apabila tidak diiringi dengan kesiapan struktural dan pengawasan operasional yang ketat. Seluruh institusi pada area merah muda direkomendasikan untuk menjalani audit investigatif secara menyeluruh.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    if df_roi_scatter.empty and df_roi_gap.empty:
        st.warning("Menunggu injeksi data pada tabel sebaran investasi.")