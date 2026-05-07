"""Spatial page module"""
import copy

from matplotlib.pyplot import viridis
from scipy.optimize import golden
import streamlit as st
import pandas as pd
import numpy as np
from tools.function_analysis import enrich_analysis


def render():
    st.title("🧪  Function Enrichment")

    if st.session_state.get("has_run", False):
        st.markdown("### > Load Gene List")
        df = st.session_state["deg_results"].copy()

        fe_f1, fe_f2,fe_f3,fe_f4, = st.columns(4)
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
        go = enrich_analysis(genes = df_filtered['names'],gene_set=r'msigdb_sets\m5.go.v2026.1.Mm.symbols.gmt',org='mouse')
        go['ONTOLOGY'] = go['Term'].str.split('_').str[0]
        go['Term_Names'] = go['Term'].str.split('_', n=1).str[1].str.replace('_', ' ').str.lower()
        go.insert(loc=1, column='ONTOLOGY', value=go.pop('ONTOLOGY'))
        go.insert(loc=3, column='Term_Names', value=go.pop('Term_Names'))

        st.dataframe(go,
                     column_config={
                         "P-value": st.column_config.NumberColumn(format="%.2e"),
                         "Adjusted P-value": st.column_config.NumberColumn(format="%.2e")
                         })

        st.markdown("#### Enrichment plot")
        import gseapy as gp
        import matplotlib.pyplot as plt

        from utils.render2svg import render_matplotlib_fig_to_svg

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

