import streamlit as st


def apply_theme():

    st.markdown("""
    <style>

    /* =====================================
       GLOBAL THEME
    ===================================== */

    .stApp {
        background: #050824;
        color: white;
        font-family: Arial, sans-serif;
    }

    .block-container {
        padding: 1.5rem 2rem;
        max-width: 1600px;
        width: 100%;
    }

    h1, h2, h3 {
        color: white !important;
    }

    p, label, span {
        overflow-wrap: break-word;
    }


    /* =====================================
       SIDEBAR
    ===================================== */

    [data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #25283F 0%,
        #343852 50%,
        #202338 100%
    ) !important;

    border-right: 1px solid #626B91;
}

[data-testid="stSidebar"] * {
    color: white;
    font-size: 14px;
}

/* Compact navigation items */
[data-testid="stSidebar"] .stPageLink a {
    background: rgba(22, 32, 105, 0.65);
    border-radius: 10px;
    padding: 8px 10px;
    margin-bottom: 4px;
    border: 1px solid transparent;
    white-space: normal;
    overflow-wrap: anywhere;
    line-height: 1.3;
    font-size: 14px !important;
}

/* Hover effect */
[data-testid="stSidebar"] .stPageLink a:hover {
    background: linear-gradient(
        90deg,
        #59658F,
        #424D76
    ) !important;

    border: 1px solid #A5B4FC;
    border-radius: 10px;
}


    /* =====================================
       BUTTONS
    ===================================== */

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
        max-width: 100%;
        white-space: normal;
    }

    .stButton button:hover {
        border: 1px solid #A5B4FC;
        color: white;
    }


    /* =====================================
       FILE UPLOADER
    ===================================== */

    [data-testid="stFileUploader"] {
        background: linear-gradient(
            120deg,
            #101A50,
            #082C55
        );

        border: 1px solid #00CFCB;
        border-radius: 15px;
        padding: 15px;
        max-width: 100%;
    }


    /* =====================================
       IMAGES AND CHARTS
    ===================================== */

    [data-testid="stImage"],
    [data-testid="stPlotlyChart"],
    [data-testid="stVegaLiteChart"],
    [data-testid="stArrowVegaLiteChart"] {
        max-width: 100%;
    }

    img {
        max-width: 100%;
        height: auto;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        max-width: 100%;
        overflow-x: auto;
    }


    /* =====================================
       TABLET RESPONSIVENESS
       769px - 1024px
    ===================================== */

    @media screen and (min-width: 601px) and (max-width: 1024px) {

        .block-container {
            padding: 1.25rem 1.25rem;
        }

        div[data-testid="stHorizontalBlock"] {
            flex-wrap: wrap !important;
            gap: 1rem !important;
        }

        div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
            flex: 1 1 calc(50% - 1rem) !important;
            min-width: 0 !important;
            max-width: 100% !important;
        }

        h1 {
            font-size: 2rem !important;
        }

        h2 {
            font-size: 1.6rem !important;
        }

        h3 {
            font-size: 1.25rem !important;
        }
    }


    /* =====================================
       MOBILE RESPONSIVENESS
       768px and below
    ===================================== */

    @media screen and (max-width: 600px) {

        .block-container {
            padding: 1rem 0.8rem !important;
            max-width: 100% !important;
        }

        /* Stack dashboard columns vertically */

        div[data-testid="stHorizontalBlock"] {
            flex-wrap: wrap !important;
            gap: 0.8rem !important;
        }

        div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
            flex: 1 1 100% !important;
            min-width: 100% !important;
            max-width: 100% !important;
        }

        /* Responsive headings */

        h1 {
            font-size: 1.65rem !important;
            line-height: 1.3 !important;
        }

        h2 {
            font-size: 1.4rem !important;
            line-height: 1.3 !important;
        }

        h3 {
            font-size: 1.15rem !important;
        }

        p {
            font-size: 0.92rem;
        }

        /* Full-width buttons */

        .stButton button,
        .stDownloadButton button {
            width: 100% !important;
            min-height: 42px;
            white-space: normal !important;
        }

        /* File uploader */

        [data-testid="stFileUploader"] {
            padding: 10px;
        }

        /* Images and charts */

        [data-testid="stImage"],
        [data-testid="stPlotlyChart"],
        [data-testid="stVegaLiteChart"] {
            width: 100% !important;
        }

        /* Tables */

        [data-testid="stDataFrame"],
        [data-testid="stTable"] {
            width: 100% !important;
            overflow-x: auto !important;
        }

        /* Sidebar navigation */

        [data-testid="stSidebar"] .stPageLink a {
            padding: 10px;
            font-size: 0.9rem;
        }

        /* Reduce excess vertical spacing */

        [data-testid="stVerticalBlock"] {
            gap: 0.8rem;
        }

    }


    /* =====================================
       SMALL MOBILE SCREENS
       480px and below
    ===================================== */

    @media screen and (max-width: 480px) {

        .block-container {
            padding: 0.8rem 0.6rem !important;
        }

        h1 {
            font-size: 1.45rem !important;
        }

        h2 {
            font-size: 1.25rem !important;
        }

        h3 {
            font-size: 1.05rem !important;
        }

        [data-testid="stFileUploader"] {
            padding: 8px;
        }

    }

    </style>
    """, unsafe_allow_html=True)