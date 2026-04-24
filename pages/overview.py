"""Home page module"""
from calendar import c

import streamlit as st
import pandas as pd
from utils.load_data import get_adata
from data.data_config import dataconfig
import pandas as pd
import plotly.express as px

import scanpy as sc

adata = get_adata()

# mt
adata.var["mt"] = adata.var_names.str.startswith("mt-") | adata.var_names.str.startswith("Mt-")
# ribo
adata.var["ribo"] = adata.var_names.str.startswith(("Rps", "Rpl"))
# Hb
adata.var["hb"] = adata.var_names.str.contains("^Hb[^(p)]", regex=True)

#  QC
sc.pp.calculate_qc_metrics(
    adata,
    qc_vars=["mt", "ribo", "hb"],
    inplace=True
)

def render():
    st.markdown("## 📊 Overview")

    #st.divider()
    c1,vdivider1,c2, c3 = st.columns([2,0.05,6, 4])
    with c1:
        st.markdown("<div style='height:55px;'></div>", unsafe_allow_html=True)
        st.metric("Cells", f"{adata.n_obs:,}")
        st.metric("Genes", f"{adata.n_vars:,}")

        samples_col = dataconfig.get("samples_column_name", None)
        if samples_col:
            n_samples = adata.obs[samples_col].nunique()
            st.metric("Donors / Samples", n_samples)
                        # auto sel celltype column
        #celltype_col = dataconfig["celltype_column_name"]
        celltype_col  = dataconfig.get("celltype_column_name", None)
        if celltype_col:
            n_celltypes = adata.obs[celltype_col].nunique()
            st.metric("Celltypes", n_celltypes)
        else:
            st.metric("Celltypes", "N/A")

    with vdivider1:
        st.markdown(
            """
            <div style="
                height: 350px;
                border-left: 2px solid #3c7cc5;
                margin-top: 60px;
                margin-bottom: 20px;
            "></div>
            """,
            unsafe_allow_html=True
        )
            
    with c2:
        group_col = celltype_col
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

    with c3:
        cell_counts = adata.obs[celltype_col].value_counts().reset_index()
        cell_counts.columns = ["cell_type", "count"]

        fig = px.pie(
            cell_counts,
            names="cell_type",
            values="count",
            hole=0.2,   # 👈donut
            )

        fig.update_traces(
            textinfo="percent+label"   # percent + label
        )

        fig.update_layout(
            height=450,
            width=500,
            showlegend=False   
        )

        st.plotly_chart(
            fig,
            use_container_width=False,
            config={
                "displaylogo": False,
                "toImageButtonOptions": {
                    "format": "svg",
                    "filename": "umap_plot",
                    "height": 400,
                    "width": 420,
                    "scale": 2
                    }
            }
        )

    st.divider()

    obs = adata.obs

    sample_col  = dataconfig.get("samples_column_name", None)

    if sample_col not in obs.columns:
        st.warning("No donor column found in adata.obs")
        return

    obs[sample_col] = obs[sample_col].astype("category")


    def render_qc_violins(adata, sample_col):
        obs = adata.obs
        
        gene_col = "n_genes_by_counts"
        count_col = "total_counts"
        mt_col = next((c for c in obs.columns if "mt" in c.lower()), None)
        hb_col = next((c for c in obs.columns if "hb" in c.lower()), None)

        metrics = []
        if gene_col in obs: metrics.append((gene_col, "Genes per Cell", True))
        if count_col in obs: metrics.append((count_col, "Total Counts", True))
        if mt_col: metrics.append((mt_col, "Mitochondrial %", False))
        if hb_col: metrics.append((hb_col, "Hemoglobin %", False))

        if not metrics:
            return

        cols = st.columns(len(metrics))
        
        for idx, (col, title, is_log) in enumerate(metrics):
            with cols[idx]:
                fig = px.violin(obs, x=sample_col, y=col, color=sample_col, box=True, points=False)
                fig.update_layout(
                    height=280, 
                    title=title, 
                    showlegend=False,
                    margin=dict(t=30, b=20, l=10, r=10)
                )
                fig.update_xaxes(tickangle=-45)
                if is_log:
                    fig.update_yaxes(type="log")
                
                st.plotly_chart(fig, use_container_width=True, key=f"qc_{col}")

    render_qc_violins(adata, sample_col)

    st.divider()

    st.markdown("## 📋 Cell Metadata")
    st.dataframe(adata.obs)


    st.markdown("### Metadata Statistics")
    df = adata.obs.copy()
    col1, col2 = st.columns(2)

    with col1:
        col_a = st.selectbox("Selected First Column）", df.columns)

    with col2:
        col_b = st.selectbox("Selected Second Column（Crosstable，Options）", ["None"] + list(df.columns))

    st.divider()

    # =========================
    #  single colunm
    # =========================
    if col_a and col_b == "None":
        st.markdown(f"#### 📌 {col_a} Distribution")

        counts = df[col_a].value_counts().reset_index()
        counts.columns = [col_a, "count"]
        counts["percentage"] = (counts["count"] / counts["count"].sum() * 100).round(2)

        st.dataframe(counts, use_container_width=True)

        # bar chart
        fig = px.bar(
            counts,
            x=col_a,
             color=col_a,
             color_discrete_sequence=px.colors.qualitative.Light24,
            y="count",
            text="count"
        )
        fig.update_traces(
            marker=dict(
                line=dict(
                    color="black", 
                    width=1
                )
            ),
            textposition="outside"
        )

        fig.update_layout(
            height=400,
            xaxis_tickangle=-45,

            margin=dict(l=20, r=20, t=30, b=20),
        )

        st.plotly_chart(fig, use_container_width=True)

    # =========================
    # crosstable
    # =========================
    elif col_a and col_b != "None":
        st.markdown(f"#### 🔗 {col_a} × {col_b} crosstable")

        cross = pd.crosstab(df[col_a], df[col_b])

        st.dataframe(cross, use_container_width=True)

        fig = px.imshow(
        cross,
        text_auto=True,          # hight
        aspect="auto",           # auto
        )

        fig.update_layout(
            height=500,
            xaxis_tickangle=-45,

            margin=dict(l=20, r=20, t=30, b=20)
        )

        st.plotly_chart(fig, use_container_width=True)
