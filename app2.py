import streamlit as st
import streamlit.components.v1 as components
from webpages.overview import render as render_overview
from webpages.data_process import render as render_data_process
from webpages.cell_browser import render as render_cell_browser
from webpages.gene_explorer import render as render_gene_explorer
from webpages.diffexpr_analysis import render as render_diffexpr_analysis
from webpages.enrich_analysis import render as render_enrich_analysis
from webpages.download import render as render_download
from webpages.about import render as render_about

st.set_page_config(
    page_title="CellAtlas Explorer",
    page_icon="🔍",
    layout="wide"
)

loading_placeholder = st.empty()

with loading_placeholder.container():
    st.markdown("""
        <style>
        #custom-loader-container {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background-color: white;
            z-index: 999999;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }
        .loader-spinner {
            border: 8px solid #f3f3f3;
            border-top: 8px solid #3c7cc5;
            border-radius: 50%;
            width: 70px;
            height: 70px;
            animation: spin-animation 1s linear infinite;
        }
        @keyframes spin-animation {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        .loader-text {
            font-family: "Source Sans Pro", sans-serif;
            color: #333;
            margin-top: 25px;
            text-align: center;
        }
        </style>
        <div id="custom-loader-container">
            <div class="loader-spinner"></div>
            <div class="loader-text">
                <h2 style="margin-bottom: 10px;">🧬 CellAtlas Explorer</h2>
                <p style="color: #666;">System is initializing. Data analysis engine is being loaded...</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <style>
    header[data-testid="stHeader"] { display: none !important; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    .block-container { padding-top: 0rem !important; }
    div[data-testid="stAppViewContainer"] { padding-top: 0rem !important; }

    /* Tab customize */
    button[data-baseweb="tab"] > div[data-testid="stMarkdownContainer"] > p {
        font-size: 20px;
        font-weight: 600;
    }
    button[data-baseweb="tab"] {
        height: 50px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 20px;
    }
    </style>
""", unsafe_allow_html=True)

PAGE_CONFIG = {
    "Data Overview": render_overview,
    "Data Process": render_data_process,
    "Cell Analysis": render_cell_browser,
    "Gene Search": render_gene_explorer, 
    "Differential Expression": render_diffexpr_analysis,
    "Functional Enrichment": render_enrich_analysis,
    "Download": render_download,
    "About❓": render_about,
}

def main():
    tabs = st.tabs(list(PAGE_CONFIG.keys()))

    for idx, page_name in enumerate(PAGE_CONFIG.keys()):
        with tabs[idx]:
            try:
                PAGE_CONFIG[page_name]()
            except Exception as e:
                st.error(f"⚠️ Page '{page_name}' Some Error!")
                st.exception(e)
    loading_placeholder.empty()

if __name__ == "__main__":
    main()