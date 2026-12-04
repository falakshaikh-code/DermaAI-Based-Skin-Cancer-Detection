from pathlib import Path

import streamlit as st

from theme import apply_theme
from sidebar import show_sidebar_branding

# =====================================================
# 1. PAGE SETTINGS
# =====================================================
st.set_page_config(page_title="Model Performance", page_icon="📊", layout="wide")
apply_theme()
show_sidebar_branding()

# =====================================================
# 2. YOUR RESULTS  (edit these if you retrain the model)
# =====================================================
ACCURACY = 79.24
PRECISION = 69.73
RECALL = 96.00
F1_SCORE = 80.79
TEST_IMAGES = 660

# Put the exact paths of your saved training graphs here.
# If left as None, the page searches common folders automatically.
ACCURACY_GRAPH_PATH = None   # e.g. Path("model/accuracy_graph.png")
LOSS_GRAPH_PATH = None       # e.g. Path("model/loss_graph.png")


def find_graph(explicit, keyword):
    if explicit and Path(explicit).exists():
        return Path(explicit)
    for folder in [".", "model", "models", "results", "assets", "images", "static", "outputs"]:
        base = Path(folder)
        if base.exists():
            for pattern in (f"*{keyword}*.png", f"*{keyword}*.jpg", f"*{keyword}*.jpeg"):
                matches = sorted(base.glob(pattern))
                if matches:
                    return matches[0]
    return None


# =====================================================
# 3. THEME (same look as the Skin Image Detection page)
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
  font-size:44px; background:radial-gradient(circle,#3FA9FF 0%,#2A4FB5 60%,#1B1F5C 100%);
  border:3px solid #6C63FF; box-shadow:0 0 22px rgba(108,99,255,.55); }
.dm-title { color:#fff; font-size:38px; font-weight:800; margin:0; line-height:1.1; }
.dm-sub { color:#C5D8ED; font-size:16px; margin:6px 0 0 0; }
.dm-badge { color:#2DE2C4; font-weight:700; font-size:17px; border:1px solid #2DE2C4;
  border-radius:14px; padding:12px 26px; background:rgba(45,226,196,.08); }

/* Section title */
.dm-section { color:#2DE2D0; font-weight:800; font-size:24px; margin:10px 0 14px 0; }

/* Metric cards */
.dm-metric { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.45);
  border-radius:18px; padding:18px 20px; position:relative; overflow:hidden; }
.dm-metric::before { content:""; position:absolute; left:0; top:0; bottom:0; width:5px; background:var(--accent); }
.dm-metric-top { display:flex; justify-content:space-between; align-items:center; }
.dm-metric-label { color:#DDE8F8; font-size:16px; font-weight:600; }
.dm-metric-icon { font-size:24px; }
.dm-metric-value { color:var(--accent); font-size:40px; font-weight:800; margin:6px 0 10px 0; }
.dm-bar { height:8px; border-radius:6px; background:rgba(255,255,255,.12); overflow:hidden; }
.dm-bar > div { height:100%; border-radius:6px; background:var(--accent); }
.dm-metric-hint { color:#AFC2D9; font-size:13px; margin-top:10px; }

/* Info banner */
.dm-xai { background:linear-gradient(120deg,#2A1B63,#1B1F5C); border:1px solid #6C63FF;
  border-radius:18px; padding:14px 22px; margin:6px 0 14px 0; }
.dm-xai h3 { color:#fff !important; margin:0; font-size:23px; }
.dm-xai p { color:#C9C4F0; margin:6px 0 0 0; font-size:15px; }

/* Graph cards */
[data-testid="stVerticalBlockBorderWrapper"] { background:linear-gradient(145deg,#0C2147,#0A1838);
  border:1px solid rgba(63,169,255,.45) !important; border-radius:18px !important; }
.dm-graph-title { color:#2DE2D0; font-weight:800; font-size:19px; margin:0 0 8px 0; }

/* Explanation cards */
.dm-explain { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.35);
  border-radius:16px; padding:16px 20px; height:100%; }
.dm-explain b { color:#2DE2D0; font-size:18px; }
.dm-explain p { color:#D6E3F5; font-size:15px; margin:6px 0 0 0; }

[data-testid="stAlert"] { border-radius:12px; }
.stCaption, [data-testid="stCaptionContainer"] { color:#AFC2D9; }
</style>
""", unsafe_allow_html=True)

# =====================================================
# 4. HEADER
# =====================================================
st.markdown("""
<div class="dm-header">
  <div class="dm-header-left">
    <div class="dm-logo">📊</div>
    <div>
      <h1 class="dm-title">Model Performance</h1>
      <p class="dm-sub">Evaluation results of the trained skin cancer classification model.</p>
    </div>
  </div>
  <div class="dm-badge">✨ AI Powered</div>
</div>
""", unsafe_allow_html=True)

st.divider()

# =====================================================
# 5. OVERALL TEST PERFORMANCE
# =====================================================
st.markdown('<div class="dm-section">🎯 Overall Test Performance</div>', unsafe_allow_html=True)

metrics = [
    ("Accuracy", ACCURACY, "✅", "#3DFF7A", "All test images classified correctly"),
    ("Precision", PRECISION, "🎯", "#FFE066", "Predicted malignant that were truly malignant"),
    ("Recall", RECALL, "🔍", "#55E6C1", "Actual malignant images correctly found"),
    ("F1 Score", F1_SCORE, "⚖️", "#8FD8F0", "Balance between precision and recall"),
]

cols = st.columns(4, gap="medium")
for col, (label, value, icon, color, hint) in zip(cols, metrics):
    col.markdown(f"""
<div class="dm-metric" style="--accent:{color}">
  <div class="dm-metric-top">
    <span class="dm-metric-label">{label}</span><span class="dm-metric-icon">{icon}</span>
  </div>
  <div class="dm-metric-value">{value:.2f}%</div>
  <div class="dm-bar"><div style="width:{value}%"></div></div>
  <div class="dm-metric-hint">{hint}</div>
</div>""", unsafe_allow_html=True)

st.caption(f"Metrics are calculated using the independent test dataset of {TEST_IMAGES} images.")

st.divider()

# =====================================================
# 6. TRAINING PERFORMANCE
# =====================================================
st.markdown('<div class="dm-section">📈 Training Performance</div>', unsafe_allow_html=True)

acc_path = find_graph(ACCURACY_GRAPH_PATH, "accuracy")
loss_path = find_graph(LOSS_GRAPH_PATH, "loss")

g1, g2 = st.columns(2, gap="medium")

with g1:
    with st.container(border=True):
        st.markdown('<div class="dm-graph-title">Accuracy Graph</div>', unsafe_allow_html=True)
        if acc_path:
            st.image(str(acc_path), use_container_width=True)
        else:
            st.warning("Accuracy graph not found. Set ACCURACY_GRAPH_PATH at the top of this file.")

with g2:
    with st.container(border=True):
        st.markdown('<div class="dm-graph-title">Loss Graph</div>', unsafe_allow_html=True)
        if loss_path:
            st.image(str(loss_path), use_container_width=True)
        else:
            st.warning("Loss graph not found. Set LOSS_GRAPH_PATH at the top of this file.")

st.caption(
    "Blue = training, orange = validation. A widening gap between the two lines can "
    "mean the model is starting to overfit."
)

st.divider()

# =====================================================
# 7. UNDERSTANDING THE EVALUATION METRICS
# =====================================================
st.markdown("""
<div class="dm-xai">
  <h3>💡 Understanding the Evaluation Metrics</h3>
  <p>What each number means for this project</p>
</div>""", unsafe_allow_html=True)

e1, e2 = st.columns(2, gap="medium")
e3, e4 = st.columns(2, gap="medium")

e1.markdown('<div class="dm-explain"><b>Accuracy</b><p>Percentage of all test images classified correctly.</p></div>', unsafe_allow_html=True)
e2.markdown('<div class="dm-explain"><b>Precision</b><p>How many images predicted as malignant were actually malignant.</p></div>', unsafe_allow_html=True)
e3.markdown('<div class="dm-explain"><b>Recall</b><p>How many actual malignant images were correctly identified.</p></div>', unsafe_allow_html=True)
e4.markdown('<div class="dm-explain"><b>F1 Score</b><p>Balance between precision and recall.</p></div>', unsafe_allow_html=True)

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

st.info(
    "A high recall is important in this project because missing a malignant-class "
    "image is a serious limitation to consider."
)
st.info(
    f"Reading these results: recall ({RECALL:.2f}%) is much higher than precision "
    f"({PRECISION:.2f}%), so the model catches most malignant images but also flags "
    "many benign ones as malignant (false alarms)."
)
st.warning(
    "This is an educational prototype. Its predictions and metrics are not a "
    "substitute for professional medical examination or diagnosis."
)
