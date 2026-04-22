"""Data Browser page module"""
import streamlit as st
import pandas as pd
import numpy as np


def render():
    st.title("🔬 Data Process")

    col1, col2, col3 = st.columns(3)
    with col1:
        dataset = st.selectbox("Dataset", ["All", "Healthy", "Cancer"])
    with col2:
        cell_type = st.selectbox("Cell Type", ["All", "AT1", "AT2"])
    with col3:
        gene = st.text_input("Gene")

    df = pd.DataFrame({
        "Cell": [f"C{i}" for i in range(100)],
        "Type": np.random.choice(["AT1", "AT2"], 100),
        "UMAP1": np.random.randn(100),
        "UMAP2": np.random.randn(100),
    })

    st.dataframe(df, use_container_width=True)
    st.scatter_chart(df, x="UMAP1", y="UMAP2", color="Type")
