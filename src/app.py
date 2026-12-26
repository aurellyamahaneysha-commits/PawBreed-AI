
import streamlit as st
from pathlib import Path
import sys

# ==========================================
# 1. KONFIGURASI APLIKASI
# ==========================================

st.set_page_config(
    page_title="PawBreed AI",
    page_icon="🐱",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = BASE_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


# ==========================================
# 2. DESAIN TAMPILAN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #f7f8fc;
}

.title {
    font-size: 42px;
    font-weight: 800;
    color: #35436b;
}

.subtitle {
    font-size: 18px;
    color: #68738b;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #e8f1ff;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.markdown(
    '<p class="title">🐱 PawBreed AI</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Cat Breed Classification Using Deep Learning</p>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 4. INFORMASI APLIKASI
# ==========================================

st.markdown("""
### Selamat Datang di PawBreed AI!

Aplikasi ini menggunakan teknologi Deep Learning
untuk mengenali ras kucing berdasarkan gambar.

Unggah gambar kucing dan pilih model AI
untuk mendapatkan hasil klasifikasi.
""")


# ==========================================
# 5. INPUT GAMBAR DAN MODEL
# ==========================================

col1, col2 = st.columns(2)

with col1:
    st.subheader("📸 Upload Cat Image")

    uploaded_file = st.file_uploader(
        "Pilih gambar kucing",
        type=["jpg", "jpeg", "png"]
    )

with col2:
    st.subheader("🤖 Model Selection")

    model_choice = st.selectbox(
        "Pilih model klasifikasi",
        ["CNN", "MobileNetV2"]
    )


# ==========================================
# 6. MENAMPILKAN GAMBAR
# ==========================================

if uploaded_file is not None:

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            uploaded_file,
            caption="Gambar kucing yang diunggah",
            use_container_width=True
        )

    with col2:
        st.subheader("Hasil Klasifikasi")

        st.info(
            f"Model pilihan: {model_choice}"
        )

        st.warning(
            "Model akan diintegrasikan setelah "
            "proses training dan evaluasi selesai."
        )


# ==========================================
# 7. FOOTER
# ==========================================

st.divider()

st.caption(
    "PawBreed AI | Cat Breed Classification Project"
)
