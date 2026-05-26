"""Data Process Page"""

import streamlit as st

# =========================
# Init
# =========================
def init():
    from utils.load_data import get_adata

    if "adata_proc" not in st.session_state:
        st.session_state.adata_proc = get_adata().copy()

    if "pipeline" not in st.session_state:
        st.session_state.pipeline = {
            "qc": False,
            "subset": False,
            "undo_subset": False,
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

@st.fragment
def render():
    import pandas as pd
    import plotly.express as px
    import scanpy as sc
    import scanpy.external as sce

    from utils.render_plotly import render_plotly
    #from config.data_config import dataconfig
    from config.loader import get_config
    dataconfig = get_config()


    st.markdown("## ⚙️ Data Processing Pipeline")

    init()

    adata = st.session_state.adata_proc 

    st.divider()

    st.markdown("### Current Status")
    c1, c2, c3 = st.columns(3)
    c1.metric("Cells", adata.n_obs)
    c2.metric("Genes", adata.n_vars)
    c3.metric("Has UMAP", "Yes" if "X_umap" in adata.obsm else "No")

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
            with st.spinner("⏳ Running..."):
                mask = (
                    (adata.obs["n_genes_by_counts"] > min_genes) &
                    (adata.obs["n_genes_by_counts"] < max_genes) &
                    (adata.obs["total_counts"] > min_counts) &
                    (adata.obs["total_counts"] < max_counts) &
                    (adata.obs["pct_counts_mt"] < max_mt) &
                    (adata.obs["pct_counts_hb"] < max_hb)
                )

                adata = adata[mask]
                
                pipeline["qc"] = True            

                st.rerun() 

        if pipeline["qc"]:
            c1, c2 = st.columns(2)
            c1.metric("Cells", f"{adata.n_obs:,}")
            c2.metric("Genes", f"{adata.n_vars:,}")
    # =========================
    # Subset of celltype
    # =========================
    with st.expander("🧩 Subset of Column",expanded=True):

        g1, g2, g3, g4, g5, g6 = st.columns(6)
        with g1:
            subset_by = st.selectbox(
                "Subset By:",
                adata.obs.select_dtypes(include=['category','object']).columns,
                key="g1_col_1")

        with g2:
            subset_of = st.selectbox(
                "Subset Of:",
                adata.obs[subset_by].unique(),
                key="g1_col_2")

        run = step_button("Run Subset", "subset", pipeline["subset"])

        if run:
            st.session_state.adata_proc = adata[adata.obs[subset_by] == subset_of].copy()

            pipeline["subset"] = True
            st.rerun() 
        run_undo = step_button("Run Undo Subset","undo_subset",pipeline["undo_subset"])

        if run_undo:
             from utils.load_data import get_adata
             st.session_state.adata_proc = get_adata().copy()

             pipeline["undo_subset"] = True
             st.rerun() 
    
    # =========================
    # Normalization
    # =========================
    with st.expander("⚙️ Normalization"):

        run = step_button("Run Normalization", "norm", pipeline["norm"])

        if run:
            with st.spinner("⏳ Running..."):
                sc.pp.normalize_total(adata, target_sum=1e4)
                sc.pp.log1p(adata)
                #adata.layers['log1p_norm'] = adata.X.copy()

                #st.session_state.adata_proc = adata

                pipeline["norm"] = True
                st.rerun() 

    # =========================
    # HVG
    # =========================
    with st.expander("🌟 HVG"):

        n_top_genes = st.slider("HVG number", 500, 5000, 2000)

        run = step_button("Run HVG", "hvg", pipeline["hvg"])

        if run:
            with st.spinner("⏳ Running..."):
                sc.pp.highly_variable_genes(adata, n_top_genes=n_top_genes)
                pipeline["hvg"] = True

                st.rerun()

    # =========================
    # Scale
    # =========================
    with st.expander("📏 Scale"):

        max_value = st.number_input("Max scale value", value=10)

        run = step_button("Run Scale", "scale", pipeline["scale"])

        if run:
            with st.spinner("⏳ Running..."):
                sc.pp.scale(adata, max_value=max_value)
                #adata.layers['scaled'] = adata.X.copy()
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

        run = step_button("Run PCA", "pca", pipeline["pca"])

        if run:
            with st.spinner("⏳ Running..."):
                sc.tl.pca(adata, n_comps=n_pcs)
                pipeline["pca"] = True
                st.rerun()

    # =========================
    # Harmony
    # =========================
    with st.expander("🔗 Harmony"):

        batch_key = st.selectbox("Batch key", adata.obs.columns)

        run = step_button("Run Harmony", "harmony", pipeline["harmony"])

        if run:
            with st.spinner("⏳ Running..."):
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

        run = step_button("Run Clustering", "cluster", pipeline["cluster"])

        if run:
            with st.spinner("⏳ Running..."):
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
            with st.spinner("⏳ Running..."):
                sc.tl.umap(adata)
                pipeline["umap"] = True

                st.rerun()

    # =========================
    # Visualization
    # =========================
    st.divider()
    st.markdown("###  UMAP Visualization")

    celltype_col = dataconfig.get("metadata_columns", {}).get(
        "celltype_column_name", 
        dataconfig.get("celltype_column_name", "celltype")
        )
    
    if "X_umap" in adata.obsm:
        df = pd.DataFrame(
            adata.obsm["X_umap"],
            columns=["UMAP1", "UMAP2"]
            )
        df[celltype_col] = adata.obs[celltype_col].values

        df_plot = df.sample(min(10000, len(df)))

        fig = px.scatter(df_plot,x="UMAP1",y="UMAP2",color=celltype_col,render_mode="webgl")
        fig.update_traces(
            marker=dict(size=6)
        )
        
        fig.update_layout(
            height=500,
            width=600,
            legend=dict(x=1.02, y=1,xanchor="left",yanchor="top",itemsizing="constant")
        )

        render_plotly(fig, filename="reanalysis_umap_plot", use_container_width=False, show_toolbar="hover")
    else:
        st.warning("No UMAP found")