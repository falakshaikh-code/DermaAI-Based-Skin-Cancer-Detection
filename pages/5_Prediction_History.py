import pandas as pd
import streamlit as st

from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from theme import apply_theme
from sidebar import show_sidebar_branding

# =====================================================
# 1. PAGE SETTINGS
# =====================================================
st.set_page_config(page_title="Prediction History", page_icon="📋", layout="wide")
apply_theme()
show_sidebar_branding()

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

# =====================================================
# 2. THEME (same look as the other pages)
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
  font-size:44px; background:radial-gradient(circle,#F2B880 0%,#B8693A 60%,#1B1F5C 100%);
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

/* Cards */
.dm-card { background:linear-gradient(145deg,#0C2147,#0A1838); border:1px solid rgba(63,169,255,.45);
  border-radius:18px; padding:18px 22px; }
.dm-card-title { color:#2DE2D0; font-weight:800; font-size:19px; margin:0 0 12px 0; }
.dm-row { margin:12px 0; }
.dm-row-top { display:flex; justify-content:space-between; color:#fff; font-size:15px; margin-bottom:6px; }
.dm-bar { height:10px; border-radius:6px; background:rgba(255,255,255,.12); overflow:hidden; }
.dm-bar > div { height:100%; border-radius:6px; }

/* Empty state */
.dm-empty { text-align:center; padding:50px 20px; border:2px dashed #3FA9FF; border-radius:22px;
  background:linear-gradient(145deg,#0B1E45,#0A1736); }
.dm-empty-icon { font-size:56px; }
.dm-empty-title { color:#fff; font-size:26px; font-weight:800; margin-top:8px; }
.dm-empty-sub { color:#C5D8ED; font-size:16px; margin-top:6px; }

/* Banner */
.dm-xai { background:linear-gradient(120deg,#2A1B63,#1B1F5C); border:1px solid #6C63FF;
  border-radius:18px; padding:14px 22px; margin:6px 0 14px 0; }
.dm-xai h3 { color:#fff !important; margin:0; font-size:23px; }
.dm-xai p { color:#C9C4F0; margin:6px 0 0 0; font-size:15px; }

/* Widgets */
.stButton > button, .stDownloadButton > button { background:linear-gradient(90deg,#12BFA8,#2878D8);
  color:#fff; border:none; border-radius:10px; min-height:45px; font-weight:700; }
.stButton > button:hover, .stDownloadButton > button:hover { border:1px solid #65F0D8; color:#fff; }
div[data-baseweb="select"] > div { background-color:#142746; border-color:#315477; border-radius:10px; }
[data-testid="stDataFrame"] { border:1px solid rgba(66,214,197,.25); border-radius:12px; overflow:hidden; }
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
    <div class="dm-logo">📋</div>
    <div>
      <h1 class="dm-title">Prediction History</h1>
      <p class="dm-sub">View and download the records of images analysed during this session.</p>
    </div>
  </div>
  <div class="dm-badge">✨ AI Powered</div>
</div>
""", unsafe_allow_html=True)
st.divider()

# =====================================================
# 4. EMPTY STATE
# =====================================================
history = st.session_state.prediction_history

if not history:
    st.markdown("""
<div class="dm-empty">
  <div class="dm-empty-icon">🗂️</div>
  <div class="dm-empty-title">No prediction records are available yet.</div>
  <div class="dm-empty-sub">Go to <b>Skin Image Detection</b>, analyse an image, and return here to view its record.</div>
</div>""", unsafe_allow_html=True)
    st.caption("History is stored in the current Streamlit session. It may be cleared when the session ends.")
    st.stop()

# =====================================================
# 5. PREPARE DATA
# =====================================================
df = pd.DataFrame(history)


def find_col(*names):
    lookup = {c.lower(): c for c in df.columns}
    for n in names:
        if n.lower() in lookup:
            return lookup[n.lower()]
    return None


pred_col = find_col("Prediction", "Predicted Class", "class")
conf_col = find_col("Confidence (%)", "Confidence", "confidence score")

total = len(df)
benign = int((df[pred_col].astype(str).str.lower() == "benign").sum()) if pred_col else 0
malignant = int((df[pred_col].astype(str).str.lower() == "malignant").sum()) if pred_col else 0
avg_conf = None
if conf_col:
    avg_conf = pd.to_numeric(
        df[conf_col].astype(str).str.replace("%", "", regex=False), errors="coerce"
    ).mean()

# =====================================================
# 6. SUMMARY CARDS
# =====================================================
st.markdown('<div class="dm-section">📊 Session Summary</div>', unsafe_allow_html=True)

cards = [
    ("Total Records", f"{total}", "🧾", "#8FD8F0"),
    ("Benign Predictions", f"{benign}", "🟢", "#55E6C1"),
    ("Malignant Predictions", f"{malignant}", "🔴", "#FF6B6B"),
    ("Average Confidence", f"{avg_conf:.2f}%" if avg_conf is not None and pd.notna(avg_conf) else "—", "🎯", "#FFE066"),
]
for col, (label, value, icon, color) in zip(st.columns(4, gap="medium"), cards):
    col.markdown(f"""
<div class="dm-metric" style="--accent:{color}">
  <div class="dm-metric-top"><span class="dm-metric-label">{label}</span><span class="dm-metric-icon">{icon}</span></div>
  <div class="dm-metric-value">{value}</div>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

# Prediction split bars
if pred_col and (benign + malignant) > 0:
    b_pct = benign / (benign + malignant) * 100
    m_pct = 100 - b_pct
    st.markdown(f"""
<div class="dm-card">
  <div class="dm-card-title">Prediction Split</div>
  <div class="dm-row">
    <div class="dm-row-top"><span>Benign</span><span>{benign} ({b_pct:.1f}%)</span></div>
    <div class="dm-bar"><div style="width:{b_pct}%; background:#55E6C1"></div></div>
  </div>
  <div class="dm-row">
    <div class="dm-row-top"><span>Malignant</span><span>{malignant} ({m_pct:.1f}%)</span></div>
    <div class="dm-bar"><div style="width:{m_pct}%; background:#FF6B6B"></div></div>
  </div>
</div>""", unsafe_allow_html=True)

st.divider()

# =====================================================
# 7. RECORDS TABLE
# =====================================================
st.markdown("""
<div class="dm-xai">
  <h3>🕘 Prediction Records</h3>
  <p>Every image analysed during this session</p>
</div>""", unsafe_allow_html=True)

view_df = df.copy()

if pred_col:
    choice = st.selectbox("Filter by prediction", ["All", "Benign", "Malignant"])
    if choice != "All":
        view_df = view_df[view_df[pred_col].astype(str).str.lower() == choice.lower()]

# newest first
view_df = view_df.iloc[::-1].reset_index(drop=True)
st.dataframe(view_df, use_container_width=True, hide_index=True)
st.caption(f"Showing {len(view_df)} of {total} records (newest first).")
# =====================================================
# PDF REPORT GENERATION
# =====================================================

def generate_history_pdf(dataframe):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=12 * mm,
        leftMargin=12 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#142B50"),
        alignment=TA_CENTER,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#52677F"),
        alignment=TA_CENTER,
        spaceAfter=15
    )

    cell_style = ParagraphStyle(
        "CellStyle",
        parent=styles["Normal"],
        fontSize=8,
        leading=10,
        wordWrap="CJK"
    )

    header_style = ParagraphStyle(
        "HeaderStyle",
        parent=styles["Normal"],
        fontSize=8,
        leading=10,
        textColor=colors.white,
        alignment=TA_CENTER
    )

    story = []

    story.append(Paragraph("DermaAI - Prediction History Report", title_style))

    story.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}",
            subtitle_style
        )
    )

    story.append(Paragraph(
        f"<b>Total prediction records:</b> {len(dataframe)}",
        styles["Normal"]
    ))

    story.append(Spacer(1, 12))

    # Prepare table headings
    table_data = [[
        Paragraph(escape(str(col)), header_style)
        for col in dataframe.columns
    ]]

    # Add prediction records
    for _, row in dataframe.iterrows():

        row_data = []

        for value in row:
            if pd.isna(value) if not isinstance(value, (list, dict, tuple)) else False:
                value = ""

            row_data.append(
                Paragraph(escape(str(value)), cell_style)
            )

        table_data.append(row_data)

    # Calculate equal column widths
    available_width = landscape(A4)[0] - 24 * mm
    column_count = max(len(dataframe.columns), 1)
    column_width = available_width / column_count

    report_table = Table(
        table_data,
        colWidths=[column_width] * column_count,
        repeatRows=1
    )

    report_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#142B50")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#C5D5E5")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#EAF3FA")
        ]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    story.append(report_table)
    story.append(Spacer(1, 15))

    story.append(Paragraph(
        "<b>Disclaimer:</b> This report is generated by an educational "
        "AI skin cancer detection prototype. It is not a medical diagnosis. "
        "Consult a qualified healthcare professional about any skin concern.",
        styles["Normal"]
    ))

    doc.build(story)

    buffer.seek(0)

    return buffer.getvalue()

# =====================================================
# 8. DOWNLOAD / CLEAR
# =====================================================

d1, d2, d3 = st.columns(3, gap="medium")

d1.download_button(
    "⬇️ Download CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="prediction_history.csv",
    mime="text/csv",
    use_container_width=True,
)

d2.download_button(
    "📄 Download PDF Report",
    data=generate_history_pdf(df),
    file_name="DermaAI_Prediction_History.pdf",
    mime="application/pdf",
    use_container_width=True,
)

if d3.button("🗑️ Clear History", use_container_width=True):
    st.session_state.prediction_history = []
    st.rerun()

st.caption("History is stored in the current Streamlit session. It may be cleared when the session ends.")

st.warning(
    "These records come from an educational prototype and are not medical results. "
    "Please consult a qualified healthcare professional about any skin concern."
)