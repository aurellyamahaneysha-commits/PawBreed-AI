
import streamlit as st
from PIL import Image

from model_utils import load_selected_model, predict_image

st.set_page_config(
    page_title="PawBreed AI",
    page_icon="🐱",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f8f9fc;
}
.title {
    text-align: center;
    color: #34495e;
    font-size: 42px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #657786;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="title">🐱 PawBreed AI</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Klasifikasi Ras Kucing Menggunakan Deep Learning</p>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("Identifikasi Ras Kucing")

col1, col2 = st.columns(2)

with col1:
    model_choice = st.selectbox(
        "Pilih Model Deep Learning",
        ["CNN", "CNN Improved", "MobileNetV2"]
    )

    uploaded_file = st.file_uploader(
        "Upload gambar kucing",
        type=["jpg", "jpeg", "png"]
    )

with col2:
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Gambar yang diunggah", width="stretch")

if uploaded_file is not None:
    if st.button("🔍 Mulai Prediksi", use_container_width=True):
        try:
            with st.spinner("Model sedang menganalisis gambar..."):
                model, class_names = load_selected_model(model_choice)

                uploaded_file.seek(0)
                predicted_class, confidence = predict_image(
                    model,
                    uploaded_file,
                    class_names,
                    model_choice
                )

            st.success("Prediksi berhasil!")

            st.subheader("Hasil Prediksi")

            result_col1, result_col2 = st.columns(2)

            with result_col1:
                st.metric("Ras Kucing", predicted_class)

            with result_col2:
                st.metric("Confidence", f"{confidence * 100:.2f}%")

            st.progress(confidence)

            st.caption(
                "Confidence menunjukkan tingkat keyakinan model, "
                "bukan jaminan bahwa prediksi benar."
            )

        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")

st.divider()

st.subheader("Informasi Model")

st.write("""
Aplikasi PawBreed AI menyediakan tiga model klasifikasi:

- **CNN:** Model Convolutional Neural Network dasar.
- **CNN Improved:** CNN dengan Batch Normalization dan empat convolution block.
- **MobileNetV2:** Model transfer learning berbasis ImageNet.
""")

st.caption("PawBreed AI | Klasifikasi 14 Ras Kucing")
