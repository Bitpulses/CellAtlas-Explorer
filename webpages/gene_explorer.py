"""Gene Retrieval page module"""
import streamlit as st
import pandas as pd
import numpy as np


def render():
    st.title("🧬 Gene Retrieval")

    gene = st.text_input("Gene", "ACE2")

    if gene:
        df = pd.DataFrame(np.random.rand(5, 5),
                          columns=["AT1", "AT2", "T", "B", "Macro"])
        st.bar_chart(df)
