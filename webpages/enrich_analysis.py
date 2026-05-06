"""Spatial page module"""
import streamlit as st
import pandas as pd
import numpy as np


def render():
    st.title("🧪  Function Enrichment")
    df = st.session_state["deg_results"]
    st.dataframe(df)
