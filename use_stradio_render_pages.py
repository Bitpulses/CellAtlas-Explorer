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
# initializes heavy data modules and renders the first page.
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
# Customizes Streamlit's default UI components and radio-as-tabs appearance.
# =============================================================================
st.markdown("""
    <style>
    /* Hide default Streamlit header, menu, and footer */
    header[data-testid="stHeader"] { display: none !important; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    
    /* Optimize spacing for a cleaner look */
    .block-container { padding-top: 0.5rem !important; }
    div[data-testid="stAppViewContainer"] { padding-top: 0rem !important; }

    /* =======================================================================
       CUSTOM TAB BAR — st.radio styled as scrollable tabs
       ======================================================================= */

    /* Remove fieldset default styling */
    div[data-testid="stRadio"] > fieldset {
        border: none !important;
        padding: 0 !important;
        margin: 0 !important;
        overflow: visible !important;
    }

    /* The radio group row = the tab bar */
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;          /* Never wrap — single row */
        gap: 0px !important;
        border-bottom: 2px solid #d9d9d9 !important;  /* Gray baseline */
        padding: 0 !important;
        margin-bottom: 20px !important;
        overflow-x: auto !important;           /* Scroll when overflow */
        overflow-y: hidden !important;
        -webkit-overflow-scrolling: touch !important;
        scrollbar-width: thin !important;       /* Firefox thin scrollbar */
        scrollbar-color: #ccc transparent !important;
    }

    /* Thin scrollbar for WebKit (Chrome/Edge/Safari) */
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"]::-webkit-scrollbar {
        height: 3px !important;
    }
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"]::-webkit-scrollbar-track {
        background: transparent !important;
    }
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"]::-webkit-scrollbar-thumb {
        background: #ccc !important;
        border-radius: 3px !important;
    }

    /* Each radio label = one "tab" */
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"] > label {
        background: transparent !important;
        border: none !important;
        border-bottom: 3px solid transparent !important;  /* Placeholder for active indicator */
        border-radius: 0px !important;
        padding: 12px 22px 10px 22px !important;
        margin: 0 !important;
        cursor: pointer !important;
        transition: color 0.15s ease, border-color 0.15s ease !important;
        font-size: 20px !important;
        font-weight: 500 !important;
        color: #555 !important;
        white-space: nowrap !important;         /* No text wrapping */
        flex-shrink: 0 !important;              /* Don't shrink tabs */
        position: relative !important;
    }

    /* Hover effect */
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"] > label:hover {
        color: #333 !important;
        background: rgba(0,0,0,0.02) !important;
    }

    /* ── Selected / Active tab ── */
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"] > label:has(input:checked) {
        color: #3c7cc5 !important;
        font-weight: 700 !important;
        border-bottom: 3px solid #3c7cc5 !important;   /* Blue underline */
        background: transparent !important;
    }

    /* ── Hide the radio circle ── */
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"] > label > div:first-child {
        display: none !important;
    }

    /* Remove extra left margin from text (since circle is hidden) */
    div[data-testid="stRadio"] > fieldset > div[role="radiogroup"] > label > div:last-child {
        margin-left: 0px !important;
        padding-left: 0px !important;
    }

    /* Hide the "Navigation" label above the radio */
    div[data-testid="stRadio"] > label[data-testid="stRadioLabel"],
    div[data-testid="stRadio"] label[aria-hidden="true"] {
        display: none !important;
    }
    </style>
""", unsafe_allow_html=True)


# =============================================================================
# LIGHTWEIGHT PAGE IMPORTS
# All page modules have lazy imports inside their render() functions,
# so importing the render function itself is near-instant.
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
    Uses st.radio styled as tabs for lazy loading:
    only the selected page's render() is called each run.
    """
    page_names = list(PAGE_CONFIG.keys())

    # ── Navigation: st.radio styled as tabs ──
    # st.radio tells us exactly which page is selected,
    # so we ONLY render that page → true lazy loading.
    selected = st.radio(
        "Navigation",
        page_names,
        index=0,
        horizontal=True,
        label_visibility="collapsed",
    )

    # ── Render only the selected page ──
    try:
        PAGE_CONFIG[selected]()
    except Exception as e:
        st.error(f"⚠️ Error loading page: '{selected}'")
        st.exception(e)

    # =========================================================================
    # POST-INITIALIZATION
    # Once the first page is rendered, clear the loading placeholder.
    # =========================================================================
    if not st.session_state.initialized:
        loading_placeholder.empty()
        st.session_state.initialized = True

if __name__ == "__main__":
    main()
