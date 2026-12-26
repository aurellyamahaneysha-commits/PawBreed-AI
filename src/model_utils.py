
from pathlib import Path
import numpy as np
import tensorflow as tf
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent

# Lokasi model
CNN_MODEL_PATH = BASE_DIR / "models" / "cnn" / "cnn_best.keras"
CNN_IMPROVED_MODEL_PATH = BASE_DIR / "models" / "cnn_improved" / "cnn_improved.keras"
MOBILENET_MODEL_PATH = BASE_DIR / "models" / "mobilenetv2" / "mobilenetv2_final.keras"

# Lokasi class names
CNN_CLASSES_PATH = BASE_DIR / "models" / "cnn" / "class_names.txt"
CNN_IMPROVED_CLASSES_PATH = BASE_DIR / "models" / "cnn_improved" / "class_names.txt"
MOBILENET_CLASSES_PATH = BASE_DIR / "models" / "mobilenetv2" / "class_names.txt"


def load_selected_model(model_choice):
    if model_choice == "CNN":
        model_path = CNN_MODEL_PATH
        classes_path = CNN_CLASSES_PATH

    elif model_choice == "CNN Improved":
        model_path = CNN_IMPROVED_MODEL_PATH
        classes_path = CNN_IMPROVED_CLASSES_PATH

    elif model_choice == "MobileNetV2":
        model_path = MOBILENET_MODEL_PATH
        classes_path = MOBILENET_CLASSES_PATH

    else:
        raise ValueError("Pilihan model tidak dikenal.")

    if not model_path.exists():
        raise FileNotFoundError(f"Model tidak ditemukan: {model_path}")

    if not classes_path.exists():
        raise FileNotFoundError(f"File kelas tidak ditemukan: {classes_path}")

    model = tf.keras.models.load_model(model_path, compile=False)

    with open(classes_path, "r", encoding="utf-8") as file:
        class_names = [line.strip() for line in file if line.strip()]

    if len(class_names) != model.output_shape[-1]:
        raise ValueError("Jumlah kelas tidak sesuai dengan output model.")

    return model, class_names


def preprocess_image(uploaded_file, model_choice):
    image = Image.open(uploaded_file).convert("RGB")
    image = image.resize((224, 224))

    image_array = np.array(image, dtype=np.float32)
    image_array = np.expand_dims(image_array, axis=0)

    if model_choice in ["CNN", "CNN Improved"]:
        image_array = image_array / 255.0

    elif model_choice == "MobileNetV2":
        image_array = tf.keras.applications.mobilenet_v2.preprocess_input(
            image_array
        )

    else:
        raise ValueError("Pilihan model tidak dikenal.")

    return image_array


def predict_image(model, uploaded_file, class_names, model_choice):
    image_array = preprocess_image(uploaded_file, model_choice)

    predictions = model.predict(image_array, verbose=0)

    predicted_index = int(np.argmax(predictions[0]))
    predicted_class = class_names[predicted_index]
    confidence = float(predictions[0][predicted_index])

    return predicted_class, confidence
