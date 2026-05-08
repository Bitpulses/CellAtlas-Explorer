import gseapy as gp
import pandas as pd
import streamlit as st

@st.cache_data(max_entries=2)
def enrich_analysis(genes, org, gene_set):
    go = gp.enrichr(
        gene_list=genes,
        organism="mouse",
        gene_sets=gene_set,
        outdir=None)
    go = pd.DataFrame(go.results)
    go['ONTOLOGY'] = go['Term'].str.split('_').str[0]
    go['Term_Names'] = go['Term'].str.split('_', n=1).str[1].str.replace('_', ' ').str.lower().str.capitalize()
    go.insert(loc=1, column='ONTOLOGY', value=go.pop('ONTOLOGY'))
    go.insert(loc=3, column='Term_Names', value=go.pop('Term_Names'))

    return go

def gsea_analysis():
    pass