import pandas as pd
import streamlit as st

@st.cache_data(max_entries=None)
def enrich_analysis(genes, org, gene_set):
    import gseapy as gp
    """
    Perform GSEA Prerank analysis.
    """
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

@st.cache_data(max_entries=None)
def gsea_analysis(data, org, gene_set):
    import gseapy as gp
    """None
    Perform GSEA Prerank analysis.
    
    Parameters:
    data (pd.DataFrame): Input dataframe containing gene symbols and metrics.
    prerankby (str): Column name used to rank genes (descending).
    organism (str): Species name for the analysis.
    geneset (str): Gene set library name or path.
    """
    # 3. Run GSEA Prerank in-memory
    # Setting outdir=None prevents gseapy from creating folders and PNG files
    pre_res = gp.prerank(
        rnk=data,
        gene_sets=gene_set,
        organism=org,
        permutation_num=1000,
        outdir=None, 
        seed=42,
        verbose=False
    )
    
    return pre_res
