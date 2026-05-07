import gseapy as gp
import pandas as pd
import streamlit as st

@st.cache_data(max_entries=2)
def enrich_analysis(genes, org, gene_set):
    go = gp.enrichr(
        gene_list=genes,
        organism="mouse",
        gene_sets=r'msigdb_sets\m5.go.v2026.1.Mm.symbols.gmt',
        outdir=None)
    return pd.DataFrame(go.results)

def gsea_analysis():
    pass