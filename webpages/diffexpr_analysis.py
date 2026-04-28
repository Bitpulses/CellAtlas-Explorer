"""Differential Expression Page"""

import streamlit as st
import pandas as pd
import numpy as np
import scanpy as sc
import matplotlib.pyplot as plt
import plotly.express as px
from utils.load_data import get_adata


def render():

    st.title("🧬 Differential Expression")
    st.caption("Flexible DEG analysis powered by Scanpy")

    # =========================
    # Load data
    # =========================
    adata = st.session_state.get("adata_proc", get_adata())

    if adata.n_obs == 0:
        st.warning("No cells available.")
        return

    # =========================
    # Parameters
    # =========================
    st.subheader("⚙️ Parameters")

    c1, c2, c3 = st.columns(3)

    with c1:
        groupby = st.selectbox("Group by", adata.obs.columns)

    with c2:
        method = st.selectbox(
            "Method",
            ["wilcoxon", "t-test", "logreg"]
        )

    with c3:
        use_raw = st.checkbox("Use raw", value=False)

    # =========================
    # Comparison setup
    # =========================
    st.markdown("### 🔬 Comparison Setup")

    mode = st.radio(
        "Comparison mode",
        ["Group vs Rest", "Group vs Group"],
        horizontal=True
    )

    groups = adata.obs[groupby].astype(str).unique().tolist()

    c4, c5 = st.columns(2)

    with c4:
        group1 = st.selectbox("Target group", groups)

    if mode == "Group vs Rest":
        group2 = "rest"
    else:
        with c5:
            group2 = st.selectbox(
                "Reference group",
                groups,
                index=1 if len(groups) > 1 else 0
            )

    st.divider()

    # =========================
    # Run DEG
    # =========================
    if st.button("🚀 Run DEG"):

        with st.spinner("Running differential expression..."):

            sc.tl.rank_genes_groups(
                adata,
                groupby=groupby,
                groups=[group1],
                reference=group2,
                method=method,
                use_raw=use_raw,
                n_genes=adata.n_vars
            )

            st.session_state["deg_done"] = True
            st.session_state["deg_params"] = (group1, group2)
            st.success("DEG completed!")

    # =========================
    # Show Results
    # =========================
    if st.session_state.get("deg_done", False):

        st.subheader("📊 Results")

        group1, group2 = st.session_state["deg_params"]
        result = adata.uns["rank_genes_groups"]

        df = pd.DataFrame({
            "gene": result["names"][group1],
            "logFC": result["logfoldchanges"][group1],
            "pval": result["pvals"][group1],
            "pval_adj": result["pvals_adj"][group1],
            "score": result["scores"][group1]
        })

        df["comparison"] = f"{group1} vs {group2}"

        # =========================
        # Filters
        # =========================
        st.markdown("### 🔍 Filters")

        f1, f2 = st.columns(2)

        with f1:
            pval_cutoff = st.slider("Adj p-value <", 0.0, 0.1, 0.05)

        with f2:
            logfc_cutoff = st.slider("logFC >", 0.0, 5.0, 0.25)

        df_filtered = df[
            (df["pval_adj"] < pval_cutoff) &
            (abs(df["logFC"]) > logfc_cutoff)
        ]

        # =========================
        # Table
        # =========================
        st.markdown("### 📋 DEG Table")

        st.dataframe(
            df_filtered,
            use_container_width=True,
            column_config={
                "pval": st.column_config.NumberColumn(format="%.2e"),
                "pval_adj": st.column_config.NumberColumn(format="%.2e")
            }
        )

        # download
        csv = df_filtered.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download CSV", csv, "deg_results.csv")

        # =========================
        # Volcano Plot
        # =========================
        st.markdown("### 🌋 Volcano Plot")

        df["-log10(pval_adj)"] = -np.log10(df["pval_adj"] + 1e-300)

        fig_vol = px.scatter(
            df,
            x="logFC",
            y="-log10(pval_adj)",
            hover_name="gene",
            opacity=0.6
        )

        fig_vol.add_vline(x=logfc_cutoff, line_dash="dash")
        fig_vol.add_vline(x=-logfc_cutoff, line_dash="dash")
        fig_vol.add_hline(y=-np.log10(pval_cutoff), line_dash="dash")

        st.plotly_chart(fig_vol, use_container_width=True)

        # =========================
        # DotPlot (Top N genes)
        # =========================
        st.markdown("### 🔵 DotPlot")

        c_dp1, c_dp2 = st.columns(2)

        with c_dp2:
            sort_mode = st.selectbox(
                "Ranking method",
                ["score", "logFC", "pval_adj"]
            )

        # ===== gene ranking =====
        if sort_mode == "score":
            df_sorted = df.sort_values("score", ascending=False)
        elif sort_mode == "logFC":
            df_sorted = df.sort_values("logFC", ascending=False)
        else:
            df_sorted = df.sort_values("pval_adj", ascending=True)

        top_n = st.slider("Top genes", 10, 200, 100)

        genes_plot = df_sorted["gene"].head(top_n).tolist()
        

        if len(genes_plot) > 0:
            from plotting.plotly_dotplot import plotly_dotplot

            df_sorted = df.sort_values("score", ascending=False)
            genes_plot = df_sorted["gene"].head(top_n).tolist()

            fig = plotly_dotplot(
                adata,
                genes_plot,
                groupby,
                scale=True
            )

            st.plotly_chart(fig, use_container_width=True)

        # =========================
        # Heatmap (safe version)
        # =========================
        st.markdown("### 🔥 Heatmap")

        if st.checkbox("Show Heatmap"):

            # limit genes to avoid crash
            heatmap_genes = genes_plot[:50]

            sc.pl.heatmap(
                adata,
                var_names=heatmap_genes,
                groupby=groupby,
                show=False,
                figsize=(6, 8)
            )

            st.pyplot(plt.gcf())
            plt.close()