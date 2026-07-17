import streamlit as st

def setup(page_title: str):
    # Konfigurasi Halaman Dasar
    st.set_page_config(page_title=f"Smart Hospital · {page_title}", page_icon="🏥", layout="wide")
    
    CUSTOM_CSS = """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        .stApp { background: #eef1f4; }
        html, body, [class*="css"], .reportview-container, .main, div, span, p { font-family: 'Inter', sans-serif; }
        #MainMenu, footer, .stAppDeployButton { visibility:hidden; display:none; }
        header[data-testid="stHeader"] { background: transparent; }
        
        /* --- TAMBAHAN: Membatasi Lebar Layar & Menambah Margin Tengah --- */
        .block-container { 
            padding-top: 2rem; 
            padding-bottom: 3rem; 
            max-width: 1280px !important; 
            padding-left: 5% !important;  
            padding-right: 5% !important; 
        }
        
        /* --- KOMPONEN HERO --- */
        .hero-container { text-align: center; padding: 10px 10px 20px 10px; }
        .hero-title { font-size: 42px; font-weight: 700; color: #16202b; letter-spacing: -0.02em; margin-bottom: 8px; }
        .hero-sub { font-size: 15px; color: #64748b; max-width: 800px; margin: 0 auto; line-height: 1.6; }
        .hero-highlight { color: #d05a4e; font-weight: 600; }
        
        /* --- KOMPONEN KARTU STATISTIK --- */
        .stat-card { background: #ffffff; border-radius: 16px; padding: 24px 14px; box-shadow: 0 1px 3px rgba(16,32,48,.07); text-align: center; border-bottom: 4px solid #185FA5; height: 100%; }
        .stat-val { font-size: 36px; font-weight: 700; color: #16202b; line-height: 1; margin-bottom: 6px; }
        .stat-lbl { font-size: 13.5px; color: #64748b; font-weight: 500; }
        
        /* --- KOMPONEN JUDUL BAGIAN --- */
        .section-title { font-size: 21px; font-weight: 700; color: #16202b; margin: 32px 0 16px 0; letter-spacing: -0.01em; }
        
        /* --- KOMPONEN KARTU LANGKAH (STEPS) --- */
        .step-card { background: #ffffff; border-radius: 14px; padding: 20px; box-shadow: 0 1px 3px rgba(16,32,48,.07); height: 100%; border-top: 4px solid #cbd5e1; }
        .step-num { font-size: 11px; font-weight: 800; color: #185FA5; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 6px; }
        .step-title { font-size: 16px; font-weight: 700; color: #16202b; margin-bottom: 8px; }
        .step-desc { font-size: 13px; color: #64748b; line-height: 1.55; }
        
        /* --- KOTAK CATATAN (NOTE BOX) --- */
        .note-box { background: #f8fafc; border-left: 4px solid #185FA5; padding: 18px 22px; border-radius: 0 14px 14px 0; height: 100%; box-shadow: 0 1px 2px rgba(0,0,0,0.05); }
        .note-title { font-size: 14px; font-weight: 700; color: #1e293b; margin-bottom: 8px; display: flex; align-items: center; gap: 8px; }
        .note-content { font-size: 13px; color: #475569; line-height: 1.6; }
        .note-list { margin: 8px 0 0 18px; padding: 0; }
        
        .note-box-warn { background: #fdf6ec; border-left: 4px solid #d05a4e; }
        .note-box-warn .note-title { color: #8a2a21; }
        .note-box-warn .note-content { color: #6b3631; }
        .highlight-text { font-weight: 600; color: #16202b; }

        /* Sidebar Styling */
        [data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e2e7ee; }
    </style>
    """
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)