from altair import sample
import streamlit as st
import pandas as pd
from utils.load_data import get_adata
from config.data_config import dataconfig
from plotting.violinplot import plot_qc_violin
import pandas as pd
import plotly.express as px
import scanpy as sc
from utils.render_plotly import render_plotly
from config.loader import get_config

from utils.colors import get_categorical_color_map



dataconfig = get_config()

adata = get_adata()

def render():
    st.markdown("### 📊 Overview")

    st.divider()

    def custom_metric(label, value, label_size=30, value_size=60):
        st.markdown(f"""
            <div style="text-align: center;">
                <div style="font-size: {label_size}px; color: #171c848b; font-weight: bold">{label}</div>
                <div style="font-size: {value_size}px; font-weight: 600;">{value:,}</div>
            </div>
        """, unsafe_allow_html=True)        
    
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        custom_metric("Cells", adata.n_obs)
    with col2:
        custom_metric("Genes", adata.n_vars)

    with col3:
        #samples_col = dataconfig.get("samples_column_name", None)
        samples_col = dataconfig.get("metadata_columns", {}).get("samples_column_name","sample_name")
        if samples_col:
            n_samples = adata.obs[samples_col].nunique()
            custom_metric("Donors / Samples", n_samples)

    with col4:
        #celltype_col = dataconfig.get("celltype_column_name", None)
        celltype_col = dataconfig.get("metadata_columns", {}).get("celltype_column_name","celltype")

        if celltype_col:
            n_celltypes = adata.obs[celltype_col].nunique()
            custom_metric("Celltypes", n_celltypes)
        else:
            custom_metric("Celltypes", "N/A")

    st.divider()

    c1, c2 = st.columns([1, 1])

    color_map = get_categorical_color_map(
    adata.obs[celltype_col].astype(str).unique()
)

    with c1:
        group_col = celltype_col
        if "X_umap" in adata.obsm:
            df = pd.DataFrame(adata.obsm["X_umap"],columns=["UMAP1", "UMAP2"])
            df[group_col] = adata.obs[group_col].values
            df_plot = df.sample(min(10000, len(df)))

            fig = px.scatter(
                df_plot,
                x="UMAP1",
                y="UMAP2",
                color=group_col,
                color_discrete_map=color_map,
                render_mode="webgl",
            )

            fig.update_traces(
                marker=dict(size=6, opacity=1)
            )

            fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=0, r=0, t=0, b=0),
                xaxis=dict(visible=False),
                yaxis=dict(visible=False),
                
                legend=dict(
                    title_text="",
                    font=dict(size=16),
                    bgcolor="rgba(255,255,255,0.7)",
                    borderwidth=0,
                    itemsizing="constant",
                ),
                showlegend=True,
                width=600,
                height=550
            )
            render_plotly(fig=fig, filename="umap_plot", use_container_width=True)

        else:
            st.warning("No UMAP found")

    with c2:
        cell_counts = adata.obs[celltype_col].value_counts().reset_index()
        cell_counts.columns = ["cell_type", "count"]
        cell_counts["fraction"] = (cell_counts["count"] /cell_counts["count"].sum())
        cell_counts["percent"] = (cell_counts["fraction"] * 100).round(1)
        cell_counts = cell_counts.sort_values("fraction", ascending=False)
        
        fig = px.bar(
            cell_counts,
            x="fraction",
            y="cell_type",
            orientation="h",
            text="percent",
            color="cell_type",
            color_discrete_map=color_map,
            hover_data={
                "count": True,
                "fraction": ":.3f",
                "percent": ":.2f",
                "cell_type": True}
            )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="auto",
            textfont=dict(size=16),
            marker_cornerradius=15,
            hovertemplate="<b>%{y}</b><br>" +"Count: %{customdata[0]}<br>" +"Fraction: %{x:.3f}<br>" +"Percent: %{text:.2f}%<extra></extra>",
        )

        fig.update_layout(
            height=550,
            showlegend=False,
            xaxis_title="Fraction",
            yaxis_title="Cell Type",
            plot_bgcolor="white",
            margin=dict(l=10,r=40,t=10,b=10),
            xaxis=dict(
                tickfont=dict(size=16, color="black"),
                title_font=dict(size=16, color="black")
            ),
            yaxis=dict(
                tickfont=dict(size=16, color="black"),
                title_font=dict(size=16, color="black")
            ),
        )

        fig.update_xaxes(tickformat=".0%")
        # fig.update_yaxes(tickfont=dict(size=20, color="black"))

        render_plotly(
            fig=fig,
            filename="celltype_composition_bar",
            use_container_width=True
        )


    st.divider()

    # QC Violin Plots
    st.markdown("### 🎻Overview Violin")

    samples_col = dataconfig.get("metadata_columns", {}).get("samples_column_name",None)

    if samples_col not in adata.obs.columns:
        st.warning(f"Column '{samples_col}' not found.")
        return
    # auto determine number of columns based on unique categories in samples_col
    n_cats = adata.obs[samples_col].nunique()
    if n_cats <= 5:       n_cols = 4
    elif n_cats <= 15:    n_cols = 2
    else:                 n_cols = 1
    # Displayed metrics: default + dynamic
    metrics = [
        ("n_genes_by_counts", "Genes per Cell", False),
        ("total_counts",      "Total Counts",     False),
        ("pct_counts_mt",     "Mitochondrial %", False),
        ("pct_counts_hb",   "Hemoglobin %",      False),
    ]

    for i in range(0, len(metrics), n_cols):
        batch = metrics[i : i + n_cols]
        cols = st.columns(len(batch)) # create columns based on batch size
        for j, (col_name, title, is_log) in enumerate(batch):
            if col_name not in adata.obs: continue
            with cols[j]:
                fig = plot_qc_violin(adata.obs, samples_col, col_name, title, is_log)
                st.plotly_chart(fig, use_container_width=True, key=f"qc_{col_name}_{i}")

    st.divider()

    st.markdown("### 📋 Cell Metadata")
    st.dataframe(adata.obs)

    # Metadata Statistics
    st.markdown("#### > Metadata Statistics")

    # Create main layout columns
    stat_col, plot_col = st.columns([1.5, 2])

    with stat_col:
        # Place Selection Boxes inside the Left Column
        selected_a = st.selectbox(
            "Select First Column:",
            adata.obs.select_dtypes(include=['category','object']).columns,
            key="col_a")
        color_map = get_categorical_color_map(
            adata.obs[selected_a].astype(str).unique()
            )
        
        selected_b = st.selectbox(
            "Select Second Column (Crosstab):",
            ["None"] + list(adata.obs.select_dtypes(include=['category','object']).columns),
            key="col_b")


        
        if selected_b == "None":
            # Calculate single column stats
            st.markdown(f"**📊 {selected_a} Summary**")
            counts = adata.obs[selected_a].value_counts().reset_index()
            counts.columns = [selected_a, "count"]
            counts["percentage"] = (counts["count"] / counts["count"].sum() * 100).round(2)
            
            st.dataframe(counts, use_container_width=True)
        else:
            # Calculate crosstab stats
            st.markdown(f"**🔗 {selected_a} vs {selected_b}**")
            cross = pd.crosstab(adata.obs[selected_a], adata.obs[selected_b])
            st.dataframe(cross, use_container_width=True)

    with plot_col:
        st.write()
        if selected_b == "None":
            # Render Bar Chart
            fig = px.bar(
                counts, x=selected_a, y="count", text="count", color=selected_a,
                color_discrete_map=color_map
            )
            fig.update_traces(marker=dict(line=dict(color="black", width=1)), textposition="outside")
            fig.update_layout(
                height=550, # Slightly taller than the table side
                xaxis_tickangle=-45,
                margin=dict(t=30, b=20, l=10, r=10),
                showlegend=False
            )
            render_plotly(fig, filename=f"{selected_a}_dist", use_container_width=True)
        else:
            # Render Heatmap
            fig = px.imshow(
                cross, text_auto=True, aspect="auto",
                color_continuous_scale="Viridis"
            )
            fig.update_layout(
                height=550,
                xaxis_tickangle=-45,
                margin=dict(t=30, b=20, l=10, r=10)
            )
            render_plotly(fig, filename=f"{selected_a}_vs_{selected_b}", use_container_width=True)