import streamlit as st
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

st.markdown("""
    <style>
    /* =====================================================================
       GLOBAL UI CLEANUP
       Hide default Streamlit elements to create a cleaner, more professional
       application interface.
       ===================================================================== */
    
    /* Hide the top Streamlit header bar (contains the app title and hamburger menu) */
    header[data-testid="stHeader"] { 
        display: none !important; 
    }
    
    /* Hide the main Streamlit hamburger menu (top-right corner) */
    #MainMenu {
        visibility: hidden;
    }
    
    /* Hide the Streamlit footer (contains "Made with Streamlit" and links) */
    footer {
        visibility: hidden;
    }
    
    /* Remove default top padding from the main content block container */
    .block-container {
        padding-top: 0rem !important;
    }
    
    /* Remove default top padding from the app view container */
    div[data-testid="stAppViewContainer"] {
        padding-top: 0rem !important;
    }


    /* =====================================================================
       TAB COMPONENT STYLING
       Customize the appearance of Streamlit tabs (st.tabs) to improve
       readability and visual hierarchy.
       ===================================================================== */
    
    /* ---------------------------------------------------------------------
       Tab Label Font Styling
       Target the text paragraph inside each tab button to increase font size
       and weight for better visibility.
       Note: Streamlit renders tab labels as markdown text inside <p> tags.
       --------------------------------------------------------------------- */
    button[data-baseweb="tab"] > div[data-testid="stMarkdownContainer"] > p {
        font-size: 20px;        /* Increase tab label font size (default is ~14px) */
        font-weight: 600;       /* Semi-bold weight for stronger visual emphasis */
    }
    
    /* ---------------------------------------------------------------------
       Tab Button Dimension Adjustments
       Increase button height and vertical padding to accommodate the larger
       font size and create a more balanced, clickable target area.
       --------------------------------------------------------------------- */
    button[data-baseweb="tab"] {
        height: 50px;           /* Set fixed height for tab buttons */
        padding-top: 10px;      /* Add top padding inside tab button */
        padding-bottom: 10px;   /* Add bottom padding inside tab button */
    }
    
    /* ---------------------------------------------------------------------
       Tab List Layout Spacing
       Increase the gap between individual tab buttons for better separation
       and a less crowded appearance.
       --------------------------------------------------------------------- */
    .stTabs [data-baseweb="tab-list"] {
        gap: 20px;              /* Horizontal spacing between tab buttons */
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
if __name__ == "__main__":
    main()
