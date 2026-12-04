import streamlit as st
import pandas as pd
from pathlib import Path

# Image stored in main project folder
BASE_DIR = Path(__file__).resolve().parent.parent
HERO_IMAGE = BASE_DIR / "skin_ai_hero_banner.png"


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: #050824;
    color: #ffffff;
    font-family: Arial, sans-serif;
}

.block-container {
    padding: 1rem 1.5rem 1rem 1.5rem;
    max-width: 1600px;
}


/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #160052,
        #090D45,
        #08072E
    );
    border-right: 1px solid #4220A5;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.2rem;
}

/* SIDEBAR BRAND */
.brand {
    text-align: center;
    padding: 12px 5px 24px 5px;
    border-bottom: 1px solid #44318C;
    margin-bottom: 20px;
}

.brand-icon {
    font-size: 54px;
    color: #00DFFF;
}

.brand h2 {
    color: white !important;
    font-size: 21px;
    margin: 5px 0;
}

.brand p {
    color: #B8C8FF;
    margin: 0;
}

/* SIDEBAR LINKS */
[data-testid="stSidebar"] .stPageLink a {
    background: rgba(22, 32, 105, 0.55);
    border-radius: 10px;
    padding: 11px;
    margin-bottom: 8px;
    color: white !important;
    border: 1px solid transparent;
}

[data-testid="stSidebar"] .stPageLink a:hover {
    background: linear-gradient(
        90deg,
        #8129FF,
        #3516C9
    );
    border: 1px solid #A55AFF;
}

/* SIDEBAR BOTTOM CARD */
.side-bottom {
    background: linear-gradient(
        135deg,
        #18065E,
        #101A71
    );
    border: 1px solid #682BFF;
    border-radius: 18px;
    padding: 20px 10px;
    text-align: center;
    margin-top: 65px;
}

.side-bottom .heart {
    font-size: 43px;
    color: #00E5FF;
}

.side-bottom h4 {
    color: white;
    margin: 8px 0 0 0;
}

/* TOP HEADER */
.topbar {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    color: #E4E8FF;
    font-size: 14px;
    padding: 5px 10px 15px 10px;
}

/* HERO IMAGE */
.hero-image {
    border: 1px solid #A13AFF;
    border-radius: 22px;
    overflow: hidden;
    box-shadow: 0 0 25px rgba(100, 35, 255, 0.3);
}

/* SECTION HEADINGS */
h2, h3 {
    color: white !important;
}

.section-title {
    color: white;
    font-size: 21px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 14px;
}

/* STAT CARDS */
.stat-card {
    height: 82px;
    padding: 15px;
    border-radius: 18px;
    display: flex;
    align-items: center;
    gap: 15px;
    background: linear-gradient(
        120deg,
        #170B62,
        #082C78
    );
    border: 1px solid #5426F5;
    box-shadow: 0 5px 15px rgba(0,0,0,0.25);
}

.stat-card .emoji {
    font-size: 35px;
}

.stat-card .label {
    font-size: 13px;
    color: #D5D9FF;
}

.stat-card .value {
    font-size: 25px;
    font-weight: 800;
    color: white;
    margin-top: 3px;
}

.stat-card.teal {
    border-color: #00CFCB;
}

.stat-card.pink {
    border-color: #A52BFF;
}

.stat-card.gold {
    border-color: #FFAD46;
}

/* DASHBOARD PANELS */
.panel {
    background: linear-gradient(
        140deg,
        #101052,
        #080B39
    );
    border: 1px solid #5524F4;
    border-radius: 18px;
    padding: 18px;
    min-height: 165px;
}

.panel-title {
    font-size: 20px;
    color: white;
    font-weight: bold;
    margin-bottom: 14px;
}

.activity-row {
    display: flex;
    justify-content: space-between;
    padding: 9px 0;
    border-bottom: 1px solid #292D72;
    font-size: 13px;
    color: #E5E8FF;
}

.activity-time {
    color: #B9B8F2;
}

/* QUICK ACCESS CARDS */
.quick-card {
    background: linear-gradient(
        120deg,
        #19105D,
        #160B55
    );
    border: 1px solid #612AFF;
    border-radius: 16px;
    padding: 15px;
    min-height: 75px;
}

.quick-card .quick-icon {
    font-size: 28px;
}

.quick-card .quick-title {
    font-weight: bold;
    color: white;
    font-size: 14px;
}

.quick-card .quick-desc {
    font-size: 12px;
    color: #C7C8FF;
    margin-top: 5px;
}

/* BUTTONS */
.stButton button {
    background: linear-gradient(
        90deg,
        #9B32FF,
        #2259FF
    );
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

.stButton button:hover {
    border: 1px solid #00E5FF;
    color: white;
}

/* CHART */
[data-testid="stChart"] {
    background: transparent;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #D4D6FF;
    border-top: 1px solid #40218E;
    padding: 12px;
    font-size: 12px;
    margin-top: 15px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# TOP BAR
# ==================================================

st.markdown("""
<div class="topbar">
    🔔 &nbsp;&nbsp; 🟣 &nbsp; Hello, Student
</div>
""", unsafe_allow_html=True)


# ==================================================
# HERO BANNER
# ==================================================

if HERO_IMAGE.exists():

    st.image(
        str(HERO_IMAGE),
        use_container_width=True
    )

else:

    st.error(
        "Hero image not found. Place "
        "skin_ai_hero_banner.png in your main project folder."
    )

# Functional detection button
col1, col2, col3 = st.columns([1, 1, 5])

with col1:

    if st.button(
        "🔬 Start Detection",
        use_container_width=True
    ):
        st.switch_page(
            "pages/2_Skin_Image_Detection.py"
        )


# ==================================================
# STATISTICS
# ==================================================

st.markdown(
    '<div class="section-title">📊 Project Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="stat-card pink">
        <div class="emoji">🧠</div>
        <div>
            <div class="label">AI Architecture</div>
            <div class="value">CNN</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="stat-card teal">
        <div class="emoji">🎯</div>
        <div>
            <div class="label">Test Accuracy</div>
            <div class="value">79.24%</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat-card">
        <div class="emoji">🖼️</div>
        <div>
            <div class="label">Test Images</div>
            <div class="value">660</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="stat-card gold">
        <div class="emoji">📚</div>
        <div>
            <div class="label">Classes</div>
            <div class="value">2</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# ==================================================
# RECENT ACTIVITY AND MODEL PERFORMANCE
# ==================================================

left, right = st.columns([1, 1.15])

with left:

    with st.container(border=True):

        st.subheader("📋 Recent Activity")

        st.caption("🟢 Live")

        activities = [
            ("🖼️ Image classified as Benign", "2 min ago"),
            ("🖼️ Image classified as Malignant", "5 min ago"),
            ("🖼️ Image classified as Benign", "8 min ago")
        ]

        for activity, time in activities:

            col1, col2 = st.columns([3, 1])

            with col1:
                st.write(activity)

            with col2:
                st.caption(time)

            st.divider()

    if st.button(
        "View All Predictions →",
        key="view_all",
        use_container_width=True
    ):
        st.switch_page(
            "pages/5_Prediction_History.py"
        )


with right:

    with st.container(border=True):

        st.subheader("📊 Model Performance")

        chart_data = pd.DataFrame({
            "Epoch": list(range(1, 9)),
            "Accuracy": [
                25, 48, 65, 48,
                63, 48, 76, 79.24
            ]
        })

        st.line_chart(
            chart_data,
            x="Epoch",
            y="Accuracy",
            height=250,
            color="#00E5FF"
        )

        st.caption(
            "Test accuracy: 79.24%"
        )

# ==================================================
# QUICK ACCESS CARDS
# ==================================================

st.markdown("")

q1, q2, q3, q4 = st.columns(4)

quick_cards = [
    ("🔬", "Skin Image Detection", "Upload & Analyze"),
    ("📊", "Model Performance", "View Metrics"),
    ("🗂️", "Dataset Evaluation", "Explore Dataset"),
    ("🕒", "Prediction History", "Check Records")
]

columns = [q1, q2, q3, q4]

for col, item in zip(columns, quick_cards):

    with col:

        st.markdown(f"""
        <div class="quick-card">
            <div class="quick-icon">{item[0]}</div>
            <div class="quick-title">{item[1]}</div>
            <div class="quick-desc">{item[2]}</div>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    © 2026 Skin Cancer Detection AI
    &nbsp; | &nbsp;
    Powered by Deep Learning & Streamlit
    &nbsp; | &nbsp;
    🎗️ Early Detection Saves Lives
</div>
""", unsafe_allow_html=True)