# load_data.py

import streamlit as st
import scanpy as sc
import os
import numpy as np
DATA_DIR = "data"

def find_h5ad_file():
    for f in os.listdir(DATA_DIR):
        if f.endswith(".h5ad"):
            return os.path.join(DATA_DIR, f)
    raise FileNotFoundError("No .h5ad file found in data/")

@st.cache_resource(show_spinner=True)
def get_adata():
    file_path = find_h5ad_file()
    adata = sc.read_h5ad(file_path)

    n_donors = 10  # 你想要多少个样本

    adata.obs["donor"] = np.random.choice(
        [f"Donor_{i+1}" for i in range(n_donors)],
        size=adata.n_obs
    )

    return adata