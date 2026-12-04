import json
from datetime import datetime
from io import BytesIO
from pathlib import Path
import base64

import cv2
import numpy as np
import pandas as pd
import streamlit as st
import tensorflow as tf
from PIL import Image
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image as PDFImage
)

from theme import apply_theme
from sidebar import show_sidebar_branding

# =====================================================
# 1. PAGE SETTINGS
# =====================================================
st.set_page_config(page_title="Skin Image Detection", page_icon="🔬", layout="wide")
apply_theme()
show_sidebar_branding()

MODEL_PATH = Path("model/skin_cancer_model_improved.keras")
DATASET_DIR = Path("dataset")
IMG_SIZE = 224

# True  -> model score = probability of "Malignant"  (score >= 0.5 -> Malignant)
# False -> model score = probability of "Benign"
SCORE_IS_MALIGNANT = True

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

# =====================================================
# 2. THEME (matches the DermaAI screenshot)
# =====================================================
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg,#040A24 0%,#071538 55%,#0A1D45 100%); color:#F5F7FF; }
.block-container { max-width:1500px; padding-top:1.5rem; padding-bottom:3rem; }
h1,h2,h3 { color:#fff !important; font-weight:800 !important; }
hr { border-color: rgba(120,170,210,.22); }

/* Header */
.dm-header { display:flex; align-items:center; justify-content:space-between; margin-bottom:18px; }
.dm-header-left { display:flex; align-items:center; gap:22px; }
.dm-logo { width:92px; height:92px; border-radius:50%; display:flex; align-items:center; justify-content:center;
  font-size:44px; background:radial-gradient(circle,#E8A07A 0%,#9C4F3A 60%,#1B2A5C 100%);
  border:3px solid #6C63FF; box-shadow:0 0 22px rgba(108,99,255,.55); }
.dm-title { color:#fff; font-size:38px; font-weight:800; margin:0; line-height:1.1; }
.dm-sub { color:#C5D8ED; font-size:16px; margin:6px 0 0 0; }
.dm-badge { color:#2DE2C4; font-weight:700; font-size:17px; border:1px solid #2DE2C4;
  border-radius:14px; padding:12px 26px; background:rgba(45,226,196,.08); }

/* Upload */
[data-testid="stFileUploader"] { background:transparent; border:none; padding:0; }
[data-testid="stFileUploaderDropzone"] { background:linear-gradient(145deg,#0B1E45,#0A1736) !important;
  border:2px dashed #3FA9FF !important; border-radius:22px !important; padding:34px 20px !important; }
.dm-upload-title { text-align:center; color:#fff; font-size:26px; font-weight:800; }
.dm-upload-sub { text-align:center; color:#C5D8ED; font-size:16px; margin-bottom:10px; }

/* Cards */
.dm-card { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.45);
  border-radius:18px; padding:14px 16px; }
.dm-card-title { color:#2DE2D0; font-weight:800; font-size:19px; margin:0 0 10px 0; }
.dm-card img { width:100%; border-radius:12px; display:block; }
.dm-info-row { color:#fff; font-size:17px; margin:14px 0; display:flex; }
.dm-info-key { width:140px; color:#DDE8F8; } .dm-info-val { font-weight:600; }

/* Results */
.dm-results { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.45);
  border-radius:18px; padding:16px 22px; }
.dm-res-grid { display:flex; flex-wrap:wrap; gap:70px; margin-top:10px; align-items:center; }
.dm-res-label { color:#fff; font-size:15px; font-weight:600; }
.dm-res-value { font-size:27px; font-weight:800; margin-top:2px; }
.c-benign{color:#8FD8F0;} .c-malignant{color:#FF6B6B;} .c-conf{color:#FFE066;}
.c-good{color:#3DFF7A;} .c-warn{color:#FFB347;}

/* Explainable AI banner */
.dm-xai { background:linear-gradient(120deg,#2A1B63,#1B1F5C); border:1px solid #6C63FF;
  border-radius:18px; padding:14px 22px; margin:6px 0 12px 0; }
.dm-xai h3 { color:#fff !important; margin:0; font-size:23px; }
.dm-xai p { color:#C9C4F0; margin:6px 0 0 0; font-size:15px; }

/* Streamlit widgets */
[data-testid="stMetric"] { background:linear-gradient(145deg,#172F52,#10223D);
  border:1px solid rgba(66,214,197,.25); border-radius:14px; padding:16px; }
[data-testid="stMetricValue"] { color:#55E6C1; font-weight:800; }
.stButton > button, .stDownloadButton > button { background:linear-gradient(90deg,#12BFA8,#2878D8);
  color:#fff; border:none; border-radius:10px; min-height:45px; font-weight:700; }
.stButton > button:hover, .stDownloadButton > button:hover { border:1px solid #65F0D8; color:#fff; }
div[data-baseweb="select"] > div { background-color:#142746; border-color:#315477; border-radius:10px; }
[data-testid="stDataFrame"] { border:1px solid rgba(66,214,197,.25); border-radius:12px; overflow:hidden; }
[data-testid="stAlert"] { border-radius:12px; }
.stCaption { color:#AFC2D9; }
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. LOAD CNN MODEL
# =====================================================
@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found at: {MODEL_PATH.resolve()}")
    return tf.keras.models.load_model(MODEL_PATH)

try:
    model = load_model()
    _ = model(tf.zeros((1, IMG_SIZE, IMG_SIZE, 3), dtype=tf.float32), training=False)
except Exception as error:
    st.error(f"Could not load or build model: {error}")
    st.stop()

# =====================================================
# 4. IMAGE AND MODEL HELPERS
# =====================================================
def preprocess_image(image):
    resized = image.convert("RGB").resize((IMG_SIZE, IMG_SIZE))
    array = np.asarray(resized, dtype=np.float32) / 255.0
    return np.expand_dims(array, axis=0)

def calculate_uncertainty(score):
    """Normalized binary entropy. This is not clinical confidence."""
    p = float(np.clip(score, 1e-7, 1 - 1e-7))
    entropy = -(p * np.log(p) + (1 - p) * np.log(1 - p))
    return float(entropy / np.log(2) * 100)

def get_uncertainty_level(value):
    if value < 20:
        return "Low"
    if value < 60:
        return "Moderate"
    return "High"

def status_from_confidence(conf):
    if conf >= 85:
        return "Reliable", "c-good"
    if conf >= 65:
        return "Moderate", "c-warn"
    return "Uncertain", "c-warn"

def get_last_conv_layer():
    conv_layers = []
    def find(current):
        for layer in current.layers:
            if isinstance(layer, tf.keras.layers.Conv2D):
                conv_layers.append(layer)
            elif isinstance(layer, tf.keras.Model):
                find(layer)
    find(model)
    if not conv_layers:
        raise ValueError("No Conv2D layer found in the model.")
    return conv_layers[-1]

def img_to_b64(img):
    buf = BytesIO()
    img.convert("RGB").save(buf, format="JPEG")
    return base64.b64encode(buf.getvalue()).decode()

# =====================================================
# 5. GRAD-CAM / GRAD-CAM++ / INTEGRATED GRADIENTS
# =====================================================
def make_gradcam_heatmap(image_array, plus_plus=False):
    last_conv = get_last_conv_layer()
    with tf.GradientTape() as tape:
        x = tf.convert_to_tensor(image_array, dtype=tf.float32)
        conv_output = None
        for layer in model.layers:
            x = layer(x, training=False)
            if layer is last_conv:
                conv_output = x
        predictions = x
        target = predictions[:, 0]

    if conv_output is None:
        raise ValueError("Could not find the last convolution output.")
    gradients = tape.gradient(target, conv_output)
    if gradients is None:
        raise ValueError("Could not calculate Grad-CAM gradients.")

    if plus_plus:
        grads_sq = tf.square(gradients)
        grads_cu = grads_sq * gradients
        sum_act = tf.reduce_sum(conv_output * grads_cu, axis=(1, 2), keepdims=True)
        alpha = grads_sq / (2.0 * grads_sq + sum_act + 1e-8)
        weights = tf.reduce_sum(alpha * tf.nn.relu(gradients), axis=(1, 2))
    else:
        weights = tf.reduce_mean(gradients, axis=(1, 2))

    heatmap = tf.reduce_sum(weights[:, None, None, :] * conv_output, axis=-1)[0]
    heatmap = tf.nn.relu(heatmap)
    heatmap = heatmap / (tf.reduce_max(heatmap) + 1e-8)
    return heatmap.numpy()

def integrated_gradients(image_array, steps=30):
    baseline = tf.zeros_like(image_array)
    alphas = tf.linspace(0.0, 1.0, steps + 1)
    interpolated = baseline + alphas[:, None, None, None] * (image_array - baseline)

    with tf.GradientTape() as tape:
        tape.watch(interpolated)
        predictions = model(interpolated, training=False)
        outputs = predictions[:, 0]

    gradients = tape.gradient(outputs, interpolated)
    if gradients is None:
        raise ValueError("Could not calculate Integrated Gradients.")

    avg_grads = tf.reduce_mean((gradients[:-1] + gradients[1:]) / 2.0, axis=0)
    attribution = (image_array[0] - baseline[0]) * avg_grads
    attribution = tf.reduce_sum(tf.abs(attribution), axis=-1)
    attribution = attribution / (tf.reduce_max(attribution) + 1e-8)
    return attribution.numpy()

def create_gradcam_overlay(original_image, heatmap):
    original = np.asarray(original_image.convert("RGB"), dtype=np.uint8)
    resized = cv2.resize(heatmap, (original.shape[1], original.shape[0]))
    colored = cv2.applyColorMap(np.uint8(255 * resized), cv2.COLORMAP_JET)
    colored = cv2.cvtColor(colored, cv2.COLOR_BGR2RGB)
    return cv2.addWeighted(original, 0.60, colored, 0.40, 0)

def create_gray_heatmap(original_image, heatmap):
    w, h = original_image.size
    resized = cv2.resize(heatmap, (w, h))
    return np.uint8(255 * resized)

# =====================================================
# 6. EXPERIMENTAL AUTOMATIC ABCDE IMAGE ESTIMATES
# =====================================================
def analyze_lesion_abcde(image):
    """Heuristic image processing only. Not a validated segmentation or diagnosis."""
    rgb = np.asarray(image.convert("RGB"), dtype=np.uint8)
    height, width = rgb.shape[:2]
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)

    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, binary = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    binary = cv2.morphologyEx(binary, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))

    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None

    contour = max(contours, key=cv2.contourArea)
    area = cv2.contourArea(contour)
    if area < 0.005 * height * width or area > 0.90 * height * width:
        return None

    x, y, w, h = cv2.boundingRect(contour)
    if w <= 0 or h <= 0:
        return None

    mask = np.zeros((height, width), dtype=np.uint8)
    cv2.drawContours(mask, [contour], -1, 255, thickness=-1)

    # A: horizontal shape-overlap estimate
    crop = mask[y:y + h, x:x + w]
    flipped = cv2.flip(crop, 1)
    inter = np.logical_and(crop > 0, flipped > 0).sum()
    union = np.logical_or(crop > 0, flipped > 0).sum()
    symmetry = inter / union if union else 0.0
    asymmetry = (1.0 - symmetry) * 100.0

    # B: circularity-derived estimate
    perimeter = cv2.arcLength(contour, True)
    circularity = (4.0 * np.pi * area) / (perimeter ** 2) if perimeter > 0 else 0.0
    border_irregularity = (1.0 - min(circularity, 1.0)) * 100.0

    # C: channel variation inside the selected region
    lesion_pixels = hsv[mask > 0]
    if len(lesion_pixels) == 0:
        return None
    colour_variation = float(np.mean(np.std(lesion_pixels.astype(np.float32), axis=0)))

    # D: pixel span only (no physical scale available)
    diameter_pixels = int(max(w, h))

    outline = rgb.copy()
    cv2.drawContours(outline, [contour], -1, (0, 255, 200), 2)

    return {
        "mask": mask,
        "outline": outline,
        "asymmetry": float(asymmetry),
        "border_irregularity": float(border_irregularity),
        "colour_variation": colour_variation,
        "diameter_pixels": diameter_pixels,
    }

# =====================================================
# 7. SIMILAR DATASET IMAGE SEARCH
# =====================================================
def find_similar_images(uploaded_image, top_n=3, max_images=300):
    if not DATASET_DIR.exists():
        return []

    conv_layer = get_last_conv_layer()
    feature_model = tf.keras.Model(inputs=model.inputs, outputs=conv_layer.output)

    def extract(img):
        img = img.convert("RGB").resize((IMG_SIZE, IMG_SIZE))
        arr = np.expand_dims(np.asarray(img, dtype=np.float32) / 255.0, axis=0)
        f = feature_model.predict(arr, verbose=0)
        f = np.mean(f, axis=(1, 2)).flatten()
        return f / (np.linalg.norm(f) + 1e-10)

    up = extract(uploaded_image)
    exts = {".jpg", ".jpeg", ".png"}
    paths = [p for p in DATASET_DIR.rglob("*") if p.suffix.lower() in exts][:max_images]

    results = []
    for path in paths:
        try:
            with Image.open(path) as im:
                f = extract(im)
            results.append((float(np.dot(up, f)), path))
        except Exception:
            continue
    results.sort(key=lambda item: item[0], reverse=True)
    return results[:top_n]

# =====================================================
# 8. PAGE HEADER
# =====================================================
st.markdown("""
<div class="dm-header">
  <div class="dm-header-left">
    <div class="dm-logo">🔬</div>
    <div>
      <h1 class="dm-title">Skin Image Analysis</h1>
      <p class="dm-sub">Upload a skin lesion image for an experimental AI analysis with CNN prediction,
      explainable AI and experimental ABCDE estimates.</p>
    </div>
  </div>
  <div class="dm-badge">✨ AI Powered</div>
</div>
""", unsafe_allow_html=True)

st.warning(
    "Educational prototype only. This system cannot diagnose skin cancer "
    "or replace assessment by a qualified healthcare professional."
)

# =====================================================
# 9. IMAGE UPLOAD
# =====================================================
st.markdown(
    '<div class="dm-upload-title">☁️ Upload Skin Image</div>'
    '<div class="dm-upload-sub">Choose a JPG, JPEG or PNG image to begin analysis</div>',
    unsafe_allow_html=True,
)
uploaded_file = st.file_uploader(
    "Choose a skin lesion image",
    type=["jpg", "jpeg", "png"],
    key="detection_image",
    label_visibility="collapsed",
)

if uploaded_file is None:
    st.info("👆 Please upload a skin image to start.")
    st.stop()

try:
    image = Image.open(uploaded_file).convert("RGB")
except Exception as error:
    st.error(f"Could not open this image: {error}")
    st.stop()

file_key = f"{uploaded_file.name}-{uploaded_file.size}"

# =====================================================
# 10. IMAGE PREVIEW + INFORMATION
# =====================================================
left, right = st.columns([1, 1], gap="medium")

with left:
    st.markdown(f"""
<div class="dm-card">
  <div class="dm-card-title">🔎 Uploaded Image</div>
  <img src="data:image/jpeg;base64,{img_to_b64(image)}"/>
</div>""", unsafe_allow_html=True)

with right:
    st.markdown(f"""
<div class="dm-card" style="height:100%">
  <div class="dm-card-title">📄 Image Information</div>
  <div class="dm-info-row"><span class="dm-info-key">File Name:</span><span class="dm-info-val">{uploaded_file.name}</span></div>
  <div class="dm-info-row"><span class="dm-info-key">Image Size:</span><span class="dm-info-val">{image.width} × {image.height}</span></div>
  <div class="dm-info-row"><span class="dm-info-key">File Type:</span><span class="dm-info-val">{uploaded_file.type}</span></div>
  <div class="dm-info-row"><span class="dm-info-key">Status:</span><span class="dm-info-val c-good">Image uploaded successfully</span></div>
</div>""", unsafe_allow_html=True)

# =====================================================
# 11. AUTOMATIC ABCDE ESTIMATES
# =====================================================
st.divider()
st.subheader("🔬 Automatic ABCDE Skin Lesion Analysis")
st.info(
    "A–D below are experimental estimates from basic image processing. "
    "The algorithm may segment the wrong area. These values are not "
    "medical measurements or validated risk scores."
)

abcde = analyze_lesion_abcde(image)

if abcde is not None:
    a_col, b_col = st.columns(2)
    c_col, d_col = st.columns(2)
    a_col.metric("A — Asymmetry estimate", f"{abcde['asymmetry']:.2f}%")
    b_col.metric("B — Border irregularity estimate", f"{abcde['border_irregularity']:.2f}%")
    c_col.metric("C — Colour variation estimate", f"{abcde['colour_variation']:.2f}")
    d_col.metric("D — Maximum span", f"{abcde['diameter_pixels']} pixels")

    seg1, seg2 = st.columns(2)
    seg1.image(abcde["outline"], caption="Automatically selected region (outline)", use_container_width=True)
    seg2.image(abcde["mask"], caption="Segmentation mask", use_container_width=True)
else:
    st.warning(
        "The image-processing method could not identify a suitable region. "
        "Try a clear, well-lit image, but do not treat a successful mask as proof of accuracy."
    )

st.caption(
    "E — Evolution cannot be assessed from one photograph. It requires a previous "
    "photograph of the same lesion, ideally taken with similar lighting, distance and "
    "angle. A clinician should assess any change."
)

# =====================================================
# 12. EXPLAINABLE AI METHOD + ANALYZE
# =====================================================
st.divider()
st.subheader("🧠 Explainable AI Method")

explanation_method = st.selectbox(
    "Select Explanation Method",
    ["Grad-CAM", "Grad-CAM++", "Integrated Gradients"],
)

analyze = st.button("🔍 Analyze Image", type="primary", use_container_width=True)

if analyze:
    with st.spinner("Analyzing image..."):
        try:
            array = preprocess_image(image)
            prediction = model.predict(array, verbose=0)

            if prediction.size != 1:
                st.error("This page expects a single-output binary sigmoid model.")
                st.stop()

            score = float(prediction.reshape(-1)[0])
            if not np.isfinite(score) or not 0.0 <= score <= 1.0:
                st.error("The model returned an invalid score.")
                st.stop()

            p_malignant = score if SCORE_IS_MALIGNANT else 1.0 - score
            predicted_class = "Malignant" if p_malignant >= 0.5 else "Benign"
            confidence = max(p_malignant, 1.0 - p_malignant) * 100
            uncertainty = calculate_uncertainty(score)
            uncertainty_level = get_uncertainty_level(uncertainty)

            if explanation_method == "Grad-CAM":
                heatmap = make_gradcam_heatmap(array, plus_plus=False)
            elif explanation_method == "Grad-CAM++":
                heatmap = make_gradcam_heatmap(array, plus_plus=True)
            else:
                heatmap = integrated_gradients(tf.convert_to_tensor(array, dtype=tf.float32))

            overlay = create_gradcam_overlay(image, heatmap)
            gray_map = create_gray_heatmap(image, heatmap)

            similar = find_similar_images(image)

            st.session_state.result = {
                "file_key": file_key,
                "file_name": uploaded_file.name,
                "score": score,
                "p_malignant": p_malignant,
                "predicted_class": predicted_class,
                "confidence": confidence,
                "uncertainty": uncertainty,
                "uncertainty_level": uncertainty_level,
                "method": explanation_method,
                "overlay": overlay,
                "gray_map": gray_map,
                "similar": similar,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }

            st.session_state.prediction_history.append({
                "Time": st.session_state.result["time"],
                "File": uploaded_file.name,
                "Prediction": predicted_class,
                "Confidence (%)": round(confidence, 2),
                "Uncertainty (%)": round(uncertainty, 2),
                "Uncertainty Level": uncertainty_level,
                "Method": explanation_method,
            })

        except Exception as error:
            st.error(f"Analysis failed: {error}")
            st.stop()

# =====================================================
# 13. RESULTS (shown after Analyze, kept across reruns)
# =====================================================
result = st.session_state.get("result")

if result and result["file_key"] == file_key:

    st.divider()
    cls_css = "c-benign" if result["predicted_class"] == "Benign" else "c-malignant"
    status_text, status_css = status_from_confidence(result["confidence"])

    st.markdown(f"""
<div class="dm-results">
  <div class="dm-card-title">📈 AI Analysis Results</div>
  <div class="dm-res-grid">
    <div><div class="dm-res-label">🎯 Predicted Class</div>
         <div class="dm-res-value {cls_css}">{result['predicted_class']}</div></div>
    <div><div class="dm-res-label">🛡️ Confidence Score</div>
         <div class="dm-res-value c-conf">{result['confidence']:.2f}%</div></div>
    <div><div class="dm-res-label">ℹ️ Analysis Status</div>
         <div class="dm-res-value {status_css}">{status_text}</div></div>
    <div><div class="dm-res-label">📊 Uncertainty</div>
         <div class="dm-res-value c-conf">{result['uncertainty']:.1f}% ({result['uncertainty_level']})</div></div>
  </div>
</div>
""", unsafe_allow_html=True)

    if result["predicted_class"] == "Malignant":
        st.error("The model flagged this image as possibly malignant. Please consult a dermatologist.")
    elif result["uncertainty_level"] != "Low":
        st.warning("The model is not very certain about this image. Please have it checked by a professional.")
    else:
        st.info("A 'Benign' prediction does not rule out skin cancer. See a dermatologist about any concerning lesion.")

    # ---- Results table ----
    st.markdown("### 📋 Prediction Details")
    details = pd.DataFrame({
        "Item": [
            "File", "Predicted class", "Raw model score", "Probability (malignant)",
            "Confidence", "Uncertainty (normalized entropy)", "Uncertainty level",
            "Explanation method", "Analysed at",
        ],
        "Value": [
            result["file_name"], result["predicted_class"], f"{result['score']:.4f}",
            f"{result['p_malignant'] * 100:.2f}%", f"{result['confidence']:.2f}%",
            f"{result['uncertainty']:.2f}%", result["uncertainty_level"],
            result["method"], result["time"],
        ],
    })
    st.dataframe(details, use_container_width=True, hide_index=True)

    # ---- Explainable AI visualization (large images) ----
    st.markdown(f"""
<div class="dm-xai">
  <h3>✨ Explainable AI Visualization</h3>
  <p>Original Image • {result['method']} • Heatmap</p>
</div>""", unsafe_allow_html=True)

    x1, x2, x3 = st.columns(3, gap="medium")
    x1.image(image.resize((IMG_SIZE, IMG_SIZE)), caption="Original Image", use_container_width=True)
    x2.image(result["overlay"], caption=f"{result['method']} Overlay", use_container_width=True)
    x3.image(result["gray_map"], caption="Heatmap (grayscale)", use_container_width=True)

    st.caption(
        "Warm regions show where the model looked most. This helps check whether the model "
        "focuses on the lesion, but it does not prove the prediction is correct."
    )

    # ---- Similar dataset images ----
    if result["similar"]:
        st.markdown("### 🔎 Similar Dataset Images")
        cols = st.columns(len(result["similar"]))
        for col, (sim, path) in zip(cols, result["similar"]):
            try:
                col.image(Image.open(path), caption=f"{path.parent.name} • similarity {sim:.3f}",
                          use_container_width=True)
            except Exception:
                pass
    elif not DATASET_DIR.exists():
        st.caption("Similar-image search is off because the 'dataset' folder was not found.")

# =====================================================
# DOWNLOAD RESULT AS PDF
# =====================================================
if result is None:
    st.error("Prediction result is empty. Please analyze the image again.")
    st.stop()
report = {
    "Image Name": result["file_name"],
    "Predicted Class": result["predicted_class"],
    "Raw Model Score": result["score"],
    "Confidence": f'{round(result["confidence"], 2)}%',
    "Uncertainty": f'{round(result["uncertainty"], 2)}%',
    "Uncertainty Level": result["uncertainty_level"],
    "Explanation Method": result["method"],
    "Analysis Date": result["time"],
}

pdf_buffer = BytesIO()

pdf = SimpleDocTemplate(
    pdf_buffer,
    pagesize=A4,
    rightMargin=25 * mm,
    leftMargin=25 * mm,
    topMargin=25 * mm,
    bottomMargin=25 * mm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "DermaTitle",
    parent=styles["Title"],
    fontSize=23,
    textColor=colors.HexColor("#142B50"),
    alignment=1,
    spaceAfter=12
)

subtitle_style = ParagraphStyle(
    "DermaSubtitle",
    parent=styles["Normal"],
    fontSize=11,
    textColor=colors.HexColor("#52677F"),
    alignment=1,
    spaceAfter=25
)

story = []

story.append(Paragraph("DermaAI", title_style))
story.append(Paragraph("Skin Image Analysis Report", subtitle_style))

story.append(Paragraph(
    "<b>AI Prediction Details</b>",
    styles["Heading2"]
))

table_data = [["Parameter", "Result"]]

for key, value in report.items():
    table_data.append([str(key), str(value)])

report_table = Table(
    table_data,
    colWidths=[65 * mm, 95 * mm]
)

report_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#142B50")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#C5D5E5")),
    ("BACKGROUND", (0, 1), (0, -1), colors.HexColor("#EAF3FA")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("PADDING", (0, 0), (-1, -1), 9),
]))

story.append(report_table)
story.append(Spacer(1, 25))

story.append(Paragraph(
    "<b>Important Medical Disclaimer</b>",
    styles["Heading2"]
))

story.append(Paragraph(
    "This AI-powered skin cancer detection system is an educational "
    "prototype developed for academic purposes. Its predictions are "
    "not a medical diagnosis and must not be used as a substitute "
    "for professional medical advice. Please consult a qualified "
    "healthcare professional about any skin concern.",
    styles["Normal"]
))

pdf.build(story)

pdf_data = pdf_buffer.getvalue()

st.download_button(
    "📄 Download Result (PDF)",
    data=pdf_data,
    file_name="DermaAI_Skin_Analysis_Report.pdf",
    mime="application/pdf",
    use_container_width=True
)
# =====================================================
# 14. PREDICTION HISTORY TABLE
# =====================================================
st.divider()
st.subheader("🕘 Prediction History")

if st.session_state.prediction_history:
    history_df = pd.DataFrame(st.session_state.prediction_history)
    st.dataframe(history_df, use_container_width=True, hide_index=True)

    h1, h2 = st.columns(2)
    h1.download_button(
        "⬇️ Download History (CSV)",
        data=history_df.to_csv(index=False).encode("utf-8"),
        file_name="prediction_history.csv",
        mime="text/csv",
        use_container_width=True,
    )
    if h2.button("🗑️ Clear History", use_container_width=True):
        st.session_state.prediction_history = []
        st.rerun()
else:
    st.caption("No predictions yet. Click 'Analyze Image' to add one.")

st.caption(
    "Educational prototype only. It cannot diagnose skin cancer, rule out cancer, or "
    "replace assessment by a qualified healthcare professional."
)
