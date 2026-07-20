import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from lib.theme import setup
from lib.data import load_data, load_stat_tables

# 1. Setup Tema Halaman
setup("Audit Institusi")

# 2. Load Data Utama dan Profil Klaster
df_utama = load_data()
tables = load_stat_tables()
df_profil = tables.get('profil_klaster', pd.DataFrame())

st.markdown("<div class='section-title' style='margin-top:0;'>🏥 Audit Profil Institusi Medis</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b; font-size:14.5px;'>Lakukan pencarian spesifik untuk membedah performa tunggal fasilitas kesehatan dan membandingkannya secara langsung dengan standar klaster nasional tanpa harus mengolah data mentah.</p>", unsafe_allow_html=True)
st.markdown("---")

if not df_utama.empty and not df_profil.empty and 'provinsi' in df_utama.columns:
    # ==========================================
    # KONTROL FILTER (CASCADING DROPDOWN BERTINGKAT)
    # ==========================================
    col_filter1, col_filter2 = st.columns(2)
    
    with col_filter1:
        # Dropdown Provinsi (index=None agar kosong di awal)
        list_provinsi = sorted(df_utama['provinsi'].dropna().unique())
        selected_prov = st.selectbox(
            "🗺️ Pilih Provinsi:", 
            list_provinsi, 
            index=None, 
            placeholder="Pilih Provinsi..."
        )
    
    with col_filter2:
        # Jika provinsi sudah dipilih, munculkan daftar RS terkait
        if selected_prov:
            df_filtered_prov = df_utama[df_utama['provinsi'] == selected_prov]
            list_rs = sorted(df_filtered_prov['nama_rumah_sakit'].dropna().unique())
            selected_rs = st.selectbox(
                "🏥 Pilih Rumah Sakit:", 
                list_rs, 
                index=None, 
                placeholder="Pilih Rumah Sakit..."
            )
        # Jika belum, kunci dropdown kedua
        else:
            selected_rs = st.selectbox(
                "🏥 Pilih Rumah Sakit:", 
                ["Pilih Provinsi terlebih dahulu..."], 
                disabled=True
            )

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    # ==========================================
    # EKSTRAKSI DATA & RENDER VISUALISASI 
    # (Hanya berjalan jika RS sudah dipilih)
    # ==========================================
    if selected_prov and selected_rs and selected_rs != "Pilih Provinsi terlebih dahulu...":
        
        # 1. Data RS Spesifik
        rs_data = df_filtered_prov[df_filtered_prov['nama_rumah_sakit'] == selected_rs].iloc[0]
        klaster_rs = rs_data.get('nama_klaster', 'Tidak Tersedia')
        
        # 2. Data Rata-rata dari tabel Profil Klaster
        avg_data = df_profil[df_profil['Nama_Klaster'] == klaster_rs].iloc[0]

        # ==========================================
        # KARTU PROFIL DASAR (Dengan fungsi .get anti-crash)
        # ==========================================
        st.markdown(f"### 📋 Profil Operasional: {selected_rs}")
        
        c1, c2, c3, c4 = st.columns(4)
        c1.info(f"**Kelas:** {rs_data.get('kelas_rumah_sakit', 'N/A')}")
        
        # Amankan KeyError dengan mencoba beberapa kemungkinan nama kolom
        kepemilikan = rs_data.get('kepemilikan_rumah_sakit', rs_data.get('kepemilikan', rs_data.get('jenis_kepemilikan', 'N/A')))
        c2.info(f"**Tipe:** {kepemilikan}")
        
        c3.success(f"**SatuSehat:** {rs_data.get('status_terhubung_satusehat', 'N/A')}")
        c4.warning(f"**Diagnosis:** {klaster_rs}")
        
        st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)

        # ==========================================
        # KARTU METRIK KOMPARATIF (DELTA)
        # ==========================================
        st.markdown("### 📊 Komparasi Performa Terhadap Standar Klaster")
        
        m1, m2, m3 = st.columns(3)
        
        # Metrik 1: Skor Digital
        delta_digital = rs_data['skor_kematangan_digital'] - avg_data['skor_kematangan_digital']
        m1.metric(
            label="Skor Kematangan Digital", 
            value=f"{rs_data['skor_kematangan_digital']:.1f}", 
            delta=f"{delta_digital:.1f} Poin",
            delta_color="normal" 
        )
        
        # Metrik 2: BOR Keterisian
        delta_bor = rs_data['tingkat_keterisian_tempat_tidur_persen'] - avg_data['tingkat_keterisian_tempat_tidur_persen']
        m2.metric(
            label="BOR Keterisian Bangsal", 
            value=f"{rs_data['tingkat_keterisian_tempat_tidur_persen']:.1f}%", 
            delta=f"{delta_bor:.1f}%",
            delta_color="inverse" 
        )
        
        # Metrik 3: Waktu Respons
        delta_waktu = rs_data['rata_rata_waktu_respons_rujukan_menit'] - avg_data['rata_rata_waktu_respons_rujukan_menit']
        m3.metric(
            label="Waktu Respons Rujukan", 
            value=f"{rs_data['rata_rata_waktu_respons_rujukan_menit']:.1f} Menit", 
            delta=f"{delta_waktu:.1f} Menit",
            delta_color="inverse" 
        )

        st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)

        # ==========================================
        # VISUALISASI RADAR CHART & REKOMENDASI AI
        # ==========================================
        col_chart, col_recom = st.columns([1.2, 1])
        
        with col_chart:
            st.markdown("**Pemetaan Kinerja (Skala Normalisasi)**")
            
            # --- 1. SETTING MIN-MAX UNTUK NORMALISASI ---
            # Kita pakai nilai global (seluruh RS) biar adil
            min_digital = df_utama['skor_kematangan_digital'].min()
            max_digital = df_utama['skor_kematangan_digital'].max()
            
            min_bor = df_utama['tingkat_keterisian_tempat_tidur_persen'].min()
            max_bor = df_utama['tingkat_keterisian_tempat_tidur_persen'].max()
            
            min_waktu = df_utama['rata_rata_waktu_respons_rujukan_menit'].min()
            max_waktu = df_utama['rata_rata_waktu_respons_rujukan_menit'].max()

            # Fungsi Normalisasi (0-100, dimana 100 selalu "Terbaik")
            def norm_better_high(val, min_v, max_v): return ((val - min_v) / (max_v - min_v)) * 100
            def norm_better_low(val, min_v, max_v): return ((max_v - val) / (max_v - min_v)) * 100

            categories = ['Skor Digital', 'Efisiensi BOR', 'Kecepatan Respons']
            
            # Koordinat untuk Plot (0-100)
            rs_plot = [
                norm_better_high(rs_data['skor_kematangan_digital'], min_digital, max_digital),
                norm_better_low(rs_data['tingkat_keterisian_tempat_tidur_persen'], min_bor, max_bor),
                norm_better_low(rs_data['rata_rata_waktu_respons_rujukan_menit'], min_waktu, max_waktu)
            ]
            
            avg_plot = [
                norm_better_high(avg_data['skor_kematangan_digital'], min_digital, max_digital),
                norm_better_low(avg_data['tingkat_keterisian_tempat_tidur_persen'], min_bor, max_bor),
                norm_better_low(avg_data['rata_rata_waktu_respons_rujukan_menit'], min_waktu, max_waktu)
            ]

            # Raw Data untuk Hover (diinject ke customdata)
            raw_data = [
                rs_data['skor_kematangan_digital'],
                rs_data['tingkat_keterisian_tempat_tidur_persen'],
                rs_data['rata_rata_waktu_respons_rujukan_menit']
            ]

            fig = go.Figure()
            
            # Tambahkan trace RS
            fig.add_trace(go.Scatterpolar(
                r=rs_plot + [rs_plot[0]], 
                theta=categories + [categories[0]], 
                fill='toself', 
                name=f'{selected_rs}', 
                line_color='#185FA5',
                customdata=raw_data + [raw_data[0]], # Masukin data asli ke sini
                hovertemplate='%{theta}: %{customdata:.1f}<extra></extra>' # Tampilkan data asli
            ))
            
            # Tambahkan trace Klaster
            fig.add_trace(go.Scatterpolar(
                r=avg_plot + [avg_plot[0]], 
                theta=categories + [categories[0]], 
                fill='toself', 
                name='Rata-rata Klaster', 
                line_color='#d05a4e', 
                opacity=0.6,
                showlegend=True
            ))
            
            fig.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                showlegend=True, margin=dict(l=40, r=40, t=20, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5)
            )
            st.plotly_chart(fig, use_container_width=True)
            st.caption("Grafik dinormalisasi 0-100 (Lebih luas = Lebih baik). Arahkan kursor untuk melihat nilai asli.")
        with col_recom:
            st.markdown("**Analisis Kedudukan (Percentile)**")
            
            # Aman dari missing persentil
            persentil = rs_data.get('persentil_digital_klaster', 0)
            st.info(f"Dalam klaster **{klaster_rs}**, pencapaian kematangan digital institusi ini berhasil mengungguli **{persentil:.1f}%** rumah sakit lainnya.")
            
            st.markdown("**Rekomendasi Aksi Cepat (Auto-Generated)**")
            
            rekomendasi = ""
            if rs_data['tingkat_keterisian_tempat_tidur_persen'] > 80:
                rekomendasi += "🚨 **Krisis Fisik Ekstrem:** Rasio keterisian melampaui batas wajar. Tunda injeksi dana pengadaan perangkat lunak, alihkan anggaran seketika untuk ekspansi kapasitas bangsal darurat dan penambahan dokter jaga.\n\n"
            if rs_data['skor_kematangan_digital'] < 50:
                rekomendasi += "💻 **Defisit Teknologi Dasar:** Infrastruktur digital sangat tertinggal. Wajib dialokasikan anggaran IT darurat dengan fokus utama pada pengadaan sistem rekam medis elektronik.\n\n"
            if rs_data['rata_rata_waktu_respons_rujukan_menit'] > 60:
                rekomendasi += "⏱️ **Hambatan Birokrasi Akut:** Waktu penanganan rujukan melampaui batas toleransi satu jam. Segera eksekusi audit tata kelola alur kerja staf operasional administratif.\n\n"
            
            if rekomendasi == "":
                rekomendasi = "✅ **Kondisi Operasional Stabil:** Seluruh metrik inti berada dalam ambang batas toleransi operasional yang sangat baik. Pertahankan tata kelola manajemen yang sudah berjalan."
                
            st.markdown(f"<div style='background-color:#fdf6ec; border-left:4px solid #f59e0b; padding:16px; border-radius:4px; font-size:13.5px; color:#6b3631;'>{rekomendasi}</div>", unsafe_allow_html=True)

    # Tambahkan ucapan sapaan jika RS belum dipilih
    elif selected_prov and not selected_rs:
        st.info("👆 Silakan pilih rumah sakit pada menu di atas untuk memulai proses audit operasional.")

else:
    st.error("⚠️ Dataset utama belum diperbarui. Pastikan skrip komputasi akhir di Jupyter Notebook telah dieksekusi.")