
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

from model_utils import load_selected_model, predict_image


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
    padding: 22px;
    border-radius: 15px;
    background-color: #e8f1ff;
}

div.stButton > button {
    background-color: #52699d;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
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

PawBreed AI merupakan aplikasi klasifikasi ras kucing
menggunakan teknologi Deep Learning.

Unggah gambar kucing, pilih model AI, dan dapatkan
hasil prediksi ras kucing secara otomatis.
""")

st.info(
    "Aplikasi mendukung 14 kategori ras kucing "
    "dengan dua pilihan model: CNN dan MobileNetV2."
)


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
# 6. PROSES PREDIKSI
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
        st.subheader("🔍 Hasil Klasifikasi")

        if st.button("Mulai Prediksi", use_container_width=True):

            try:
                with st.spinner(
                    f"Memuat model {model_choice} dan melakukan prediksi..."
                ):

                    model, class_names = load_selected_model(
                        model_choice
                    )

                    predicted_class, confidence = predict_image(
                        model,
                        uploaded_file,
                        class_names,
                        model_choice
                    )

                st.success("Prediksi berhasil!")

                st.markdown(
                    f"""
                    <div class="result-box">
                        <h3>🐱 Predicted Cat Breed</h3>
                        <h2>{predicted_class}</h2>
                        <h3>Confidence: {confidence * 100:.2f}%</h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.progress(
                    min(max(confidence, 0.0), 1.0)
                )

                st.caption(
                    f"Model yang digunakan: {model_choice}"
                )

            except Exception as error:
                st.error(
                    f"Terjadi kesalahan saat prediksi: {error}"
                )

else:
    st.warning(
        "Silakan unggah gambar kucing terlebih dahulu "
        "untuk memulai klasifikasi."
    )


# ==========================================
# 7. FOOTER
# ==========================================

st.divider()

st.caption(
    "PawBreed AI | Cat Breed Classification Project"
)
