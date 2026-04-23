"""Cell Analysis page module"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.load_data import get_adata


def render():

    st.title("🧫 Cell Analysis")

    # =========================
    # Load data
    # =========================
    adata = st.session_state.get("adata_proc", get_adata())
    obs = adata.obs.copy()

    # =========================
    # Auto detect columns
    # =========================
    celltype_col = None
    for col in ["celltype", "cell_type", "cluster", "clusters", "annotation"]:
        if col in obs.columns:
            celltype_col = col
            break

    group_col = None
    for col in ["group", "donor", "sample", "batch"]:
        if col in obs.columns:
            group_col = col
            break

    if celltype_col is None:
        st.error("No celltype/cluster column found in adata.obs")
        return

    # Allow user override
    col1, col2 = st.columns(2)
    with col1:
        celltype_col = st.selectbox("Celltype column", obs.columns, index=obs.columns.get_loc(celltype_col))
    with col2:
        group_col = st.selectbox("Group column", obs.columns, index=obs.columns.get_loc(group_col) if group_col else 0)

    # Convert to string (avoid plotly category bug)
    obs[celltype_col] = obs[celltype_col].astype(str)
    obs[group_col] = obs[group_col].astype(str)

    st.divider()

    # =========================
    # 1️⃣ Celltype Bar Plot
    # =========================
    st.subheader("📊 Cell Type Distribution")

    cell_counts = obs[celltype_col].value_counts().reset_index()
    cell_counts.columns = ["celltype", "count"]

    fig_bar = px.bar(
        cell_counts,
        x="celltype",
        y="count",
        color="celltype",
        color_discrete_sequence=px.colors.qualitative.Set3
    )

    fig_bar.update_layout(
        height=400,
        showlegend=False
    )

    fig_bar.update_xaxes(tickangle=-45)

    st.plotly_chart(fig_bar, use_container_width=True)

    st.divider()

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
        color_discrete_sequence=px.colors.qualitative.Dark24
    )

    fig_stack.update_layout(
        height=450,
        barmode="stack"
    )

    st.plotly_chart(fig_stack, use_container_width=True)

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
                node=dict(
                    pad=15,
                    thickness=20,
                    line=dict(color="black", width=0.5),
                    label=labels
                ),
                link=dict(
                    source=source,
                    target=target,
                    value=value
                )
            )
        ]
    )

    fig_sankey.update_layout(height=500)

    st.plotly_chart(fig_sankey, use_container_width=True)

    st.divider()

    # =========================
    # Cell Composition Plot
    # =========================
    st.divider()
    st.subheader("📊 Cell Composition (Percentage)")

    # ===== Check data =====
    if obs.shape[0] == 0:
        st.warning("No cells available.")
    else:
        # ===== Column =====
        c1, c2 = st.columns(2)

        default_group = "donor" if "donor" in obs.columns else obs.columns[0]

        group_col = c1.selectbox(
            "Group (x-axis)",
            obs.columns,
            index=obs.columns.get_loc(default_group)
        )

        celltype_col = c2.selectbox(
            "Cell type",
            obs.columns
        )

        # ===== category =====
        obs[group_col] = obs[group_col].astype("category")
        obs[celltype_col] = obs[celltype_col].astype("category")

        # ===== get count =====
        df = (
            obs
            .groupby([group_col, celltype_col])
            .size()
            .reset_index(name="count")
        )
        df = (
            df
            .groupby([group_col, celltype_col])
            ["count"]
            .sum()
            .reset_index()
        )

        # ===== percent =====
        df["percent"] = df.groupby(group_col)["count"].transform(
            lambda x: x / x.sum()
        )

        fig = px.bar(
            df,
            x=group_col,
            y="percent",
            color=celltype_col,
        )

        fig.update_layout(
            barmode="stack",
            height=520,
            xaxis_title=group_col,
            yaxis_title="Fraction",
            yaxis=dict(tickformat=".0%"),
            legend_title="Cell type",
            margin=dict(l=20, r=20, t=40, b=80),
        )

        fig.update_xaxes(tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)