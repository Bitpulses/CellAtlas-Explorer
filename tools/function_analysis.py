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

@st.cache_data(max_entries=2)
def gsea_analysis(data, prerankby, org, gene_set):
    """
    Perform GSEA Prerank analysis without saving output to disk.
    
    Parameters:
    data (pd.DataFrame): Input dataframe containing gene symbols and metrics.
    prerankby (str): Column name used to rank genes (descending).
    organism (str): Species name for the analysis.
    geneset (str): Gene set library name or path.
    """
    # To access results in your code:
    # result = gsea_analysis(df, 'log2FC', 'Human', 'KEGG_2019_Human')
    # print(result.res2d.head())
    
    # 1. Clean and sort data
    # GSEA requires genes ordered from most positive to most negative metrics
    df_sort = data.dropna(subset=[prerankby]).sort_values(by=prerankby, ascending=False)
    
    # 2. Prepare the rank input
    # Assuming 'gene_name' is the column with gene identifiers
    rnk = df_sort[['names', prerankby]]
    
    # 3. Run GSEA Prerank in-memory
    # Setting outdir=None prevents gseapy from creating folders and PNG files
    pre_res = gp.prerank(
        rnk=rnk,
        gene_sets=gene_set,
        organism=org,
        permutation_num=1000,
        outdir=None, 
        seed=42,
        verbose=False
    )
    
    return pre_res
