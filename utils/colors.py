import plotly.express as px
import streamlit as st

@st.cache_data(max_entries=1)

def get_categorical_color_map(categories):

    palette = px.colors.qualitative.Dark24

    return {
        c: palette[i % len(palette)]
        for i, c in enumerate(sorted(categories))
    }
