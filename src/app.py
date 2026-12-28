
import streamlit as st
from PIL import Image

from model_utils import load_selected_model, predict_image

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PawBreed AI",
    page_icon="🐱",
    layout="wide"
)

# ==========================================
# PINK THEME - CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #fff7fb 0%, #fff0f6 50%, #fff8fc 100%);
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Hide Streamlit default menu/footer */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* Header */
.hero {
    background: linear-gradient(120deg, #f7a8c8, #e879a9);
    padding: 35px 30px;
    border-radius: 25px;
    text-align: center;
    color: white;
    box-shadow: 0 8px 25px rgba(220, 100, 150, 0.18);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #fff7fb;
    font-size: 17px;
    margin-bottom: 0;
}

/* Section headings */
h2, h3 {
    color: #bd4f83 !important;
    font-weight: 700 !important;
}

/* General text */
p, label, .stMarkdown {
    color: #684b5a;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.85);
    border: 1px solid #f8d4e3;
    border-radius: 20px;
    padding: 15px;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    border-radius: 12px;
    border-color: #f2b8d0;
    background-color: white;
}

/* File uploader */
div[data-testid="stFileUploader"] {
    background: #fffafd;
    border: 2px dashed #e99abb;
    border-radius: 18px;
    padding: 15px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #e879a9, #d95f96);
    color: white !important;
    border: none;
    border-radius: 14px;
    padding: 12px 20px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #d95f96, #c94d87);
    color: white !important;
    border: none;
    transform: translateY(-2px);
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #fff3f8;
    border: 1px solid #f4c6da;
    padding: 18px;
    border-radius: 16px;
}

div[data-testid="stMetricLabel"] {
    color: #a64e78;
}

div[data-testid="stMetricValue"] {
    color: #c34f85;
    font-weight: 800;
}

/* Progress bar */
.stProgress > div > div > div > div {
    background-color: #df75a4;
}

/* Images */
img {
    border-radius: 16px;
}

/* Divider */
hr {
    border-color: #f3cadd;
}

/* Captions */
.stCaption {
    color: #a2788e;
}

/* Info model cards */
.model-card {
    background: white;
    border: 1px solid #f5ccdd;
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    height: 100%;
    box-shadow: 0 4px 14px rgba(210, 100, 145, 0.07);
}

.model-card h4 {
    color: #c34f85;
    margin-bottom: 8px;
}

.model-card p {
    color: #806477;
    font-size: 14px;
}

/* Responsive */
@media (max-width: 768px) {
    .hero {
        padding: 25px 15px;
    }

    .hero h1 {
        font-size: 30px;
    }

    .hero p {
        font-size: 14px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🐱 PawBreed AI</h1>
    <p>Discover Your Cat's Breed with Artificial Intelligence</p>
    <p>✨ Smart Cat Breed Classification • 14 Cat Breeds ✨</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# INTRODUCTION
# ==========================================

st.markdown("## 💗 Welcome to PawBreed AI")

st.write(
    "Kenali ras kucing melalui teknologi Deep Learning. "
    "Unggah gambar kucing, pilih model AI, dan lihat hasil identifikasinya!"
)

st.divider()

# ==========================================
# CAT IDENTIFICATION
# ==========================================

st.markdown("## 🐾 Identifikasi Ras Kucing")

col1, col2 = st.columns(2, gap="large")

with col1:

    with st.container(border=True):

        st.markdown("### 🎀 Pengaturan Model")

        model_choice = st.selectbox(
            "Pilih Model Deep Learning",
            ["CNN", "CNN Improved", "MobileNetV2"]
        )

        uploaded_file = st.file_uploader(
            "Upload gambar kucing",
            type=["jpg", "jpeg", "png"]
        )

        st.caption(
            "Format yang didukung: JPG, JPEG, dan PNG."
        )

with col2:

    with st.container(border=True):

        st.markdown("### 🖼️ Preview Gambar")

        if uploaded_file is not None:

            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Gambar yang diunggah",
                width="stretch"
            )

        else:

            st.markdown("""
            <div style="
                background:#fff5fa;
                border:2px dashed #e9a3c2;
                border-radius:18px;
                padding:65px 15px;
                text-align:center;
            ">
                <div style="font-size:55px;">🐱</div>
                <h4 style="color:#c45a89;">Your Cat Image Here</h4>
                <p style="color:#987589;">
                    Upload gambar untuk memulai identifikasi
                </p>
            </div>
            """, unsafe_allow_html=True)

# ==========================================
# PREDICTION
# ==========================================

if uploaded_file is not None:

    st.markdown("")

    if st.button(
        "🔍 Mulai Prediksi",
        use_container_width=True
    ):

        try:

            with st.spinner("💗 Model sedang menganalisis gambar..."):

                model, class_names = load_selected_model(model_choice)

                uploaded_file.seek(0)

                predicted_class, confidence = predict_image(
                    model,
                    uploaded_file,
                    class_names,
                    model_choice
                )

            st.success("Prediksi berhasil!")

            st.markdown("## 🌸 Hasil Prediksi")

            result_col1, result_col2 = st.columns(2)

            with result_col1:

                st.metric(
                    "🐱 Ras Kucing",
                    predicted_class
                )

            with result_col2:

                st.metric(
                    "💗 Confidence",
                    f"{confidence * 100:.2f}%"
                )

            st.progress(confidence)

            st.caption(
                "Confidence menunjukkan tingkat keyakinan model, "
                "bukan jaminan bahwa prediksi benar."
            )

        except Exception as e:

            st.error(f"Terjadi kesalahan: {e}")

# ==========================================
# MODEL INFORMATION
# ==========================================

st.divider()

st.markdown("## 🎀 Mengenal Model AI")

st.write(
    "PawBreed AI menggunakan tiga pendekatan Deep Learning "
    "untuk membandingkan kemampuan klasifikasi ras kucing."
)

info1, info2, info3 = st.columns(3, gap="medium")

with info1:

    st.markdown("""
    <div class="model-card">
        <div style="font-size:35px;">🧠</div>
        <h4>CNN</h4>
        <p>Model dasar yang mempelajari fitur gambar dari awal.</p>
    </div>
    """, unsafe_allow_html=True)

with info2:

    st.markdown("""
    <div class="model-card">
        <div style="font-size:35px;">✨</div>
        <h4>CNN Improved</h4>
        <p>Pengembangan CNN dengan empat convolution block.</p>
    </div>
    """, unsafe_allow_html=True)

with info3:

    st.markdown("""
    <div class="model-card">
        <div style="font-size:35px;">🚀</div>
        <h4>MobileNetV2</h4>
        <p>Model transfer learning berbasis ImageNet.</p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="
    text-align:center;
    padding:20px;
    color:#a66b88;
">
    <h3 style="color:#c34f85;">🐾 PawBreed AI</h3>
    <p>Cat Breed Classification with Deep Learning</p>
    <p style="font-size:13px;">
        Made with 💗 | 14 Cat Breeds | CNN • CNN Improved • MobileNetV2
    </p>
</div>
""", unsafe_allow_html=True)
