import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import math
from utils.load_data import get_adata


def render():
    st.markdown("## 🧫 Gene Analysis Dashboard")

    # =========================
    # 1. Load Data
    # =========================
    adata = st.session_state.get("adata_proc", get_adata())
    all_genes = adata.var_names.tolist()

    # ===== gene select =====
    global_genes = st.multiselect("🧬 Features", all_genes, default=all_genes[:10])

    if not global_genes:
        st.info("👋 Please select at least one gene")
        return

    # =========================
    # 2. UMAP FeaturePlot
    # =========================
    st.divider()
    st.subheader("📍Embedding FeaturePlot")

    if "X_umap" not in adata.obsm:
        st.warning("No UMAP found. Please run UMAP first.")
    else:
        c1, c2, c3, c4 = st.columns([1.5, 1, 1, 1.5])

        with c1:
            n_cols = st.number_input("Number of Columns", min_value=1, max_value=5, value=3)
        with c2:
            dot_size = st.slider("Scatter Point Size", 1, 10, 2)
        with c3:
            use_raw = st.checkbox("Use Raw Count", value=False)
        with c4:
            colorscale = st.selectbox("Colormap", ["Viridis", "Magma", "Plasma", "Turbo", "RdBu_r"])

        n_genes = len(global_genes)
        n_rows = math.ceil(n_genes / n_cols)

        coords = pd.DataFrame(adata.obsm['X_umap'], columns=['UMAP1', 'UMAP2'])

        fig_umap = make_subplots(
            rows=n_rows, cols=n_cols,
            subplot_titles=global_genes,
            horizontal_spacing=0.12,
            vertical_spacing=0.12
        )

        for i, gene in enumerate(global_genes):
            row = (i // n_cols) + 1
            col = (i % n_cols) + 1

            # ===== expression =====
            X = adata.raw[:, gene].X if use_raw and adata.raw is not None else adata[:, gene].X
            exp = X.toarray().flatten() if hasattr(X, "toarray") else X.flatten()

            fig_umap.add_trace(
                go.Scattergl(
                    x=coords['UMAP1'],
                    y=coords['UMAP2'],
                    mode='markers',
                    marker=dict(
                        size=dot_size,
                        color=exp,
                        colorscale=colorscale,
                        showscale=True,
                        colorbar=dict(
                            thickness=8,
                            len=0.7 / n_rows
                        )
                    ),
                    name=gene,
                    hovertemplate=f"<b>{gene}</b>: %{{marker.color:.2f}}<extra></extra>"
                ),
                row=row, col=col
            )

        fig_umap.update_layout(
            height=350 * n_rows,
            showlegend=False,
            template="simple_white"
        )

        fig_umap.update_xaxes(showticklabels=False)
        fig_umap.update_yaxes(showticklabels=False)

        st.plotly_chart(fig_umap, use_container_width=True)

    # =========================
    # 3. Violin & Bubble
    # =========================
    st.divider()
    st.subheader("🎻 (Violin & Bubble)")

    v1, v2, v3 = st.columns(3)

    with v1:
        group_col = st.selectbox("Select Group (obs)", adata.obs.columns)

    with v2:
        v_type = st.radio("Plot Type", ["Violin Plot", "Bubble Plot (DotPlot)"], horizontal=True)

    with v3:
        v_color = st.selectbox("Color Palette", ["Set2", "Pastel", "Spectral"])

    # ===== palette fix =====
    palette_map = {
        "Set2": px.colors.qualitative.Set2,
        "Pastel": px.colors.qualitative.Pastel,
        "Spectral": px.colors.diverging.Spectral
    }
    colors = palette_map[v_color]

    # ===== expression matrix =====
    X = adata[:, global_genes].X
    exp_matrix = X.toarray() if hasattr(X, "toarray") else X

    df_long = pd.DataFrame(exp_matrix, columns=global_genes)
    df_long['Group'] = adata.obs[group_col].values

    df_melt = df_long.melt(
        id_vars='Group',
        var_name='Gene',
        value_name='Expression'
    )

    # ===== color overflow fix =====
    if df_melt["Group"].nunique() > len(colors):
        colors = px.colors.qualitative.Dark24

    if v_type == "Violin Plot":
        fig_v = px.violin(
            df_melt,
            x="Gene",
            y="Expression",
            color="Group",
            box=True,
            points=None,
            color_discrete_sequence=colors
        )
        st.plotly_chart(fig_v, use_container_width=True)

    else:
        bubble_df = df_melt.groupby(['Group', 'Gene']).agg(
            Avg_Exp=('Expression', 'mean'),
            Pct_Exp=('Expression', lambda x: (x > 0).mean() * 100)
        ).reset_index()

        fig_b = px.scatter(
            bubble_df,
            x="Gene",
            y="Group",
            size="Pct_Exp",
            color="Avg_Exp",
            color_continuous_scale="Reds",
            size_max=20
        )

        st.plotly_chart(fig_b, use_container_width=True)

    # =========================
    # 4. Heatmap
    # =========================
    st.divider()
    st.subheader("🔥 Heatmap")

    h1, h2 = st.columns([2, 4])

    with h1:
        do_scale = st.checkbox("Z-Score (Gene-wise)", value=True)

    heat_df = df_long.groupby('Group').mean()

    if do_scale:
        heat_df = (heat_df - heat_df.mean()) / heat_df.std()

    fig_h = px.imshow(
        heat_df.T,
        aspect="auto",
        color_continuous_scale='RdBu_r',
        labels=dict(x="Group", y="Gene", color="Expression")
    )

    st.plotly_chart(fig_h, use_container_width=True)