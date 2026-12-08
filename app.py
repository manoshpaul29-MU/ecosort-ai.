"""
Streamlit web app: Intelligent Image-Based Waste Recognition
and Automated Recycling Guidance System.

Run with:  py -3.12 -m streamlit run app.py
Needs in the same folder: waste_model.keras, class_names.json, recycling_guide.py, ui.py
"""

import json
import os

import numpy as np
import streamlit as st
from PIL import Image, ImageOps

import ui
from recycling_guide import RECYCLING_GUIDE, get_guidance

APP_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(APP_DIR, "waste_model.keras")
CLASSES_PATH = os.path.join(APP_DIR, "class_names.json")
IMG_SIZE = 224

st.set_page_config(
    page_title="EcoSort AI - Waste Recognition & Recycling Guide",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def html(content: str):
    st.markdown(content, unsafe_allow_html=True)


@st.cache_resource(show_spinner="Loading AI model...")
def load_model_and_classes():
    import tensorflow as tf  # imported here so the page appears quickly

    model = tf.keras.models.load_model(MODEL_PATH)
    with open(CLASSES_PATH) as f:
        classes = json.load(f)
    return model, classes


REJECT_THRESHOLD = 0.60   # below this: "not recognised as waste"
WARN_THRESHOLD = 0.80     # between reject and this: show result with a warning


def contains_person(image: Image.Image) -> bool:
    """Detect a human face with OpenCV's Haar cascade. Returns False if OpenCV is missing."""
    try:
        import cv2
    except ImportError:
        return False
    img = image.convert("RGB")
    img.thumbnail((800, 800))
    gray = cv2.cvtColor(np.asarray(img), cv2.COLOR_RGB2GRAY)
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    if cascade.empty():
        return False
    min_side = max(40, int(0.08 * min(gray.shape)))
    faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6, minSize=(min_side, min_side))
    return len(faces) > 0


def preprocess(image: Image.Image) -> np.ndarray:
    """Match the training pipeline: RGB, 224x224, raw 0-255 floats.
    Normalisation happens inside the model (Rescaling layer)."""
    import tensorflow as tf

    arr = np.asarray(image.convert("RGB"), dtype=np.float32)
    arr = tf.image.resize(arr, [IMG_SIZE, IMG_SIZE]).numpy()
    return np.expand_dims(arr, axis=0)


# ---------------------------------------------------------------- page
html(ui.clean(ui.CSS))
html(ui.hero_html())
html(ui.chips_html(RECYCLING_GUIDE))

if not (os.path.exists(MODEL_PATH) and os.path.exists(CLASSES_PATH)):
    st.error(
        "Model files not found. Copy **waste_model.keras** and **class_names.json** "
        "(from Google Drive: Waste_Project/models/) into the same folder as app.py, then reload."
    )
    st.stop()

model, classes = load_model_and_classes()

left, right = st.columns([1, 1.35], gap="large")

with left:
    html(ui.step_title_html(1, "Add a photo"))
    with st.container(border=True):
        tab_upload, tab_camera = st.tabs(["📁  Upload image", "📷  Use camera"])
        with tab_upload:
            uploaded = st.file_uploader(
                "Drag and drop a photo of one waste item",
                type=["jpg", "jpeg", "png", "webp", "bmp"],
            )
        with tab_camera:
            captured = st.camera_input("Point your camera at one waste item")

        source = uploaded or captured
        image = None
        if source is not None:
            image = ImageOps.exif_transpose(Image.open(source))
            st.image(image, caption="Your photo", width="stretch")

with right:
    html(ui.step_title_html(2, "Result & recycling guide"))
    if image is None:
        html(ui.empty_state_html())
    elif contains_person(image):
        html(ui.person_html())
    else:
        with st.spinner("Analysing your photo..."):
            probs = model.predict(preprocess(image), verbose=0)[0]
        top = int(np.argmax(probs))
        top_class, top_conf = classes[top], float(probs[top])
        g = get_guidance(top_class)

        if top_conf < REJECT_THRESHOLD:
            html(ui.unknown_html(g, top_conf))
        else:
            html(ui.result_html(g, top_conf, WARN_THRESHOLD))
            html(ui.guidance_html(g))
        html(ui.bars_html(classes, probs, RECYCLING_GUIDE))

html(ui.footer_html())
