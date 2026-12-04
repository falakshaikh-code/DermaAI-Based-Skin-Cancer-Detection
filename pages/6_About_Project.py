import streamlit as st

from theme import apply_theme
from sidebar import show_sidebar_branding

# =====================================================
# 1. PAGE SETTINGS
# =====================================================
st.set_page_config(page_title="About Project", page_icon="ℹ️", layout="wide")
apply_theme()
show_sidebar_branding()

# Fill these in with your own details
PROJECT_NAME = "DermaAI – Skin AI Detection System"
DEVELOPER = "Your Name"
GUIDE = "Your Guide / Institution"

# =====================================================
# 2. THEME
# =====================================================
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg,#040A24 0%,#071538 55%,#0A1D45 100%); color:#F5F7FF; }
.block-container { max-width:1500px; padding-top:1.5rem; padding-bottom:3rem; }
h1,h2,h3 { color:#fff !important; font-weight:800 !important; }
hr { border-color: rgba(120,170,210,.22); }

.dm-header { display:flex; align-items:center; justify-content:space-between; margin-bottom:18px; }
.dm-header-left { display:flex; align-items:center; gap:22px; }
.dm-logo { width:92px; height:92px; border-radius:50%; display:flex; align-items:center; justify-content:center;
  font-size:44px; background:radial-gradient(circle,#8FD8F0 0%,#2A6FB5 60%,#1B1F5C 100%);
  border:3px solid #6C63FF; box-shadow:0 0 22px rgba(108,99,255,.55); }
.dm-title { color:#fff; font-size:38px; font-weight:800; margin:0; line-height:1.1; }
.dm-sub { color:#C5D8ED; font-size:16px; margin:6px 0 0 0; }
.dm-badge { color:#2DE2C4; font-weight:700; font-size:17px; border:1px solid #2DE2C4;
  border-radius:14px; padding:12px 26px; background:rgba(45,226,196,.08); }
.dm-section { color:#2DE2D0; font-weight:800; font-size:24px; margin:10px 0 14px 0; }

.dm-card { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.45);
  border-radius:18px; padding:20px 24px; height:100%; }
.dm-card-title { color:#2DE2D0; font-weight:800; font-size:20px; margin:0 0 10px 0; }
.dm-card p, .dm-card li { color:#D6E3F5; font-size:16px; line-height:1.6; }
.dm-card ul { padding-left:20px; margin:0; }

/* Tech chips */
.chip { display:inline-block; margin:5px 6px 5px 0; padding:9px 18px; border-radius:22px; font-weight:700;
  font-size:15px; color:#fff; background:linear-gradient(90deg,#1B3D96,#2A5CD8);
  border:1px solid rgba(143,216,240,.5); }

/* Pipeline */
.pipe { display:flex; flex-wrap:wrap; gap:10px; align-items:stretch; }
.pipe-step { flex:1; min-width:150px; background:linear-gradient(145deg,#2A1B63,#1B1F5C);
  border:1px solid #6C63FF; border-radius:16px; padding:16px; text-align:center; }
.pipe-icon { font-size:30px; }
.pipe-title { color:#fff; font-weight:800; margin-top:6px; }
.pipe-text { color:#C9C4F0; font-size:13px; margin-top:4px; }
.pipe-arrow { align-self:center; color:#2DE2C4; font-size:24px; font-weight:800; }

.dm-xai { background:linear-gradient(120deg,#2A1B63,#1B1F5C); border:1px solid #6C63FF;
  border-radius:18px; padding:14px 22px; margin:6px 0 14px 0; }
.dm-xai h3 { color:#fff !important; margin:0; font-size:23px; }
.dm-xai p { color:#C9C4F0; margin:6px 0 0 0; font-size:15px; }

.lim { background:linear-gradient(145deg,#3A2A12,#241808); border:1px solid rgba(255,179,71,.5);
  border-radius:14px; padding:14px 18px; color:#FFE2B8; font-size:16px; margin-bottom:10px; }
[data-testid="stAlert"] { border-radius:12px; }
[data-testid="stCaptionContainer"], .stCaption { color:#AFC2D9; }
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. HEADER
# =====================================================
st.markdown("""
<div class="dm-header">
  <div class="dm-header-left">
    <div class="dm-logo">ℹ️</div>
    <div>
      <h1 class="dm-title">About Project</h1>
      <p class="dm-sub">Learn about the purpose, technology and limits of this skin lesion analysis system.</p>
    </div>
  </div>
  <div class="dm-badge">✨ AI Powered</div>
</div>
""", unsafe_allow_html=True)
st.divider()

# =====================================================
# 4. OVERVIEW + OBJECTIVES
# =====================================================
c1, c2 = st.columns(2, gap="medium")

c1.markdown(f"""
<div class="dm-card">
  <div class="dm-card-title">🎯 Project Overview</div>
  <p><b>{PROJECT_NAME}</b> is an experimental web application that classifies skin lesion images
  as <b>benign</b> or <b>malignant</b> using a Convolutional Neural Network (CNN). It also explains
  its predictions visually and gives simple ABCDE-style image estimates.</p>
  <p style="margin-top:10px"><b>Developed by:</b> {DEVELOPER}<br><b>Guided by:</b> {GUIDE}</p>
</div>""", unsafe_allow_html=True)

c2.markdown("""
<div class="dm-card">
  <div class="dm-card-title">🏁 Objectives</div>
  <ul>
    <li>Build a CNN that separates benign and malignant skin lesion images.</li>
    <li>Make predictions understandable with explainable AI (Grad-CAM).</li>
    <li>Evaluate the model honestly on an independent test set.</li>
    <li>Provide an easy web interface using Streamlit.</li>
  </ul>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

# =====================================================
# 5. WORKFLOW
# =====================================================
st.markdown('<div class="dm-section">🔄 System Workflow</div>', unsafe_allow_html=True)

st.markdown("""
<div class="pipe">
  <div class="pipe-step"><div class="pipe-icon">📤</div><div class="pipe-title">Upload</div><div class="pipe-text">User uploads a lesion image</div></div>
  <div class="pipe-arrow">➜</div>
  <div class="pipe-step"><div class="pipe-icon">🧹</div><div class="pipe-title">Preprocess</div><div class="pipe-text">Resize to 224×224, scale to 0–1</div></div>
  <div class="pipe-arrow">➜</div>
  <div class="pipe-step"><div class="pipe-icon">🧠</div><div class="pipe-title">CNN Prediction</div><div class="pipe-text">Single sigmoid score → class</div></div>
  <div class="pipe-arrow">➜</div>
  <div class="pipe-step"><div class="pipe-icon">🔥</div><div class="pipe-title">Explain</div><div class="pipe-text">Grad-CAM heatmap overlay</div></div>
  <div class="pipe-arrow">➜</div>
  <div class="pipe-step"><div class="pipe-icon">📋</div><div class="pipe-title">Record</div><div class="pipe-text">Saved in session history</div></div>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)

# =====================================================
# 6. FEATURES + TECHNOLOGIES
# =====================================================
f1, f2 = st.columns(2, gap="medium")

f1.markdown("""
<div class="dm-card">
  <div class="dm-card-title">✨ Key Features</div>
  <ul>
    <li>CNN-based benign / malignant classification with confidence score</li>
    <li>Prediction uncertainty (normalised entropy) and level</li>
    <li>Explainability: Grad-CAM, Grad-CAM++ and Integrated Gradients</li>
    <li>Experimental ABCDE image estimates (A–D)</li>
    <li>Similar dataset image search</li>
    <li>Model performance, dataset and confusion matrix pages</li>
    <li>Prediction history with CSV / JSON download</li>
  </ul>
</div>""", unsafe_allow_html=True)

f2.markdown("""
<div class="dm-card">
  <div class="dm-card-title">🛠️ Technologies Used</div>
  <span class="chip">Python</span><span class="chip">TensorFlow / Keras</span>
  <span class="chip">Streamlit</span><span class="chip">OpenCV</span>
  <span class="chip">NumPy</span><span class="chip">Pandas</span>
  <span class="chip">Pillow</span><span class="chip">Matplotlib</span>
  <p style="margin-top:14px">Model input is a 224 × 224 RGB image. The network outputs one sigmoid
  score that is converted into a benign or malignant prediction.</p>
</div>""", unsafe_allow_html=True)

st.divider()

# =====================================================
# 7. LIMITATIONS
# =====================================================
st.markdown("""
<div class="dm-xai">
  <h3>⚠️ Limitations &amp; Responsible Use</h3>
  <p>Please read before using or presenting this project</p>
</div>""", unsafe_allow_html=True)

limits = [
    "This is an academic prototype. It is not a medical device and must not be used for diagnosis.",
    "The confidence score is the model's certainty on its training data, not the chance that a lesion is harmless.",
    "Precision is lower than recall, so many benign images are flagged as malignant (false alarms).",
    "The dataset is small (3,959 images). Results may not hold for other skin tones, cameras or lighting.",
    "ABCDE values come from simple image processing and may segment the wrong area. Evolution (E) cannot be judged from one photo.",
    "Grad-CAM shows where the model looked, but does not prove the prediction is correct.",
]
for text in limits:
    st.markdown(f'<div class="lim">• {text}</div>', unsafe_allow_html=True)

# =====================================================
# 8. FUTURE WORK
# =====================================================
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="dm-card">
  <div class="dm-card-title">🚀 Future Improvements</div>
  <ul>
    <li>Train on larger, more diverse and clinically labelled datasets.</li>
    <li>Add more lesion types instead of only benign vs malignant.</li>
    <li>Improve lesion segmentation for more reliable ABCDE estimates.</li>
    <li>Calibrate prediction confidence and validate with dermatologists.</li>
  </ul>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
st.warning(
    "This application is for education only. If you are worried about a skin lesion, "
    "please consult a qualified dermatologist."
)