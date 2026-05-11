# CellAtlas Explorer

An interactive single-cell RNA-seq analysis platform built with Streamlit and Scanpy.

## Features

| Module | Description |
|--------|-------------|
| Data Overview | Data summary and basic statistics |
| Data Process | Data preprocessing (QC / Normalization / HVG / PCA / Harmony / Clustering / UMAP) |
| Cell Analysis | Cell type browsing and visualization |
| Gene Search | Gene expression search and visualization |
| Differential Expression | Differential expression analysis |
| Functional Enrichment | Functional enrichment analysis (GSEA) |
| Download | Data export |

## Quick Start

### pip install

```bash
# 1. Clone the repository
cd CellAtlas_Explorer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure data path
# Edit config.yaml and set adata_data_path to your h5ad file

# 4. Launch the app
streamlit run app.py
```
### conda install

```bash
# 1. create env
conda create -n cellatlas_explorer
conda activate cellatlas_explorer

conda install python=3.14

# install packages
conda install streamlit scanpy plotly adjustText
pip install setuptools==81.0
pip install gseapy 


# run
streamlit run app.py

```
## Configuration

Edit `config.yaml` to configure your data source and metadata column names:

```yaml
data:
    adata_data_path: data/pancreas_day15.h5ad
metadata_columns:
    celltype_column_name: clusters
    samples_column_name: donor
    group_column_name: group
```
