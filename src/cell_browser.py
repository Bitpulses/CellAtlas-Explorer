"""Cell Retrieval page module"""
import streamlit as st


def render():
    st.title("🧫 Cell Retrieval")

    with st.form("cell_retrieval_form"):
        ct = st.multiselect("Cell Type", ["AT1", "AT2"], default=["AT2"])
        submit = st.form_submit_button("Search")

    if submit:
        st.success("Found 1000 cells")
