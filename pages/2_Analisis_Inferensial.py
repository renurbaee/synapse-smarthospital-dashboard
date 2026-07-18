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
st.markdown("<div class='section-title' style='margin-top:0;'>🔬 Analisis Inferensial & Uji Hipotesis</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'>Validasi statistik untuk memetakan disrupsi struktural, uji kepatuhan, serta pengaruh investasi terhadap efisiensi operasional rumah sakit.</p>", unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# PEMBUATAN 4 TABS (ALUR CERITA BARU)
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs(["🏢 1. Kesenjangan Struktural", "🏥 2. Dampak Operasional", "💰 3. Faktor Investasi", "🎯 4. Akar Masalah"])

# ------------------------------------------
# TAB 1: KESENJANGAN KELAS & KEPEMILIKAN
# ------------------------------------------
with tab1:
    st.markdown("### Uji Ketimpangan Kematangan Digital (ANOVA)")
    
    with st.expander("📘 Panduan Membaca Metrik: Kolmogorov-Smirnov & ANOVA"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Karena jumlah sampel tergolong besar (N > 50), pengujian distribusi normal menggunakan <b>Kolmogorov-Smirnov (KS)</b> yang jauh lebih <i>robust</i>. Setelah data terbukti normal (p-value > 0.05), komparasi menggunakan <b>Analysis of Variance (ANOVA)</b>:
        <ul>
            <li><b><span style='color:#16a34a; font-weight:bold;'>P-Value < 0.05:</span></b> Signifikan. Terdapat perbedaan nyata/ketimpangan yang terbukti secara statistik.</li>
            <li><b><span style='color:#dc2626; font-weight:bold;'>P-Value &ge; 0.05:</span></b> Tidak signifikan. Kategori tersebut memiliki rata-rata performa yang setara/seimbang.</li>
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
            <div class="insight-title">📋 Temuan Strategis</div>
            <div class="insight-text">
                <ul>
                    <li><b>Jurang Kelas Layanan (Digital Divide):</b> Pengelompokan Kelas RS secara mutlak menunjukkan ketimpangan (P-Value 0.00001). Ini membuktikan bahwa kasta rumah sakit (Tipe A hingga D) secara sistemik menciptakan jurang kesiapan digital yang tajam.</li>
                    <li><b>Mitos Kepemilikan:</b> Sebaliknya, uji instansi Swasta vs Pemerintah tidak signifikan secara statistik (P-Value 0.39073). Fakta ini menepis mitos: instansi Swasta maupun Pemerintah nyatanya memiliki tingkat adopsi teknologi yang <b>setara</b>. Masalahnya bukan pada <i>siapa pemiliknya</i>, melainkan <i>apa kelas/skalanya</i>.</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Menunggu data output/tabel_uji_beda_kematangan.csv")

# ------------------------------------------
# TAB 2: DAMPAK OPERASIONAL & SATUSEHAT
# ------------------------------------------
with tab2:
    st.markdown("### A. Uji Dampak Status Terhubung SatuSehat")
    
    with st.expander("📘 Panduan Metrik: Welch's T-Test (Unbalanced Data)"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Kondisi sampel di lapangan mengalami ketimpangan drastis: Instansi Terhubung berjumlah <b>237 RS</b>, sedangkan yang Belum Terhubung hanya tersisa <b>39 RS</b>. Penggunaan T-Test standar akan memicu bias kesamaan varians.
        Oleh karena itu, pengujian komparatif ini menggunakan <b>Welch's T-Test</b> karena sangat kebal (*robust*) terhadap sampel yang *highly unbalanced*. Jika <b>P-Value < 0.05</b>, barulah terbukti bahwa status SatuSehat benar-benar mempercepat birokrasi layanan.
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
            <div class="critical-title">🧱 Realita "Pseudo-Digitalization" (Digitalisasi Kosmetik)</div>
            <div class="critical-text">
                Berdasarkan uji Welch (p-value 0.71465 > 0.05), secara statistik <b>tidak terdapat perbedaan kecepatan operasional yang bermakna</b> antara RS yang terhubung SatuSehat maupun yang tidak. Selisih ~1.4 menit murni terjadi akibat fluktuasi acak.
                <br><br><b>Kesimpulan:</b> Status biner "Terhubung" masih sebatas pemenuhan kewajiban regulasi di atas kertas. Untuk memangkas antrean rujukan, Kemenkes harus mendorong perbaikan kualitas <b>Sistem IT Internal (Skor Kematangan)</b>, bukan sekadar memburu "centang hijau" integrasi eksternal.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Menunggu data output/tabel_dampak_satusehat.csv")
    
    st.markdown("---")
    
    st.markdown("### B. Uji Signifikansi Kematangan Digital Terhadap Layanan")
    
    with st.expander("📘 Panduan Metrik: Korelasi Spearman & P-Value"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Mengukur kekuatan hubungan (*Spearman &rho;*). Jika angka negatif (-), berarti hubungan terbalik (Kematangan digital naik, waktu tunggu rujukan turun). Jika <b>P-Value < 0.05</b>, hubungan tersebut terbukti valid bukan karena kebetulan.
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
            <div class="insight-title">🚀 Dampak Internal & Batas Kemampuan (The Physical Limit)</div>
            <div class="insight-text">
                <ul>
                    <li><b>Akselerasi Layanan Valid:</b> Berbeda dengan sekadar integrasi luar (SatuSehat), perbaikan Kematangan Digital Internal secara terukur mampu <b>mempercepat waktu rujukan</b> secara signifikan (P-Value 0.00001, korelasi negatif).</li>
                    <li><b>Krisis Infrastruktur:</b> Tingginya skor digital (p-value merah > 0.05) terbukti tidak mampu menyelesaikan krisis <i>overcapacity</i> fisik (Lama Inap/BOR). Masalah ruang kepenuhan murni karena defisit ranjang/dokter, <b>bukan</b> hal yang bisa diselesaikan sekadar dengan aplikasi canggih.</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Menunggu data output/tabel_korelasi_operasional.csv")

# ------------------------------------------
# TAB 3: KORELASI INVESTASI & ROI GAP (BARU)
# ------------------------------------------
with tab3:
    st.markdown("### A. Uji Faktor Pendorong Kematangan Digital")
    
    with st.expander("📘 Panduan Membaca Metrik: Korelasi (Pearson & Spearman)"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Mengukur seberapa kuat dua variabel bergerak bersamaan.
        <ul>
            <li><b>0.80 s.d 1.00:</b> Sangat Kuat <i>(Pergerakan variabel hampir identik)</i></li>
            <li><b>0.60 s.d 0.79:</b> Kuat</li>
            <li><b>0.40 s.d 0.59:</b> Sedang</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    if not df_korelasi_inv.empty:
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
            <div class="insight-title">📋 Ringkasan Eksekutif</div>
            <div class="insight-text">
                <ul>
                    <li><b>Padat Modal <i>(Capital Intensive)</i>:</b> Anggaran IT Tahunan merupakan prediktor paling dominan terhadap skor kematangan digital (Pearson 0.821).</li>
                    <li><b>Hierarki Prioritas:</b> Infrastruktur fisik (Perangkat IoT, r = 0.656) berada di lapis kedua, disusul ketersediaan SDM (Staf IT, r = 0.539). Transformasi digital RS sangat bergantung pada kekuatan finansial.</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    
    # ------------------------------------------
    # BAGIAN B: INVESTMENT-TO-MATURITY GAP
    # ------------------------------------------
    st.markdown("### B. Audit Inefisiensi Anggaran (Investment-to-Maturity Gap)")
    st.markdown("<p style='font-size: 14px; color: #475569;'>Visualisasi di bawah memetakan efisiensi modal terhadap hasil digitalisasi. Arahkan kursor pada area <b>blok merah muda (Kuadran Inefisiensi)</b> untuk melihat institusi yang menyerap anggaran di atas rata-rata namun menghasilkan skor digital di bawah rata-rata.</p>", unsafe_allow_html=True)
    
    # 1. Render Plotly Interaktif
    if not df_roi_scatter.empty:
        avg_budget = df_roi_scatter['anggaran_it_tahunan_juta_rupiah'].mean()
        avg_score = df_roi_scatter['skor_kematangan_digital'].mean()
        
        # Buat Scatter Plot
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
                'anggaran_it_tahunan_juta_rupiah': 'Anggaran IT Tahunan (Juta Rupiah)',
                'skor_kematangan_digital': 'Skor Kematangan Digital'
            }
        )
        
        # Tambah garis rata-rata (Threshold)
        fig.add_vline(x=avg_budget, line_dash="dash", line_color="red", 
                      annotation_text=f"Rata-rata (Rp {avg_budget:.1f} Juta)", 
                      annotation_position="top right")
        fig.add_hline(y=avg_score, line_dash="dash", line_color="orange", 
                      annotation_text=f"Rata-rata Skor ({avg_score:.1f})", 
                      annotation_position="bottom right")
        
        # Tambah blok warna merah muda (Kuadran Inefisiensi)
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
        st.markdown("**Tabel Peringkat 5 Institusi Paling Inefisien (Indeks ROI Terendah):**")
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
            <div class="critical-title">⚠️ Bukti Empiris "Bakar Uang" (Inefisiensi Kapital)</div>
            <div class="critical-text">
                Meski regresi pada tab selanjutnya membuktikan anggaran adalah faktor terkuat, analisis ROI ini memberikan <i>warning</i> yang keras: <b>Injeksi finansial tidak otomatis menjamin suksesnya digitalisasi tanpa tata kelola (governance) yang ketat.</b>
                <br><br>Institusi di dalam kuadran merah muda menderita kelumpuhan penyerapan teknologi (<i>Gap Investasi</i>). Kemenkes direkomendasikan melakukan audit investigatif terhadap daftar anomali ini untuk membongkar <i>bottleneck</i> struktural sebelum pencairan anggaran periode selanjutnya disetujui.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    if df_roi_scatter.empty and df_roi_gap.empty:
        st.warning("Menunggu data output/tabel_roi_gap.csv dan data_roi_scatter.csv")

# ------------------------------------------
# TAB 4: REGRESI MULTIVARIAT
# ------------------------------------------
with tab4:
    st.markdown("### Uji Pengaruh Prediktor Utama (Regresi Multivariat)")
    
    with st.expander("📘 Panduan Membaca Metrik: Koefisien Regresi"):
        st.markdown("""
        <div style='font-size: 13.5px; color: #334155;'>
        Karena data telah disetarakan skalanya (Z-Score), Anda dapat membandingkan daya ungkit antar variabel secara langsung:
        <ul>
            <li><b>Koefisien Beta (<code>Koefisien_Beta</code>):</b> Semakin besar nilai absolutnya, semakin dominan pengaruhnya.</li>
            <li><b>Signifikansi (<code>P_Value</code>):</b> Jika < 0.05, variabel terbukti signifikan untuk kebijakan.</li>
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
            <div class="insight-title">🎯 Rekomendasi Manajerial</div>
            <div class="insight-text">
                <ul>
                    <li><b>Validasi Prediktor:</b> Ketiga variabel pendorong (Anggaran, IoT, Staf IT) tervalidasi mutlak memiliki pengaruh signifikan (P_Value = 0.000 < 0.05).</li>
                    <li><b>Bobot Pengaruh:</b> <b>Anggaran IT</b> merupakan daya ungkit terbesar (Koefisien Beta: 0.5797), disusul <b>IoT</b> (0.2798), dan <b>SDM IT</b> (0.1897).</li>
                    <li><b>Strategi Eksekusi:</b> Kebijakan harus holistik. Guyuran anggaran wajib diprioritaskan, namun penyediaan <i>hardware</i> dan rekrutmen talenta IT harus dieksekusi berbarengan untuk ROI optimal.</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)