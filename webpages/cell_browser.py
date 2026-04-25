"""Cell Analysis page module"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.load_data import get_adata
from config.data_config import dataconfig
from utils.render_plotly import render_plotly


def render():

    st.markdown("## 🧫 Cell Analysis")

    # =========================
    # Load data
    # =========================
    adata = st.session_state.get("adata_proc", get_adata())
    obs = adata.obs.copy()

    # =========================
    # Auto detect columns
    # =========================
    celltype_col = dataconfig.get("celltype_column_name", None)
    if celltype_col is None:
        st.error("No celltype/cluster column found in adata.obs")
        return

    group_col = dataconfig.get("group_column_name", None)
    if group_col is None:
        st.error("No group column found in adata.obs")
        return


   

    st.divider()

    col1, col2 = st.columns([1, 1]) 
    with col1:
        # =========================
        # 1️⃣ Celltype Bar Plot
        # =========================
        st.subheader("📊 Cell Distribution")

         # Allow user override
        sub_col1, sub_col2 = st.columns(2)
        with sub_col1:
            celltype_col = st.selectbox("Celltype column", obs.columns, index=obs.columns.get_loc(celltype_col))
        with sub_col2:
            group_col = st.selectbox("Group column", obs.columns, index=obs.columns.get_loc(group_col) if group_col else 0)

        # Convert to string (avoid plotly category bug)
        obs[celltype_col] = obs[celltype_col].astype(str)
        obs[group_col] = obs[group_col].astype(str)


        cell_counts = obs[celltype_col].value_counts().reset_index()
        cell_counts.columns = ["celltype", "count"]

        fig_bar = px.bar(cell_counts, x="celltype", y="count", color="celltype")

        fig_bar.update_traces(marker=dict(line=dict(color="black", width=1)), textposition="outside")

        fig_bar.update_layout(height=600,xaxis_tickangle=-45, xaxis_title_font=dict(size=16),yaxis_title_font=dict(size=16),
                          legend_title_font=dict(size=16),font=dict(family="Arial", size=16))

        fig_bar.update_xaxes(tickangle=-45)

        render_plotly(fig_bar, filename="celltype_bar_plot", use_container_width=True)

    with col2:
        # =========================
        # 2️⃣ Group × Celltype Composition
        # =========================
        st.subheader("📊 Group Composition")

        comp_df = (
            obs.groupby([group_col, celltype_col])
            .size()
            .reset_index(name="count")
        )

        # Normalize to proportion
        comp_df["fraction"] = comp_df.groupby(group_col)["count"].transform(lambda x: x / x.sum())

        mode = st.radio("Mode", ["Count", "Fraction"], horizontal=True)

        y_val = "count" if mode == "Count" else "fraction"

        fig_stack = px.bar(
            comp_df,
            x=group_col,
            y=y_val,
            color=celltype_col,
            #color_discrete_sequence=px.colors.qualitative.Dark24
        )

        fig_stack.update_traces(marker=dict(line=dict(color="black", width=1)), textposition="outside")

        fig_stack.update_layout(height=600,xaxis_tickangle=-45, xaxis_title_font=dict(size=16),yaxis_title_font=dict(size=16),
                          legend_title_font=dict(size=16),font=dict(family="Arial", size=16))

        fig_stack.update_xaxes(tickangle=-45)

        render_plotly(fig_stack, filename="celltype_bar_plot", use_container_width=True)

        st.divider()

    # =========================
    # 3️⃣ Sankey Plot
    # =========================
    st.subheader("🔗 Group → Celltype Sankey")

    sankey_df = comp_df.copy()

    # Create nodes
    groups = list(sankey_df[group_col].unique())
    celltypes = list(sankey_df[celltype_col].unique())

    labels = groups + celltypes

    # Mapping
    group_map = {g: i for i, g in enumerate(groups)}
    celltype_map = {c: i + len(groups) for i, c in enumerate(celltypes)}

    # Links
    source = sankey_df[group_col].map(group_map)
    target = sankey_df[celltype_col].map(celltype_map)
    value = sankey_df["count"]

    fig_sankey = go.Figure(
        data=[
            go.Sankey(
                arrangement="snap", 
                node=dict(
                    pad=15,
                    thickness=25,
                    line=dict(color="black", width=1),
                    label=labels,
                ),
                link=dict(
                    source=source,
                    target=target,
                    value=value
                )
            )
        ]
    )

    fig_sankey.update_layout(height=600,width = 500)

    st.plotly_chart(fig_sankey, use_container_width=True)

    st.divider()
