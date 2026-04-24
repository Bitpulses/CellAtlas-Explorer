"""Data Process Page"""

import streamlit as st
from utils.load_data import get_adata
import pandas as pd
import plotly.express as px
import scanpy as sc
import scanpy.external as sce

from data.data_config import dataconfig


# =========================
# Init
# =========================
def init():
    if "adata_proc" not in st.session_state:
        st.session_state.adata_proc = get_adata().copy()

    if "pipeline" not in st.session_state:
        st.session_state.pipeline = {
            "qc": False,
            "norm": False,
            "hvg": False,
            "scale": False,
            "pca": False,
            "harmony": False,
            "cluster": False,
            "umap": False
        }


# =========================
# UI Helper
# =========================
def step_button(label, key, enabled=True):
    c1, c2 = st.columns(2)

    with c1:
        run = st.button(label, use_container_width=True)

    with c2:
        if st.session_state.pipeline[key]:
            st.markdown("🟢 Done")
        else:
            st.markdown("⚪ Idle")

    return run


# =========================
# Main
# =========================
def render():

    st.markdown("## ⚙️ Data Processing Pipeline")

    init()

    #st.markdown("## 🧮 Data Process")
    st.markdown("### 🎻QC Violin Plot")
    
    adata = st.session_state.adata_proc 
    obs = adata.obs

    gene_col = "n_genes_by_counts"
    count_col = "total_counts"

    mt_col = None
    hb_col = None

    for col in obs.columns:
        if "mt" in col.lower():
            mt_col = col
        if "hb" in col.lower():
            hb_col = col

    # ===== Check donor =====
    if "donor" not in obs.columns:
        st.warning("No donor column found in adata.obs")
        return

    #  category（
    #sample_col = dataconfig['samples_column_name']
    sample_col  = dataconfig.get("samples_column_name", None)
    obs[sample_col] = obs[sample_col].astype("category")

    # ========= 4 colunm =========
    c1, c2, c3, c4 = st.columns(4)

    def plot_violin(col_name, title, log=False):
        fig = px.violin(
            obs,
            x=sample_col,   
            y=col_name,
            color=sample_col,  
            box=True,
            points=False
        )

        fig.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=30, b=60),
            title=title,
            showlegend=False
        )

        fig.update_xaxes(tickangle=-45)

        if log:
            fig.update_yaxes(type="log")

        return fig

    # ========= plotting =========
    #  Auto-adjust layout when there are many donors # TODO
    with c1:
        if gene_col in obs:
            st.plotly_chart(
                plot_violin(gene_col, "n_genes", log=True),
                use_container_width=True
            )

    with c2:
        if count_col in obs:
            st.plotly_chart(
                plot_violin(count_col, "total_counts", log=True),
                use_container_width=True
            )

    with c3:
        if mt_col:
            st.plotly_chart(
                plot_violin(mt_col, "pct_mt"),
                use_container_width=True
            )

    with c4:
        if hb_col:
            st.plotly_chart(
                plot_violin(hb_col, "pct_hb"),
                use_container_width=True
            )

    st.divider()

    st.markdown("## ⚙️ Data Processing Pipeline")

    st.markdown("### Current Status")
    c1, c2, c3 = st.columns(3)
    c1.metric("Cells", adata.n_obs)
    c2.metric("Genes", adata.n_vars)
    c3.metric("Has UMAP", "Yes" if "X_umap" in adata.obsm else "No")


    adata = st.session_state.adata_proc
    pipeline = st.session_state.pipeline

    # =========================
    # QC
    # =========================
    with st.expander("🔍 QC Filtering", expanded=True):

        g1, g2, g3, g4, g5, g6 = st.columns(6)
        min_genes = g1.number_input("Min n_genes_by_counts", 0,2000, 200,50)
        max_genes = g2.number_input("Max n_genes_by_counts", 3000, 10000, 6000,500)

        min_counts = g3.number_input("Min total_counts",0,50000,1000,100)
        max_counts = g4.number_input("Max total_counts",10000,100000,40000,500)

        max_mt = g5.number_input("Max pct_counts_mt", 0, 100, 10,1)
        max_hb = g6.number_input("Max pct_counts_hb", 0, 100, 10,1)

        run_qc = step_button("Apply QC Filtering", "qc", True)
        if run_qc:
            mask = (
                (adata.obs["n_genes_by_counts"] > min_genes) &
                (adata.obs["n_genes_by_counts"] < max_genes) &
                (adata.obs["total_counts"] > min_counts) &
                (adata.obs["total_counts"] < max_counts) &
                (adata.obs["pct_counts_mt"] < max_mt) &
                (adata.obs["pct_counts_hb"] < max_hb)
            )

            adata = adata[mask].copy()
            st.session_state.adata_proc = adata
            
            pipeline["qc"] = True            

            st.rerun() 

        if pipeline["qc"]:
            c1, c2 = st.columns(2)
            c1.metric("Cells", f"{adata.n_obs:,}")
            c2.metric("Genes", f"{adata.n_vars:,}")

    # =========================
    # Normalization
    # =========================
    with st.expander("⚙️ Normalization"):

        run = step_button("Run Normalization", "norm", pipeline["qc"])

        if run:
            sc.pp.normalize_total(adata, target_sum=1e4)
            sc.pp.log1p(adata)
            adata.layers['log1p_norm'] = adata.X.copy()

            st.session_state.adata_proc = adata

            pipeline["norm"] = True
            st.rerun() 

    # =========================
    # HVG
    # =========================
    with st.expander("🌟 HVG"):

        n_top_genes = st.slider("HVG number", 500, 5000, 2000)

        run = step_button("Run HVG", "hvg", pipeline["norm"])

        if run:
            sc.pp.highly_variable_genes(adata, n_top_genes=n_top_genes)
            pipeline["hvg"] = True

            st.rerun()

    # =========================
    # Scale
    # =========================
    with st.expander("📏 Scale"):

        max_value = st.number_input("Max scale value", value=10)

        run = step_button("Run Scale", "scale", pipeline["hvg"])

        if run:
            sc.pp.scale(adata, max_value=max_value)
            adata.layers['scaled'] = adata.X.copy()
            pipeline["scale"] = True
            st.rerun()

    # =========================
    # PCA
    # =========================
    # @st.cache_data
    # def run_pca(adata, n_pcs):
    #     sc.tl.pca(adata, n_comps=n_pcs)
    #     return adata

    with st.expander("📉 PCA"):

        n_pcs = st.slider("Number of PCs", 10, 100, 50)

        run = step_button("Run PCA", "pca", pipeline["scale"])

        if run:
            sc.tl.pca(adata, n_comps=n_pcs)
            pipeline["pca"] = True
            st.rerun()

    # =========================
    # Harmony
    # =========================
    with st.expander("🔗 Harmony"):

        batch_key = st.selectbox("Batch key", adata.obs.columns)

        run = step_button("Run Harmony", "harmony", pipeline["pca"])

        if run:
            if "X_pca_harmony" in adata.obsm:
                del adata.obsm["X_pca_harmony"]

            sce.pp.harmony_integrate(
                adata,
                key=batch_key,
                basis="X_pca",
                adjusted_basis="X_pca_harmony"
            )

            pipeline["harmony"] = True

            st.rerun()

    # =========================
    # Clustering
    # =========================
    with st.expander("🧬 Clustering"):

        n_neighbors = st.slider("Neighbors", 5, 50, 15)
        resolution = st.slider("Resolution", 0.1, 2.0, 1.0)

        run = step_button("Run Clustering", "cluster", pipeline["pca"])

        if run:
            sc.pp.neighbors(adata, n_neighbors=n_neighbors)
            sc.tl.leiden(adata, resolution=resolution)
            pipeline["cluster"] = True

            st.rerun()

    # =========================
    # UMAP
    # =========================
    with st.expander("🗺 UMAP"):

        run = step_button("Run UMAP", "umap", pipeline["cluster"])

        if run:
            sc.tl.umap(adata)
            pipeline["umap"] = True

            st.rerun()

    # =========================
    # Visualization
    # =========================
    st.divider()
    st.subheader("📈 UMAP Visualization")

    group_col = "clusters"
    if "X_umap" in adata.obsm:
        df = pd.DataFrame(
            adata.obsm["X_umap"],
            columns=["UMAP1", "UMAP2"]
            )
        df[group_col] = adata.obs[group_col].values

        df_plot = df.sample(min(10000, len(df)))

        fig = px.scatter(
            df_plot,
            x="UMAP1",
            y="UMAP2",
            color=group_col,
            render_mode="webgl"
        )
        fig.update_traces(
            marker=dict(
                size=4,# point size
            )
        )
        
        fig.update_layout(
            height=500,
            width=600,
            legend=dict(
                x=1.02,      # right
                y=1,
                xanchor="left",
                yanchor="top",
                itemsizing="constant"
            ),
            margin=dict(r=150),  # space of  legend
            xaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                title=None,
            ),
            yaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                title=None,
            )
        )
        st.plotly_chart(
            fig,
            use_container_width=False,
                config={
                        "displaylogo": False,
                    "modeBarButtonsToRemove": ["lasso2d", "select2d"],
                    "toImageButtonOptions": {
                        "format": "svg",
                        "filename": "umap_plot",
                        "height": 500,
                        "width": 600,
                        "scale": 2
                    }
                }
        )
    else:
        st.warning("No UMAP found")