import streamlit as st
import scanpy as sc
import numpy as np
from config.loader import get_config

@st.cache_resource(show_spinner=False)
def get_adata():

    dataconfig = get_config()
    path = dataconfig.get("data", {}).get("adata_data_path","data/pancreas_day15.h5ad")
    adata = sc.read_h5ad(path)

    # n_donors = 10  # how much donors
    # n_groups = 6   # how much groups
    # adata.obs["donor"] = np.random.choice(
    #     [f"Donor_{i+1}" for i in range(n_donors)],
    #     size=adata.n_obs
    # )
    
    # adata.obs["group"] = np.random.choice(
    #     [f"group_{i+1}" for i in range(n_groups)],
    #     size=adata.n_obs
    # )
    # # mt
    # adata.var["mt"] = adata.var_names.str.startswith("mt-") | adata.var_names.str.startswith("Mt-")
    # # ribo
    # adata.var["ribo"] = adata.var_names.str.startswith(("Rps", "Rpl"))
    # # Hb
    # adata.var["hb"] = adata.var_names.str.contains("^Hb[^(p)]", regex=True)

    # #  QC
    # sc.pp.calculate_qc_metrics(
    #     adata,
    #     qc_vars=["mt", "ribo", "hb"],
    #     inplace=True
    # )

    return adata