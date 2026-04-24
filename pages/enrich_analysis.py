"""Spatial page module"""
import streamlit as st
import pandas as pd
import numpy as np


def render():
    st.title("🧪  Function Enrichment")

    df = pd.DataFrame({
        "x": np.random.rand(300),
        "y": np.random.rand(300),
        "type": np.random.choice(["A", "B"], 300)
    })

    st.scatter_chart(df, x="x", y="y", color="type")
