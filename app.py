import streamlit as st
from pages.overview import render as render_overview
from pages.data_process import render as render_data_process
from pages.cell_browser import render as render_cell_browser
from pages.gene_explorer import render as render_gene_explorer
from pages.diffexpr_analysis import render as render_diffexpr_analysis
from pages.enrich_analysis import render as render_enrich_analysis
from pages.download import render as render_download
from pages.about import render as render_about


st.set_page_config(
    page_title="CellAtlas Explorer",
    page_icon="🔍",
    layout="wide"
)

st.markdown("""
            <style>
            header[data-testid="stHeader"] { display: none !important; }
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            .block-container {padding-top: 0rem !important;}
            div[data-testid="stAppViewContainer"] {
                padding-top: 0rem !important;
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
            PAGE_CONFIG[page_name]()

if __name__ == "__main__":
    main()
