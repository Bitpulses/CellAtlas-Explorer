###################################################################################################################################################
#  ██████╗███████╗██╗     ██╗      █████╗ ████████╗██╗      █████╗ ███████╗    ███████╗██╗  ██╗██████╗ ██╗     ██████╗ ██████╗ ███████╗██████╗    #
# ██╔════╝██╔════╝██║     ██║     ██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝    ██╔════╝╚██╗██╔╝██╔══██╗██║     ██╔═══██╗██╔══██╗██╔════╝██╔══██╗  #
# ██║     █████╗  ██║     ██║     ███████║   ██║   ██║     ███████║███████╗    █████╗   ╚███╔╝ ██████╔╝██║     ██║   ██║██████╔╝█████╗  ██████╔╝  #
# ██║     ██╔══╝  ██║     ██║     ██╔══██║   ██║   ██║     ██╔══██║╚════██║    ██╔══╝   ██╔██╗ ██╔═══╝ ██║     ██║   ██║██╔══██╗██╔══╝  ██╔══██╗  #
# ╚██████╗███████╗███████╗███████╗██║  ██║   ██║   ███████╗██║  ██║███████║    ███████╗██╔╝ ██╗██║     ███████╗╚██████╔╝██║  ██║███████╗██║  ██║  #
#  ╚═════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝  #
###################################################################################################################################################

import streamlit as st

# =============================================================================
# INITIALIZE SESSION STATE
# This must be done before the loader logic to track if it's the first run.
# =============================================================================
if "initialized" not in st.session_state:
    st.session_state.initialized = False

# =============================================================================
# PAGE CONFIGURATION
# Must be the first Streamlit command in the script
# =============================================================================
st.set_page_config(
    page_title="CellAtlas Explorer",
    page_icon="🧬",
    layout="wide"
)

# =============================================================================
# INITIAL LOADING MASK
# This placeholder displays a full-screen animation while the backend 
# initializes heavy data modules and renders tabs.
# =============================================================================
loading_placeholder = st.empty()
if not st.session_state.initialized:
    with loading_placeholder.container():
        st.markdown("""
            <style>
            /* Full-screen overlay to hide the "white screen" during startup */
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
            
            /* Spinner CSS animation */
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
                    <p style="color: #666; font-size: 1.2rem;">System initializing, loading data analysis engine...</p>
                </div>
            </div>
        """, unsafe_allow_html=True)

# =============================================================================
# GLOBAL CSS STYLING
# Customizes Streamlit's default UI components and tab appearance.
# =============================================================================
# st.markdown("""
#     <style>
#     /* Hide default Streamlit header, menu, and footer */
#     header[data-testid="stHeader"] { display: none !important; }
#     #MainMenu { visibility: hidden; }
#     footer { visibility: hidden; }
    
#     /* Optimize spacing for a cleaner look */
#     .block-container { padding-top: 0.5rem !important; }
#     div[data-testid="stAppViewContainer"] { padding-top: 0rem !important; }

#     /* Custom styling for Tab labels */
#     button[data-baseweb="tab"] > div[data-testid="stMarkdownContainer"] > p {
#         font-size: 20px;
#         font-weight: 600;
#     }
#     button[data-baseweb="tab"] {
#         height: 50px;
#         padding-top: 10px;
#         padding-bottom: 10px;
#     }
#     /* Add spacing between individual tabs */
#     .stTabs [data-baseweb="tab-list"] {
#         gap: 20px;
#     }
#     </style>
# """, unsafe_allow_html=True)

st.markdown("""
    <style>
    /* Hide default Streamlit header, menu, and footer */
    header[data-testid="stHeader"] { display: none !important; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    
    /* Optimize spacing for a cleaner look */
    .block-container { padding-top: 0.5rem !important; }
    div[data-testid="stAppViewContainer"] { padding-top: 0rem !important; }

    /* Tab Labels - Unselected state */
    button[data-baseweb="tab"] > div[data-testid="stMarkdownContainer"] > p {
        font-size: 20px;
        font-weight: 600;
        transition: font-size 0.15s ease, font-weight 0.15s ease;
    }

    /* Tab Labels - Selected state: bigger & bolder */
    button[data-baseweb="tab"][aria-selected="true"] > div[data-testid="stMarkdownContainer"] > p {
        font-size: 25px;
        font-weight: 800;
    }

    /* Tab button body */
    button[data-baseweb="tab"] {
        height: 50px;
        padding-top: 10px;
        padding-bottom: 10px;
        transition: all 0.3s ease;
    }

    /* Bottom indicator bar smooth animation */
    .stTabs [data-baseweb="tab-highlight"] {
        height: 5px !important;
        transition: transform 0.15s ease-out,
                    width 0.15s ease-out,
                    left 0.15s ease-out;
    }
             
    /* Add spacing between individual tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
            
    .stTabs [data-baseweb="tab-border"] {
        height: 5px;
    }
    </style>
""", unsafe_allow_html=True)



# =============================================================================
# HEAVY IMPORTS (The "Silence" Period happens here)
# Since the loader is already "sent" to the browser, the user sees the spinner
# while Python is busy importing these modules.
# =============================================================================
try:
    from webpages.overview import render as render_overview
    from webpages.data_process import render as render_data_process
    from webpages.cell_browser import render as render_cell_browser
    from webpages.gene_explorer import render as render_gene_explorer
    from webpages.diffexpr_analysis import render as render_diffexpr_analysis
    from webpages.enrich_analysis import render as render_enrich_analysis
    from webpages.download import render as render_download
    from webpages.about import render as render_about
except Exception as e:
    st.error("Engine Import Failed. Please check environment dependencies.")
    st.stop()


# =============================================================================
# PAGE ROUTING CONFIGURATION
# Maps tab titles to their respective render functions.
# =============================================================================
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
    """
    Main application entry point.
    Initializes tabs and renders content sequentially.
    """
    
    # Initialize the tab components based on keys in PAGE_CONFIG
    tabs = st.tabs(list(PAGE_CONFIG.keys()))

    # Iterate through tabs and execute the corresponding render function
    for idx, page_name in enumerate(PAGE_CONFIG.keys()):
        with tabs[idx]:
            try:
                # Heavy computation happens here; the loading mask remains
                # visible until the loop finishes.
                PAGE_CONFIG[page_name]()
            except Exception as e:
                st.error(f"⚠️ Error loading page: '{page_name}'")
                st.exception(e)

    # =========================================================================
    # POST-INITIALIZATION
    # Once all tabs are rendered, clear the loading placeholder to reveal the UI.
    # =========================================================================
    if not st.session_state.initialized:
        # Clear the placeholder
        loading_placeholder.empty()
        # Set the flag to True so this doesn't run again on widget interactions
        st.session_state.initialized = True

if __name__ == "__main__":
    main()