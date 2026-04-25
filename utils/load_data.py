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
    n_groups = 6   # 你想要多少个组别
    adata.obs["donor"] = np.random.choice(
        [f"Donor_{i+1}" for i in range(n_donors)],
        size=adata.n_obs
    )
    
    adata.obs["group"] = np.random.choice(
        [f"group_{i+1}" for i in range(n_groups)],
        size=adata.n_obs
    )
    # mt
    adata.var["mt"] = adata.var_names.str.startswith("mt-") | adata.var_names.str.startswith("Mt-")
    # ribo
    adata.var["ribo"] = adata.var_names.str.startswith(("Rps", "Rpl"))
    # Hb
    adata.var["hb"] = adata.var_names.str.contains("^Hb[^(p)]", regex=True)

    #  QC
    sc.pp.calculate_qc_metrics(
        adata,
        qc_vars=["mt", "ribo", "hb"],
        inplace=True
    )



    return adata