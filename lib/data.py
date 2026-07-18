import pandas as pd
import streamlit as st
import os

@st.cache_data
def load_data():
    """
    Fungsi utama untuk memuat dataset final yang sudah memiliki 
    label klaster K-Means dari folder output.
    Data ini digunakan untuk visualisasi umum di Beranda dan Profil Klasterisasi.
    """
    # Mengarahkan path relatif ke dalam folder output
    file_path = os.path.join("output", "dataset_smart_hospital_dashboard_FINAL.csv")
    
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        st.error(f"⚠️ Error: File '{file_path}' tidak ditemukan. Pastikan Jupyter Notebook sudah di-run dan berhasil menyimpan output.")
        # Return dataframe kosong dengan kolom yang diharapkan agar dashboard tidak crash total
        return pd.DataFrame(columns=[
            'skor_kematangan_digital', 'tingkat_keterisian_tempat_tidur_persen', 
            'rata_rata_waktu_respons_rujukan_menit', 'nama_klaster', 'cluster_id'
        ])

@st.cache_data
def load_stat_tables():
    """
    Fungsi khusus untuk memuat tabel-tabel hasil hitungan statistik inferensial.
    Mengembalikan dictionary berisi kumpulan dataframe agar mudah dipanggil.
    """
    tables = {}
    
    try:
        # Load tabel-tabel inferensial utama
        tables['uji_beda'] = pd.read_csv(os.path.join("output", "tabel_uji_beda_kematangan.csv"))
        tables['korelasi_inv'] = pd.read_csv(os.path.join("output", "tabel_korelasi_investasi.csv"))
        tables['regresi'] = pd.read_csv(os.path.join("output", "tabel_regresi_multivariat.csv"))
        tables['korelasi_ops'] = pd.read_csv(os.path.join("output", "tabel_korelasi_operasional.csv"))
        tables['satusehat'] = pd.read_csv(os.path.join("output", "tabel_dampak_satusehat.csv"))        
        tables['roi_gap'] = pd.read_csv(os.path.join("output", "tabel_roi_gap.csv"))
        tables['roi_scatter'] = pd.read_csv(os.path.join("output", "data_roi_scatter.csv"))
        
        # Load tabel klaster dan prioritas
        tables['profil_klaster'] = pd.read_csv(os.path.join("output", "tabel_profil_klaster.csv"))
        tables['top5_prioritas'] = pd.read_csv(os.path.join("output", "tabel_top5_prioritas_intervensi.csv"))
        
    except FileNotFoundError as e:
        st.warning(f"⚠️ Beberapa file output statistik belum lengkap. Detail: {e}")
        
    return tables