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

    adata = st.session_state.get("adata_proc", get_adata())

    if adata.n_obs == 0:
        st.warning("No cells available.")
        return

    # =========================
    # Parameters
    # =========================
    st.subheader("⚙️ Options")
    c1, c2 = st.columns([1, 5])

    with c1:
        groupby = st.selectbox("Group by", adata.obs.columns)
        method = st.selectbox("Method", ["wilcoxon", "t-test", "logreg"])
        mode = st.radio("Comparison mode", ["Group vs Rest", "Group vs Group"], horizontal=True)

        groups = adata.obs[groupby].astype(str).unique().tolist()
        group1 = st.selectbox("Target group", ['All'] + groups, index = 1)

        if group1 == "All":
            group1 = "all"

        if mode == "Group vs Rest":
            group2 = "rest"
        else:
            remaining_groups = [g for g in groups if g != group1]
            group2 = st.selectbox("Reference group", remaining_groups, index=0)

        # Run Button
        run_clicked = st.button("🚀 Run DEG")

        # =========================
        # Run DEG Logic
        # =========================
        if run_clicked:
            with st.spinner("Running differential expression..."):
                # 如果选择 Group vs Rest，Scanpy 要求的 reference 是字符串 'rest'
                sc.tl.rank_genes_groups(
                    adata,
                    groupby=groupby,
                    groups=[group1],
                    reference=group2,
                    method=method,
                    use_raw=False,
                    n_genes=adata.n_vars
                )
                st.session_state["deg_done"] = True
                st.session_state["deg_params"] = (group1, group2)
            st.success(f"✅ DEG for '{group1}' vs '{group2}' completed!")

    # =========================
    # Show Results (C2 column)
    # =========================
    with c2:
        # 💡 核心修复：确保后续所有逻辑都在此 if 块内，以安全访问 df
        if st.session_state.get("deg_done", False):
            st.markdown("### 📊 DEG Results")

            group1, group2 = st.session_state["deg_params"]
            
            # 检查 uns 中是否存在结果，防止 session_state 与数据不同步
            if "rank_genes_groups" not in adata.uns:
                st.error("DEG data not found in object. Please run again.")
                return

            result = adata.uns["rank_genes_groups"]

            # 构建 DataFrame
            df = pd.DataFrame({
                "gene": result["names"][group1],
                "logFC": result["logfoldchanges"][group1],
                "pval": result["pvals"][group1],
                "pval_adj": result["pvals_adj"][group1],
                "score": result["scores"][group1]
            })
            df["comparison"] = f"{group1} vs {group2}"

            f1, f2 = st.columns(2)
            with f1:
                pval_cutoff = st.slider("Adj p-value <", 0.0, 0.1, 0.05, step=0.001, format="%.3f")
                logfc_cutoff = st.slider("logFC >", 0.0, 5.0, 0.25, step=0.1)

                df_filtered = df[
                    (df["pval_adj"] < pval_cutoff) &
                    (abs(df["logFC"]) > logfc_cutoff)
                ]

                st.dataframe(
                    df_filtered,
                    use_container_width=True,
                    column_config={
                        "pval": st.column_config.NumberColumn(format="%.2e"),
                        "pval_adj": st.column_config.NumberColumn(format="%.2e")
                    }
                )
            with f2:
                # --- Volcano Plot ---
                st.markdown("#### 🌋 Volcano Plot")
                df["-log10(pval_adj)"] = -np.log10(df["pval_adj"] + 1e-300)
                
                fig_vol = px.scatter(
                    df, x="logFC", y="-log10(pval_adj)",
                    hover_name="gene", color="pval_adj",
                    color_continuous_scale="Viridis_r", opacity=0.6
                )
                fig_vol.add_vline(x=logfc_cutoff, line_dash="dash", line_color="red")
                fig_vol.add_vline(x=-logfc_cutoff, line_dash="dash", line_color="red")
                fig_vol.add_hline(y=-np.log10(pval_cutoff), line_dash="dash", line_color="blue")
                st.plotly_chart(fig_vol, use_container_width=True)

            # --- DotPlot ---
            st.divider()
            st.markdown("### 🔵 DotPlot")
            sort_mode = st.selectbox("Ranking method", ["score", "logFC", "pval_adj"])
            
            if sort_mode == "score":
                df_sorted = df.sort_values("score", ascending=False)
            elif sort_mode == "logFC":
                df_sorted = df.sort_values("logFC", ascending=False)
            else:
                df_sorted = df.sort_values("pval_adj", ascending=True)

            top_n = st.slider("Top genes", 5, 100, 20)
            genes_plot = df_sorted["gene"].head(top_n).tolist()

            if genes_plot:
                from plotting.plotly_dotplot import plotly_dotplot
                fig_dp = plotly_dotplot(adata, genes_plot, groupby, scale=True)
                st.plotly_chart(fig_dp, use_container_width=True)

            # --- Heatmap ---
            st.divider()
            st.markdown("### 🔥 Heatmap")
            if st.checkbox("Show Heatmap"):
                heatmap_genes = genes_plot[:30] # 进一步限制避免卡顿
                sc.pl.heatmap(
                    adata, var_names=heatmap_genes, groupby=groupby,
                    show=False, figsize=(8, 6), cmap='viridis'
                )
                st.pyplot(plt.gcf())
                plt.close() # 必须关闭以防内存泄漏
        else:
            st.info("💡 Please configure options on the left and click 'Run DEG' to see results.")