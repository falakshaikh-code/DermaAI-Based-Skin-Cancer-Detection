import streamlit as st

def show_sidebar_branding():
    st.markdown("""
    <style>

    /* Sidebar background */
    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #101B30 0%,
            #142438 50%,
            #0B1528 100%
        );
        border-right: 1px solid #263D58;
    }

    /* Sidebar content spacing */
    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    /* Branding header */
    [data-testid="stSidebarNav"]::before {
        content: "🔬  SKIN AI\\A DETECTION SYSTEM";
        white-space: pre;
        display: block;
        color: #42D6C5;
        font-size: 25px;
        font-weight: 800;
        letter-spacing: 1.5px;
        line-height: 1.8;
        text-align: center;
        padding: 28px 12px;
        margin: 8px 10px 22px 10px;
        background: linear-gradient(
            135deg,
            rgba(34, 66, 100, 0.65),
            rgba(17, 35, 57, 0.85)
        );
        border: 1px solid rgba(66, 214, 197, 0.35);
        border-radius: 18px;
        box-shadow: 0 0 18px rgba(66, 214, 197, 0.10);
    }

    /* Sidebar navigation text */
    [data-testid="stSidebarNav"] a {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #DCE8F5 !important;
        padding: 12px 14px !important;
        border-radius: 10px !important;
        margin: 5px 8px !important;
        transition: all 0.25s ease-in-out;
    }

    /* Navigation hover effect */
    [data-testid="stSidebarNav"] a:hover {
        background: rgba(66, 214, 197, 0.12) !important;
        color: #42D6C5 !important;
        border-left: 3px solid #42D6C5;
    }

    /* Sidebar divider */
    [data-testid="stSidebarNav"] {
        border-top: none;
    }

    </style>
    """, unsafe_allow_html=True)