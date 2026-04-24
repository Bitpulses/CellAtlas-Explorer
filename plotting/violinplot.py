import streamlit as st
import plotly.express as px

def plot_qc_violin(obs, sample_col, col_name, title, is_log):
    fig = px.violin(obs, x=sample_col, y=col_name, color=sample_col, box=True, points=False)
    fig.update_layout(
        height=300,
        title=dict(text=title, x=0.5),
        showlegend=False,
        margin=dict(t=30, b=30, l=10, r=10)
    )
    fig.update_xaxes(tickangle=-45)
    if is_log:
        fig.update_yaxes(type="log")
    return fig

