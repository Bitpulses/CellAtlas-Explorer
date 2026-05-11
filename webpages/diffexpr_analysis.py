"""Differential Expression Page"""
from ast import PyCF_TYPE_COMMENTS

import numpy as np
import streamlit as st
import scanpy as sc
import matplotlib.pyplot as plt
from utils.load_data import get_adata
import plotly.express as px
import pandas as pd
from config.loader import get_config


def render():
    st.markdown("## 🧬 Differential Expression")
    st.caption("Flexible DEG analysis powered by Scanpy")

    adata = st.session_state.get("adata_proc", get_adata())

    if adata.n_obs == 0:
        st.warning("No cells available.")
        return

    c1, c2 = st.columns([1, 3])
    
    dataconfig = get_config()
    celltype_col = dataconfig.get("metadata_columns", {}).get("celltype_column_name","celltype")
    options_col = adata.obs.select_dtypes(include=['category','object']).columns

    if celltype_col in options_col:
        default_col_index = options_col.get_loc(celltype_col)
    else:
        default_col_index = 0
                

    with c1:
        # =========================
        # Parameters
        # =========================
        st.subheader("⚙️ Options")

        if "deg_done" not in st.session_state:
            st.session_state["deg_done"] = False
        if "success_info" not in st.session_state:
            st.session_state["success_info"] = ""
        if "deg_results" not in st.session_state:
            st.session_state["deg_results"] = None

        def reset_status():
            st.session_state["deg_done"] = False
            st.session_state["success_info"] = ""
            #st.session_state["deg_results"] = None

    
        groupby = st.selectbox("Group by", options_col, index = default_col_index, on_change=reset_status)
        method = st.selectbox("Statistical Test Method", ["wilcoxon", "t-test", "logreg",'t-test_overestim_var'],index =0, on_change=reset_status)
        corr_method = st.selectbox("P-Value Correction Method",['benjamini-hochberg', 'bonferroni'],index=0,on_change=reset_status)
        #pts = st.selectbox("Calculate Expression Fractions?", [True, False],index=0, on_change=reset_status)
        mode = st.radio("Comparison mode", ["Group vs Rest", "Group vs Group"], horizontal=True, on_change=reset_status)

        groups = adata.obs[groupby].astype(str).unique().tolist()
        group1 = st.selectbox("Target group", ["All"] + groups, index = 0, on_change=reset_status)


        if mode == "Group vs Rest":
            group2 = "rest"
        else:
            remaining_groups = [g for g in groups if g != group1]
            group2 = st.selectbox("Reference group", remaining_groups, index=0)

        
        if group1 == 'All':
            group1 = 'all'
        else:
            group1 = [group1]

        # Run Button
        run_clicked = st.button("🚀 Run DEG")
        # =========================
        # Run DEG Logic
        # =========================
        if run_clicked:
            with st.spinner("Running differential expression..."):
                # if selected Group vs Rest，Scanpy required the reference must 'rest'
                sc.tl.rank_genes_groups(
                    adata,
                    groupby=groupby,
                    groups=group1,
                    reference=group2,
                    method=method,
                    corr_method=corr_method,
                    use_raw=False,
                    pts=True
                    )
                st.session_state["deg_done"] = True
                st.session_state['has_run'] = True
                st.session_state["deg_params"] = (group1, group2)
                
                group1_str = ", ".join(group1) if isinstance(group1, list) else group1
                
                st.session_state["success_info"] = f"✅ DEG analysis completed for '{group1_str}' vs '{group2}'!"

        if st.session_state.get("deg_done",False):
            st.success(st.session_state.get("success_info",""))

    # =========================
    # Show Results (C2 column)
    # =========================
    with c2:
        if st.session_state.get("has_run", False):
            st.markdown("### 📊 DEG Results")

            group1, group2 = st.session_state["deg_params"]
            
            if "rank_genes_groups" not in adata.uns:
                st.error("DEG data not found in object. Please run again.")
                return

            df = sc.get.rank_genes_groups_df(adata, None)

            if 'pct_nz_reference' in df.columns:
                df['diff_pct'] = df['pct_nz_group'] - df['pct_nz_reference']
            else:
                if 'pts' in adata.uns['rank_genes_groups']:
                    df['pct_nz_reference'] = df['names'].map(adata.uns['rank_genes_groups']['pts'][group2])
                df['diff_pct'] = df['pct_nz_group'] - df['pct_nz_reference']

            if mode == "Group vs Rest" and group1 == "all":
                df['comparison'] = df['group'].astype(str) + " vs rest"
            elif mode == "Group vs Group" and group1 == "all":
                df["comparison"] = df['group'].astype(str) + " vs " + group2
            else:
                df['comparison'] = f"{group1[0]} vs {group2}"

            print(adata.uns['rank_genes_groups'].keys())
            print(df)

            st.session_state["deg_results"] = df.copy()

            f1, f2,f3,f4 = st.columns(4)
            with f1:
                comparison_col = st.selectbox(
                    "Comparison", 
                    ["All"] + list(df["comparison"].unique()), 
                    index=0)

            with f2:
                padj_cutoff = st.number_input(
                    "Pvals_adj Cutoff", 
                    min_value=0.0, 
                    max_value=1.0, 
                    value=0.05, 
                    step=0.001, 
                    format="%.3f")
                st.session_state['padj_cutoff'] = padj_cutoff
            with f3:
                logfc_cutoff = st.number_input(
                    "LogFoldChanges Cutoff (abs)", 
                    min_value=0.0, 
                    max_value=10.0, 
                    value=0.58, 
                    step=0.01)
                st.session_state['logfc_cutoff'] = logfc_cutoff

            with f4:
                diffpct_cutoff = st.number_input(
                    "DiffPct Cutoff (abs)", 
                    min_value=0.0, 
                    max_value=1.0, 
                    value=0.0, 
                    step=0.05
                    )
                st.session_state['diffpct_cutoff'] = diffpct_cutoff  

            choices = ["UP", "DN"]
            conditions = [
                            (df["pvals_adj"] < padj_cutoff) & (df["logfoldchanges"] > logfc_cutoff),
                            (df["pvals_adj"] < padj_cutoff) & (df["logfoldchanges"] < -logfc_cutoff)
                        ]

            df["regulation"] = np.select(conditions, choices, default="NS")
            st.session_state["deg_results"] = df.copy()

            if comparison_col == "All":
                df_filtered = df[
                    (df["pvals_adj"] < padj_cutoff) &
                    (abs(df["logfoldchanges"]) >= logfc_cutoff) &
                    (abs(df['diff_pct']) >= diffpct_cutoff)
                    ]
            else:
                df_filtered = df[
                    (df["comparison"] == comparison_col) &
                    (df["pvals_adj"] < padj_cutoff) &
                    (abs(df["logfoldchanges"]) >= logfc_cutoff) &
                    (abs(df['diff_pct']) >= diffpct_cutoff)
                    ]
                
            st.dataframe(
                df_filtered,
                use_container_width=True,
                height=520,
                column_config={
                    "pvals": st.column_config.NumberColumn(format="%.2e"),
                    "pvals_adj": st.column_config.NumberColumn(format="%.2e")
                })
            
            b_col1,b_col2 = st.columns(2)
            with b_col1:
                if df is not None:
                    @st.cache_data(max_entries=1)
                    def convert_df(df):
                        return df.to_csv(index=False).encode('utf-8-sig')
                    csv = convert_df(df)

                    st.download_button(
                            label="📥 Download Full DEG Results (CSV)",
                            data=csv,
                            file_name='full_deg_results.csv',
                            mime='text/csv',
                        )
            with b_col2:
                counts = df_filtered["regulation"].value_counts()

                up_count = counts.get("UP", 0)
                dn_count = counts.get("DN", 0)

                st.markdown(
                    f"""
                    <div style="text-align: right; font-family: sans-serif; font-size: 16px;">
                        <span style="color: #ff4b4b; font-weight: bold;">UP Genes : {up_count}</span>
                        <span style="color: #666; margin: 0 10px;">|</span>
                        <span style="color: #1f77b4; font-weight: bold;">DN Genes : {dn_count}</span>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )

        else:
            st.info("💡 Please configure options on the left and click 'Run DEG' to see results.")
    
    if st.session_state.get("deg_done",False):
        st.divider()
        st.markdown("#### Volcano Plot")
    
        df = st.session_state["deg_results"].copy()
        from plotting.degvis import plot_volcano
        from utils.render2svg import render_matplotlib_fig_to_svg
        from plotting.degvis import plot_diffpct

        @st.cache_data(max_entries=2)
        def get_volcano_svg(df, logfc_cutoff, padj_cutoff):
            fig = plot_volcano(df, logfc_cutoff, padj_cutoff)
            svg_data = render_matplotlib_fig_to_svg(fig)
            return svg_data
        @st.cache_data(max_entries=2)
        def get_diffpct_svg(df, logfc_cutoff, padj_cutoff,colormap):
            fig = plot_diffpct(df, logfc_cutoff, padj_cutoff,colormap)
            svg_data = render_matplotlib_fig_to_svg(fig)
            return svg_data

        
        col1, col2 = st.columns(2)
        with col1:
            plot_type = st.selectbox("Plot Type", ['Volcanoplot','Diffpctplot'], index=0)
        if plot_type == "Diffpctplot":
            with col2:
                color_map = st.selectbox("Colormap (cmap)", ["viridis", "magma", "plasma", "inferno", "cividis","Reds","YlOrRd","RdPu","GnBu"], index=0)
            svg_plot = get_diffpct_svg(df,st.session_state['logfc_cutoff'],
                                    st.session_state['padj_cutoff'],
                                    colormap=color_map)
        else:
             svg_plot = get_volcano_svg(df,st.session_state['logfc_cutoff'],
                                    st.session_state['padj_cutoff'])

        st.image(svg_plot)
    


        # --- DotPlot ---
        st.divider()
        st.markdown("### 🔵 Gene Expression Plot")
        g_col1, g_col2, g_col3, g_col4, g_col5, g_col6 = st.columns(6)
        
        with g_col1:
            genes_plot_type = st.selectbox("Gene Plot Type", ['Dotplot','Heatmap'], index=0)
        with g_col2:
            #columns_list = adata.obs.select_dtypes(include=['category','object']).columns
            group_by = st.selectbox("Group By", options=options_col, index=default_col_index, key="g_col2_groupby")
        with g_col3:
            top_n_per_group = st.number_input("Top Genes Number",min_value=0,max_value=30,value=5,step=1)
        with g_col4:
           expr_cmap = st.selectbox("Colormap (cmap)", ["viridis", "magma", "RdBu_r","coolwarm","bwr","PiYG","YlGnBu", "Spectral_r", "hot"],index=2,key="g_col4_colormap", )

        with g_col5:
            is_rasterized = st.selectbox("rasterized",['True','False'],index=0, key="g_col5_standard_scale")
        df_plotted = (
                st.session_state["deg_results"].sort_values("scores", ascending=False)
                .groupby("comparison")
                .head(top_n_per_group)
            )
        with g_col6:
            standard_scale = st.selectbox("standard_scale",['None','var','obs'], index=0)
            
        genes_plot = df_plotted["names"].unique().tolist()

        if genes_plot_type == "Dotplot" and genes_plot:
            sc.pl.dotplot(adata, var_names=genes_plot, groupby=group_by, show=False, use_raw = False, color_map=expr_cmap,rasterized=is_rasterized,standard_scale=standard_scale)
            fig = plt.gcf()
            svg = render_matplotlib_fig_to_svg(fig)
            st.image(svg)
            plt.close(fig)
        
        else:
            sc.pl.heatmap(
                adata, var_names=genes_plot, groupby=group_by,swap_axes=True,use_raw = False,
                show=False, figsize=(8, 6), cmap=expr_cmap,rasterized=is_rasterized,standard_scale=standard_scale
            )
            fig = plt.gcf()
            svg = render_matplotlib_fig_to_svg(fig)
            st.image(svg)
            plt.close() 

        with st.expander("Gene Selection Details (Selection Stats)"):
            st.write(f"Total unique genes for plotting: {len(genes_plot)}")
            st.dataframe(df_plotted,
            column_config={
                "pvals": st.column_config.NumberColumn(format="%.2e"),
                "pvals_adj": st.column_config.NumberColumn(format="%.2e")
            })
