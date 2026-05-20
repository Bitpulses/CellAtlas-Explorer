import streamlit as st

st.markdown("""
<style>
.stTabs [data-baseweb="tab-border"] {
    height: 5px;
}

.stTabs [data-baseweb="tab-highlight"] {
    height: 4px !important;
}

</style>
""", unsafe_allow_html=True)


tab1, tab2, tab3 = st.tabs(["📊 Data", "📈 Table", "⚙️ Setting"])

with tab1:
    st.write("Data")
with tab2:
    st.write("Table")
with tab3:
    st.write("Setting")


# import streamlit as st

# st.markdown("""
# <style>
# /* === Hide all native tab border and highlight elements === */
# .stTabs [data-baseweb="tab-border"],
# .stTabs [data-baseweb="tab-highlight"],
# .stTabs [data-baseweb="tab-highlight"] > div {
#     display: none !important;
# }

# /* === Gray baseline: full-width line under tab row === */
# .stTabs [data-baseweb="tab-list"] {
#     position: relative !important;
# }

# .stTabs [data-baseweb="tab-list"]::after {
#     content: "" !important;
#     position: absolute !important;
#     bottom: 0 !important;
#     left: 0 !important;
#     right: 0 !important;
#     height: 3px !important;
#     background: #d9d9d9 !important;
# }

# /* === Blue indicator: under active tab only, overlaps gray baseline === */
# .stTabs button[data-baseweb="tab"][aria-selected="true"] {
#     position: relative !important;
# }

# .stTabs button[data-baseweb="tab"][aria-selected="true"]::after {
#     content: "" !important;
#     position: absolute !important;
#     bottom: -3px !important;
#     left: 0 !important;
#     right: 0 !important;
#     height: 5px !important;
#     background: #80b4f0 !important;
#     z-index: 1 !important;
# }
# </style>
# """, unsafe_allow_html=True)

# tab1, tab2, tab3 = st.tabs(["📊 Data", "📈 Table", "⚙️ Setting"])

# with tab1:
#     st.write("Data")
# with tab2:
#     st.write("Table")
# with tab3:
#     st.write("Setting")
