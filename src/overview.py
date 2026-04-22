"""Home page module"""
import streamlit as st


def render():
    st.title("🔬 Data Overview",)
    st.divider()
    col1, col2,col3 = st.columns([1, 2,3])

    with col1:
        st.metric("Cells", "9.2M")
    with col2:
        st.metric("Cell Types", "60")
    with col3:
        st.metric("Datasets", "62")
    
    st.divider()
    st.info("## Overview")
    st.info("Interactive atlas of single-cell data")
