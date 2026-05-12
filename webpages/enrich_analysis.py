"""Spatial page module"""
import copy

from matplotlib.pyplot import viridis
import streamlit as st
import pandas as pd
from tools.function_analysis import enrich_analysis
import gseapy as gp
import matplotlib.pyplot as plt

from utils.render2svg import render_matplotlib_fig_to_svg

from msigdb_sets.msigdb_sets import msigdb_genesets 


def render():
    st.markdown("## 🧪  Function Enrichment")
    if st.session_state.get("has_run", False):
        df = st.session_state["deg_results"].copy()

        method = st.selectbox(
            "Enrichment Method",
            options=['ORA', 'GSEA'],
            index=0,
            help="ORA requires a list of *significant genes*. GSEA requires a *ranked list of all genes*."
        )

        if method == 'ORA':
            st.caption("🎯 **ORA**: Over-Representation Analysis for **Discrete Gene List** (e.g., DEGs based on p-value & fold change)")
        elif method == 'GSEA':
            st.caption("📈 **GSEA**: Gene Set Enrichment Analysis for **Ranked Gene List** (All genes sorted by a metric like Score or Log2FC)")

        fe_f1, fe_f2,fe_f3,fe_f4= st.columns(4)

        if method == 'ORA':
            with fe_f1:
                comparison = st.selectbox(
                    "Comparison",
                    list(df["comparison"].unique()), 
                    index=0)
            with fe_f2:
                regulated = st.selectbox(
                    "Regulated Direction",
                    ['UP and DN','UP','NS',"DN"],
                    index = 0
                )
                
            
            with fe_f3:
                organism = st.selectbox("Organism", ['Mouse','Human'],index=0)

            with fe_f4:
                gene_set = st.selectbox(
                    "Gene Set",
                    msigdb_genesets[organism], 
                    index=0)

            if regulated == "UP and DN":
                df_filtered = df[
                    (df["comparison"] == comparison) &
                    (df["regulation"] != "NS")
                    ]
            else:
                df_filtered = df[
                    (df['comparison'] == comparison) &
                    (df["regulation"] == regulated)
                    ]
            
            
            with st.expander("Gene list for functional enrichment analysis"):
                up_count, dn_count, ns_count = df_filtered["regulation"].value_counts().reindex(["UP", "DN", "NS"], fill_value=0)
                st.markdown(
                    f"""
                    <div style="text-align: left; font-family: sans-serif; font-size: 16px;">
                        <span style="color: #ff4b4b; font-weight: bold;">UP Genes : {up_count}</span>
                        <span style="color: #666; margin: 0 10px;">|</span>
                        <span style="color: #1f77b4; font-weight: bold;">DN Genes : {dn_count}</span>
                        <span style="color: #666; margin: 0 10px;">|</span>
                        <span style="color: black; font-weight: bold;">NS Genes : {ns_count}</span>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
                st.dataframe(
                    df_filtered,
                    column_config={
                        "pvals": st.column_config.NumberColumn(format="%.2e"),
                        "pvals_adj": st.column_config.NumberColumn(format="%.2e")
                    },
                    use_container_width=True)
        
            st.markdown("#### Enrichment results")

            go = enrich_analysis(genes = df_filtered['names'], org=organism.lower(), gene_set=msigdb_genesets[organism][gene_set])

            st.dataframe(go,
                        column_config={
                            "P-value": st.column_config.NumberColumn(format="%.2e"),
                            "Adjusted P-value": st.column_config.NumberColumn(format="%.2e")
                            })

            st.markdown("#### Enrichment plot")

            fig, ax = plt.subplots(figsize=(3, 10))

            gp.dotplot(
                go,
                x='Combined Score', 
                y='Term_Names',
                title=f"{comparison} {regulated}", 
                top_term=30,
                cmap="viridis",
                ax=ax,
                show=False,
            )
            plt.grid(False)

            svg_fig = render_matplotlib_fig_to_svg(fig)
            st.image(svg_fig) 
            plt.close(fig)

        elif method == 'GSEA':
            with fe_f1:
                comparison = st.selectbox(
                    "Comparison",
                    list(df["comparison"].unique()), 
                    index=0)
            with fe_f2:
                organism = st.selectbox("Organism", ['Mouse','Human'],index=0)
            with fe_f3:
                default_index =list(msigdb_genesets[organism].keys()).index('HALLMARK') if 'HALLMARK' in msigdb_genesets[organism].keys() else 0
                gene_set = st.selectbox(
                    "Gene Set",
                    msigdb_genesets[organism], 
                    index=default_index)
            with fe_f4:
                prerank_by = st.selectbox("Prerank By",['scores','logfoldchanges'],index=0,key="fe_f4_prerank_by")

            @st.cache_data(max_entries=2)
            def preank_data(dataframe, prerank_by):
                df_sort = dataframe.dropna(subset=[prerank_by]).sort_values(by=prerank_by, ascending=False)
                return df_sort[['names', prerank_by]]
                

            from tools.function_analysis import gsea_analysis

            rnk = preank_data(dataframe=df, prerank_by=prerank_by)
            pre_res = gsea_analysis(rnk, org=organism.lower(), gene_set=msigdb_genesets[organism][gene_set])
            
            pre_res_df = pd.DataFrame(pre_res.res2d)
            
            pre_res_df['ONTOLOGY'] = pre_res_df['Term'].str.split('_').str[0]
            pre_res_df['Term_Names'] = pre_res_df['Term'].str.split('_', n=1).str[1].str.replace('_', ' ').str.lower().str.capitalize()
            pre_res_df.insert(loc=1, column='ONTOLOGY', value=pre_res_df.pop('ONTOLOGY'))
            pre_res_df.insert(loc=3, column='Term_Names', value=pre_res_df.pop('Term_Names'))
            

            st.dataframe(pre_res_df)

            from gseapy import dotplot

            fig, ax = plt.subplots(figsize=(3, 10))

            gp.dotplot(
                pre_res_df,
                x = 'NES',
                y = 'Term_Names',
                column="FDR q-val",
                title=f"{comparison}: {gene_set} GSEA",
                cmap="viridis",
                size=6, # adjust dot size
                ax=ax,
                figsize=(4,5), cutoff=0.25, show_ring=False)
            plt.grid(False)

            svg_fig = render_matplotlib_fig_to_svg(fig)
            st.image(svg_fig) 
            plt.close(fig)

        with st.expander("Background Information"):
            from docs.enrichr_doc import enrichr_documents
            enrichr_documents()