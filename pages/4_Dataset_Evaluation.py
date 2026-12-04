import streamlit as st

from theme import apply_theme
from sidebar import show_sidebar_branding

# =====================================================
# 1. PAGE SETTINGS
# =====================================================
st.set_page_config(page_title="Dataset & Evaluation", page_icon="🧪", layout="wide")
apply_theme()
show_sidebar_branding()

# =====================================================
# 2. YOUR NUMBERS (edit here if you retrain / change data)
# =====================================================
TRAIN_BENIGN, TRAIN_MALIGNANT = 1799, 1500      # approximate folder counts
TEST_BENIGN, TEST_MALIGNANT = 360, 300

# Confusion matrix on the independent test set (rows = actual, columns = predicted)
TN, FP = 235, 125     # actual Benign:    predicted Benign / predicted Malignant
FN, TP = 12, 288      # actual Malignant: predicted Benign / predicted Malignant

TRAIN_TOTAL = TRAIN_BENIGN + TRAIN_MALIGNANT
TEST_TOTAL = TEST_BENIGN + TEST_MALIGNANT
TOTAL = TRAIN_TOTAL + TEST_TOTAL


def safe_div(a, b):
    return a / b if b else 0.0


def f1(p, r):
    return safe_div(2 * p * r, p + r)


# Class-wise metrics computed from the confusion matrix
ben_p, ben_r = safe_div(TN, TN + FN), safe_div(TN, TN + FP)
mal_p, mal_r = safe_div(TP, TP + FP), safe_div(TP, TP + FN)
report = [
    ("Benign", ben_p, ben_r, f1(ben_p, ben_r), TN + FP),
    ("Malignant", mal_p, mal_r, f1(mal_p, mal_r), TP + FN),
]

# =====================================================
# 3. THEME (same look as the other pages)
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
  font-size:44px; background:radial-gradient(circle,#55E6C1 0%,#1E8F7E 60%,#1B1F5C 100%);
  border:3px solid #6C63FF; box-shadow:0 0 22px rgba(108,99,255,.55); }
.dm-title { color:#fff; font-size:38px; font-weight:800; margin:0; line-height:1.1; }
.dm-sub { color:#C5D8ED; font-size:16px; margin:6px 0 0 0; }
.dm-badge { color:#2DE2C4; font-weight:700; font-size:17px; border:1px solid #2DE2C4;
  border-radius:14px; padding:12px 26px; background:rgba(45,226,196,.08); }
.dm-section { color:#2DE2D0; font-weight:800; font-size:24px; margin:10px 0 14px 0; }

/* Metric cards */
.dm-metric { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.45);
  border-radius:18px; padding:18px 20px; position:relative; overflow:hidden; }
.dm-metric::before { content:""; position:absolute; left:0; top:0; bottom:0; width:5px; background:var(--accent); }
.dm-metric-top { display:flex; justify-content:space-between; align-items:center; }
.dm-metric-label { color:#DDE8F8; font-size:16px; font-weight:600; }
.dm-metric-icon { font-size:24px; }
.dm-metric-value { color:var(--accent); font-size:40px; font-weight:800; margin:6px 0 4px 0; }

/* Class distribution */
.dm-card { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.45);
  border-radius:18px; padding:18px 22px; height:100%; }
.dm-card-title { color:#2DE2D0; font-weight:800; font-size:19px; margin:0 0 14px 0; }
.dm-row { margin:14px 0; }
.dm-row-top { display:flex; justify-content:space-between; color:#fff; font-size:15px; margin-bottom:6px; }
.dm-bar { height:10px; border-radius:6px; background:rgba(255,255,255,.12); overflow:hidden; }
.dm-bar > div { height:100%; border-radius:6px; }

/* Confusion matrix */
.cm-wrap { display:flex; align-items:center; gap:14px; }
.cm-ylabel { writing-mode:vertical-rl; transform:rotate(180deg); color:#C5D8ED; font-weight:700; letter-spacing:1px; }
.cm-grid { flex:1; display:grid; grid-template-columns:110px 1fr 1fr; gap:10px; }
.cm-head { color:#C5D8ED; font-weight:700; text-align:center; align-self:center; padding:6px 0; }
.cm-rowlabel { color:#fff; font-weight:700; display:flex; align-items:center; justify-content:flex-end; padding-right:6px; }
.cm-cell { border-radius:16px; padding:26px 10px; text-align:center; border:1px solid rgba(255,255,255,.15); }
.cm-num { font-size:44px; font-weight:800; color:#fff; line-height:1; }
.cm-lbl { font-size:14px; color:#E8F0FF; margin-top:8px; font-weight:600; }
.cm-pct { font-size:13px; color:#D6E3F5; margin-top:2px; }
.cm-xlabel { text-align:center; color:#C5D8ED; font-weight:700; letter-spacing:1px; margin-top:12px; }

/* Report table */
.dm-table { width:100%; border-collapse:separate; border-spacing:0; overflow:hidden; border-radius:14px;
  border:1px solid rgba(63,169,255,.45); }
.dm-table th { background:linear-gradient(120deg,#2A1B63,#1B1F5C); color:#fff; padding:14px 18px;
  text-align:left; font-size:15px; }
.dm-table td { background:#0B1B3F; color:#EAF2FF; padding:14px 18px; font-size:16px;
  border-top:1px solid rgba(120,170,210,.18); }
.dm-table tr:nth-child(even) td { background:#0E2250; }
.pill { display:inline-block; padding:3px 12px; border-radius:20px; font-weight:700; }

/* Banner + explanation */
.dm-xai { background:linear-gradient(120deg,#2A1B63,#1B1F5C); border:1px solid #6C63FF;
  border-radius:18px; padding:14px 22px; margin:6px 0 14px 0; }
.dm-xai h3 { color:#fff !important; margin:0; font-size:23px; }
.dm-xai p { color:#C9C4F0; margin:6px 0 0 0; font-size:15px; }
.dm-obs { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.35);
  border-radius:14px; padding:14px 18px; color:#D6E3F5; font-size:16px; margin-bottom:10px;
  display:flex; align-items:center; gap:12px; }
[data-testid="stAlert"] { border-radius:12px; }
[data-testid="stCaptionContainer"], .stCaption { color:#AFC2D9; }
</style>
""", unsafe_allow_html=True)

# =====================================================
# 4. HEADER
# =====================================================
st.markdown("""
<div class="dm-header">
  <div class="dm-header-left">
    <div class="dm-logo">🧪</div>
    <div>
      <h1 class="dm-title">Dataset &amp; Evaluation</h1>
      <p class="dm-sub">Explore the dataset used to train and test the classification model.</p>
    </div>
  </div>
  <div class="dm-badge">✨ AI Powered</div>
</div>
""", unsafe_allow_html=True)
st.divider()

# =====================================================
# 5. DATASET OVERVIEW
# =====================================================
st.markdown('<div class="dm-section">🗂️ Dataset Overview</div>', unsafe_allow_html=True)

cards = [
    ("Training Images", TRAIN_TOTAL, "🏋️", "#55E6C1"),
    ("Test Images", TEST_TOTAL, "🧾", "#FFE066"),
    ("Total Images", TOTAL, "🖼️", "#8FD8F0"),
]
for col, (label, value, icon, color) in zip(st.columns(3, gap="medium"), cards):
    col.markdown(f"""
<div class="dm-metric" style="--accent:{color}">
  <div class="dm-metric-top"><span class="dm-metric-label">{label}</span><span class="dm-metric-icon">{icon}</span></div>
  <div class="dm-metric-value">{value:,}</div>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

# =====================================================
# 6. CLASS DISTRIBUTION
# =====================================================
st.markdown('<div class="dm-section">📊 Class Distribution</div>', unsafe_allow_html=True)


def dist_card(title, benign, malignant, approx=False):
    total = benign + malignant
    tilde = "approximately " if approx else ""
    return f"""
<div class="dm-card">
  <div class="dm-card-title">{title}</div>
  <div class="dm-row">
    <div class="dm-row-top"><span>Benign: {tilde}{benign:,} images</span><span>{benign/total*100:.1f}%</span></div>
    <div class="dm-bar"><div style="width:{benign/total*100}%; background:#55E6C1"></div></div>
  </div>
  <div class="dm-row">
    <div class="dm-row-top"><span>Malignant: {tilde}{malignant:,} images</span><span>{malignant/total*100:.1f}%</span></div>
    <div class="dm-bar"><div style="width:{malignant/total*100}%; background:#FF6B6B"></div></div>
  </div>
</div>"""


d1, d2 = st.columns(2, gap="medium")
d1.markdown(dist_card("Training dataset", TRAIN_BENIGN, TRAIN_MALIGNANT, approx=True), unsafe_allow_html=True)
d2.markdown(dist_card("Independent test dataset", TEST_BENIGN, TEST_MALIGNANT), unsafe_allow_html=True)

st.caption(
    "Dataset counts are based on the folder counts provided for this project. "
    "Check your final dataset folders if you have changed or removed images."
)
st.divider()

# =====================================================
# 7. CONFUSION MATRIX (drawn natively, no image file needed)
# =====================================================
st.markdown('<div class="dm-section">🧩 Confusion Matrix</div>', unsafe_allow_html=True)
st.caption("The confusion matrix shows how the model classified the independent test images.")


def cm_cell(value, label, row_total, bg):
    return f"""
<div class="cm-cell" style="background:{bg}">
  <div class="cm-num">{value}</div>
  <div class="cm-lbl">{label}</div>
  <div class="cm-pct">{value / row_total * 100:.1f}% of actual class</div>
</div>"""


st.markdown(f"""
<div class="dm-card">
  <div class="cm-wrap">
    <div class="cm-ylabel">ACTUAL LABEL</div>
    <div style="flex:1">
      <div class="cm-grid">
        <div></div><div class="cm-head">Predicted Benign</div><div class="cm-head">Predicted Malignant</div>
        <div class="cm-rowlabel">Benign</div>
        {cm_cell(TN, "True Negative", TN + FP, "linear-gradient(145deg,#1E8F7E,#136B63)")}
        {cm_cell(FP, "False Positive", TN + FP, "linear-gradient(145deg,#8A5A1F,#5E3C12)")}
        <div class="cm-rowlabel">Malignant</div>
        {cm_cell(FN, "False Negative", TP + FN, "linear-gradient(145deg,#9C2F3A,#6A1C26)")}
        {cm_cell(TP, "True Positive", TP + FN, "linear-gradient(145deg,#2A5CD8,#1B3D96)")}
      </div>
      <div class="cm-xlabel">PREDICTED LABEL</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

st.caption("Rows represent actual classes and columns represent predicted classes.")
st.divider()

# =====================================================
# 8. CLASS-WISE CLASSIFICATION REPORT
# =====================================================
st.markdown('<div class="dm-section">📋 Class-wise Classification Report</div>', unsafe_allow_html=True)


def pill(value):
    color = "#3DFF7A" if value >= 0.85 else ("#FFE066" if value >= 0.70 else "#FFB347")
    return f'<span class="pill" style="color:{color}; background:rgba(255,255,255,.07)">{value*100:.0f}%</span>'


rows = "".join(
    f"<tr><td><b>{name}</b></td><td>{pill(p)}</td><td>{pill(r)}</td><td>{pill(f)}</td><td>{support}</td></tr>"
    for name, p, r, f, support in report
)
st.markdown(f"""
<table class="dm-table">
  <thead><tr><th>Class</th><th>Precision</th><th>Recall</th><th>F1 Score</th><th>Support</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
""", unsafe_allow_html=True)

st.divider()

# =====================================================
# 9. EVALUATION OBSERVATIONS
# =====================================================
st.markdown("""
<div class="dm-xai">
  <h3>🔎 Evaluation Observations</h3>
  <p>What the confusion matrix tells us</p>
</div>""", unsafe_allow_html=True)

observations = [
    ("✅", f"The model correctly classified {TN} benign images."),
    ("⚠️", f"It incorrectly classified {FP} benign images as malignant."),
    ("✅", f"It correctly classified {TP} malignant images."),
    ("🚨", f"It incorrectly classified {FN} malignant images as benign."),
    ("📈", "The model achieved higher recall for the malignant class than for the benign class."),
]
for icon, text in observations:
    st.markdown(f'<div class="dm-obs"><span style="font-size:22px">{icon}</span><span>{text}</span></div>',
                unsafe_allow_html=True)

st.warning(
    "A false negative means a malignant-class test image was predicted as benign. "
    "This model is an academic prototype and must not be used for medical diagnosis."
)
