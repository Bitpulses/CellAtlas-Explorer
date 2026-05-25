import plotly.express as px
import streamlit as st

@st.cache_data(max_entries=None)
def get_categorical_color_map(categories):

    palette = px.colors.qualitative.Dark24 + px.colors.qualitative.Light24 + px.colors.qualitative.Alphabet

    return {
        c: palette[i % len(palette)]
        for i, c in enumerate(sorted(categories))
    }