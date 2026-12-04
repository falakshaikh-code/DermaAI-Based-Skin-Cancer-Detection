import streamlit as st

from theme import apply_theme
from sidebar import show_sidebar_branding

# =====================================================
# 1. MAIN APPLICATION SETTINGS
# =====================================================

st.set_page_config(
    page_title="DermaAI - Skin Detection System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. COMMON THEME AND SIDEBAR
# =====================================================

apply_theme()
show_sidebar_branding()

# =====================================================
# 3. CENTRAL NAVIGATION
# =====================================================

pages = [
    st.Page(
        "pages/1_Home_Dashboard.py",
        title="Home Dashboard",
        icon="🏠",
        default=True
    ),

    st.Page(
        "pages/2_Skin_Image_Detection.py",
        title="Skin Image Detection",
        icon="🔬"
    ),

    st.Page(
        "pages/3_Model_Performance.py",
        title="Model Performance",
        icon="📊"
    ),

    st.Page(
        "pages/4_Dataset_Evaluation.py",
        title="Dataset Evaluation",
        icon="🧪"
    ),

    st.Page(
        "pages/5_Prediction_History.py",
        title="Prediction History",
        icon="📋"
    ),

    st.Page(
        "pages/6_About_Project.py",
        title="About Project",
        icon="ℹ️"
    )
]

# =====================================================
# 4. RUN SELECTED PAGE
# =====================================================

selected_page = st.navigation(
    pages,
    position="sidebar"
)

selected_page.run()