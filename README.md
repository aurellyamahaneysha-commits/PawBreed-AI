# PawBreed AI 🐱

**Klasifikasi Ras Kucing Menggunakan Deep Learning dengan CNN, CNN Improved, dan MobileNetV2**

## 📌 Deskripsi Proyek

PawBreed AI merupakan aplikasi berbasis web untuk mengidentifikasi ras kucing menggunakan teknologi Deep Learning. Aplikasi ini dikembangkan dengan tiga model klasifikasi, yaitu Convolutional Neural Network (CNN), CNN Improved, dan MobileNetV2.

Pengguna dapat mengunggah gambar kucing, memilih model yang ingin digunakan, kemudian memperoleh hasil prediksi berupa nama ras kucing dan tingkat confidence.

## 🎯 Tujuan Proyek

1. Membangun sistem klasifikasi gambar untuk mengenali 14 ras kucing.
2. Menerapkan dan membandingkan dua pendekatan Deep Learning, yaitu CNN dan Transfer Learning menggunakan MobileNetV2.
3. Meningkatkan performa CNN melalui pengembangan arsitektur CNN Improved.
4. Mengimplementasikan model ke dalam aplikasi web menggunakan Streamlit.

## 📂 Dataset

Dataset diperoleh dari Roboflow Universe:

[Cat Breeds Dataset - Roboflow](https://universe.roboflow.com/me-and-myself/cat-breeds-4vkfk/dataset)

Dataset terdiri dari 14 kelas ras kucing dengan pembagian:

| Dataset | Jumlah Gambar |
|---|---:|
| Training | 17.002 |
| Validation | 409 |
| Testing | 273 |
| **Total** | **17.684** |

### Daftar Kelas

- Abyssinian
- American Shorthair
- Bengal
- Birman
- Bombay
- British Shorthair
- Egyptian Mau
- Maine Coon
- Persian
- Ragdoll
- Russian Blue
- Scottish Fold
- Siamese
- Sphynx

## 🧠 Model Deep Learning

### 1. CNN
Model Convolutional Neural Network yang dibangun dari awal untuk melakukan klasifikasi gambar berdasarkan fitur visual.

### 2. CNN Improved
Pengembangan model CNN dengan peningkatan arsitektur, termasuk Batch Normalization dan beberapa convolution block untuk meningkatkan kemampuan ekstraksi fitur.

### 3. MobileNetV2
Model Transfer Learning yang menggunakan bobot pretrained ImageNet sebagai dasar ekstraksi fitur, kemudian disesuaikan untuk klasifikasi 14 ras kucing.

## 📊 Hasil Evaluasi Model

Evaluasi dilakukan menggunakan 273 gambar pada test dataset yang terdiri dari 14 kelas ras kucing. Metrik evaluasi meliputi accuracy, loss, precision, recall, dan F1-score.

### Perbandingan Hasil Evaluasi

| Model | Test Accuracy | Test Loss | Macro Precision | Macro Recall | Macro F1-score | Weighted F1-score |
|---|---:|---:|---:|---:|---:|---:|
| CNN | 43,96% | 1,6495 | 40% | 40% | 38% | 41% |
| CNN Improved | 61,90% | 1,1849 | 61,23% | 58,13% | 58,13% | 60,76% |
| MobileNetV2 | **81,68%** | **0,6253** | **81%** | **81%** | **80%** | **82%** |

### Analisis Hasil

Berdasarkan hasil pengujian, MobileNetV2 memperoleh performa terbaik dengan test accuracy sebesar 81,68% dan macro F1-score sebesar 80%.

CNN Improved menunjukkan peningkatan dibandingkan CNN dasar melalui pengembangan arsitektur yang menggunakan Batch Normalization dan beberapa convolution block.

Hasil ini menunjukkan bahwa Transfer Learning menggunakan MobileNetV2 memberikan performa klasifikasi paling baik pada eksperimen ini.

Meskipun MobileNetV2 memperoleh akurasi tertinggi, model masih dapat melakukan kesalahan klasifikasi pada beberapa gambar. Hal ini dapat dipengaruhi oleh kemiripan karakteristik visual antar ras kucing, variasi pencahayaan, sudut pengambilan gambar, serta jumlah data pada masing-masing kelas. Nilai confidence merupakan tingkat keyakinan prediksi model dan bukan jaminan bahwa hasil klasifikasi benar.

### Visualisasi Evaluasi

Evaluasi model juga divisualisasikan menggunakan grafik training dan validation serta confusion matrix untuk melihat performa klasifikasi pada masing-masing kelas.

#### CNN
![CNN Confusion Matrix](models/cnn/confusion_matrix_cnn.png)

#### CNN Improved
![CNN Improved Training History](models/cnn_improved/training_history_cnn_improved.png)

![CNN Improved Confusion Matrix](models/cnn_improved/confusion_matrix_cnn_improved.png)

#### MobileNetV2
![MobileNetV2 Training History](models/mobilenetv2/mobilenetv2_training_graph.png)

![MobileNetV2 Confusion Matrix](models/mobilenetv2/confusion_matrix_mobilenetv2.png)

## 💻 Teknologi yang Digunakan

- Python
- TensorFlow dan Keras
- CNN
- MobileNetV2
- Streamlit
- NumPy
- Pillow
- Matplotlib
- Scikit-learn
- Google Colab
- Git dan GitHub

## 🚀 Fitur Aplikasi

- Upload gambar kucing.
- Memilih model CNN, CNN Improved, atau MobileNetV2.
- Melakukan prediksi ras kucing.
- Menampilkan hasil klasifikasi.
- Menampilkan nilai confidence prediksi.

## ⚙️ Instalasi dan Menjalankan Aplikasi

Clone repository:

```bash
git clone https://github.com/aurellyamahaneysha-commits/PawBreed-AI.git
```

Masuk ke folder proyek:

```bash
cd PawBreed-AI
```

Install library:

```bash
pip install -r requirements.txt
```

Jalankan aplikasi:

```bash
streamlit run src/app.py
```

## 🌐 Live Demo

Aplikasi dapat diakses melalui tautan berikut:

**https://pawbreed-ai-aurell.streamlit.app**

## 📁 Struktur Repository

```text
PawBreed-AI/
├── models/
│   ├── cnn/
│   ├── cnn_improved/
│   └── mobilenetv2/
├── notebooks/
│   ├── 01_dataset_preprocessing.ipynb
│   ├── 02_cnn_training.ipynb
│   └── 03_mobilenetv2_training.ipynb
├── src/
│   ├── app.py
│   └── model_utils.py
├── .gitignore
├── README.md
└── requirements.txt
```

## 👩‍💻 Pengembang

Proyek ini dikembangkan sebagai bagian dari penyelesaian Ujian Akhir Praktikum Pembelajaran Mesin.

**Repository:** [PawBreed-AI](https://github.com/aurellyamahaneysha-commits/PawBreed-AI)