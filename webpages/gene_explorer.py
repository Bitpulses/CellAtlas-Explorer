from email.policy import default

import scanpy as sc
import streamlit as st
from config import data_config
from utils.load_data import get_adata
import streamlit as st
import scanpy as sc
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
import matplotlib.colors as mcolors
import io
import re

from config.loader import get_config

from utils.render2svg import render_matplotlib_fig_to_svg


def render():
    st.markdown("## 🧫 Gene Analysis Dashboard")
    adata = st.session_state.get("adata_proc", get_adata())

    # 🔹 布局
    options_col, plot_col = st.columns([1, 4])

    with options_col:
        st.subheader("Options")

        st.markdown("<style>textarea {resize:none !important; height:100px !important;}</style>", unsafe_allow_html=True)
        gene_input = st.text_area("🧬 Target Genes", placeholder="CD3E, CD8A, MS4A1", key="gene_input_panel",
                                  help="For feature plots and violin plots, it's best not to exceed 20 genes, as this may cause lag.")

        valid_genes = []
        if gene_input:
            input_genes = list(dict.fromkeys(re.split(r'[,\s\n\t]+', gene_input.strip())))
            input_genes = [g for g in input_genes if g]
            valid_genes = [g for g in input_genes if g in adata.var_names]
            
            missing = [g for g in input_genes if g not in adata.var_names]
            if missing:
                st.toast(f"Missing: {', '.join(missing[:5])}", icon="⚠️")
            st.caption(f"✅ {len(valid_genes)} valid | ❌ {len(missing)} invalid")
        
        plot_type = st.selectbox(
            "Visualization Type",
            ['Featureplot', 'Violinplot', 'Dotplot', 'Heatmap']
        )

    with plot_col:
        if not valid_genes:
            st.info("👈 Enter valid gene names in the left panel.")
        else:
            c1, c2, c3,c4 = st.columns([1, 1, 1,1])

            dataconfig = get_config()

            celltype_col = dataconfig.get("metadata_columns", {}).get("celltype_column_name","celltype")

            options_col = adata.obs.select_dtypes(include=['category','object']).columns

            if celltype_col in options_col:
                default_col_index = options_col.get_loc(celltype_col)
            else:
                default_col_index = 0

            if plot_type == 'Featureplot':
                with c1: basis = st.selectbox("Basis", ["umap", "tsne", "pca"])
                with c2: ncols = st.number_input("Grid Columns", 1, 6, 3)
                with c3: cmap = st.selectbox("Colormap (cmap)", ["viridis", "magma", "plasma", "inferno", "cividis","Reds","YlOrRd","RdPu","GnBu"], index=0)
                with c4: is_rasterized = st.selectbox("Rasterized",['True','False'],index=0)
                palette = None; group = None

            elif plot_type == 'Violinplot':
                with c1: group = st.selectbox("Group By", options_col, index = default_col_index)
                with c2: ncols = st.number_input("Grid Columns", 1, 6, 3)
                with c3: palette = st.selectbox("Palette (Qualitative)", ["Set1", "Set2", "Set3", "tab10", "tab20", "Accent", "Dark2", "Paired", "Pastel1"], index=0)
                with c4: is_rasterized = st.selectbox("Rasterized",['True','False'],index=0)
                cmap = None

            elif plot_type == 'Dotplot':
                with c1: group = st.selectbox("Group By", options_col, index = default_col_index)
                with c2: cmap = st.selectbox("Colormap (cmap)", ["viridis", "magma", "plasma", "RdYlBu_r"], index=0)
                with c3: palette = st.selectbox("Label Palette", ["Set1", "Set2", "Set3", "tab10", "tab20", "Accent", "Dark2", "Paired", "Pastel1"], index=0)
                with c4: is_rasterized = st.selectbox("Rasterized",['True','False'],index=0);standard_scale = st.selectbox("standard_scale",['None','var','obs'], index=0)
                ncols = 1

            elif plot_type == 'Heatmap':
                with c1: group = st.selectbox("Group By", options_col, index = default_col_index)
                with c2: cmap = st.selectbox("Colormap (cmap)", ["viridis", "magma", "RdBu_r","coolwarm","bwr","PiYG","YlGnBu", "Spectral_r", "hot"], index=2)
                with c3: palette = st.selectbox("Label Palette", ["Set1", "Set2", "Set3", "tab10", "tab20", "Accent", "Dark2", "Paired", "Pastel1"], index=0)
                with c4: is_rasterized = st.selectbox("Rasterized",['True','False'],index=0);standard_scale = st.selectbox("standard_scale",['None','var','obs'], index=0)
                ncols = 1

            st.divider()

            try:
                plt.clf()
                n_key = len(valid_genes)
                nrows = (n_key + ncols - 1) // ncols

                # 1. 使用 Matplotlib 代替 Seaborn 处理分类颜色
                if group and palette:
                    categories = adata.obs[group].unique()
                    n_colors = len(categories)
                    # 从 Matplotlib 获取调色板并转换为 Hex 格式
                    cmap_func = plt.get_cmap(palette)
                    # 如果 n_colors 较少，取离散点；如果较多，均匀分布
                    new_colors = [mcolors.to_hex(cmap_func(i / n_colors)) for i in range(n_colors)]
                    adata.uns[f"{group}_colors"] = new_colors

                # 2. 绘图执行
                if plot_type == 'Featureplot':
                    fig, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 3.5 * nrows), layout='constrained',squeeze=False)
                    #axes_flat = [axes] if n_key == 1 else axes.flatten()
                    axes_flat = axes.flatten()
                    for g, ax in zip(valid_genes, axes_flat):
                        sc.pl.embedding(adata, basis=basis, color=g, ax=ax, use_raw = False,show=False, color_map=cmap)
                        for collection in ax.collections:
                            collection.set_rasterized(is_rasterized)
                        ax.set_title(g)
                    for j in range(n_key, len(axes_flat)): fig.delaxes(axes_flat[j])


                elif plot_type == 'Violinplot':
                    fig, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 4 * nrows), layout='constrained',squeeze=False)
                    #axes_flat = [axes] if n_key == 1 else axes.flatten()
                    axes_flat = axes.flatten()
                    for g, ax in zip(valid_genes, axes_flat):
                        # 注意：Scanpy violin 的 palette 直接接受 matplotlib cmap 名称
                        sc.pl.violin(adata, keys=g, jitter=0.25, groupby=group, use_raw=False,ax=ax, show=False, palette=palette,rasterized=is_rasterized)
                        ax.xaxis.set_major_locator(FixedLocator(ax.get_xticks()))
                        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
                        for spine in ax.spines.values():
                            spine.set_edgecolor('red'); spine.set_linewidth(1.2)
                    for j in range(n_key, len(axes_flat)): fig.delaxes(axes_flat[j])

                elif plot_type == 'Dotplot':
                    sc.pl.dotplot(adata, var_names=valid_genes, groupby=group,use_raw = False, show=False, color_map=cmap,rasterized=is_rasterized, standard_scale=standard_scale)
                    fig = plt.gcf()

                elif plot_type == 'Heatmap':
                    sc.pl.heatmap(adata, var_names=valid_genes, groupby=group, show=False,use_raw = False,standard_scale=standard_scale, cmap=cmap,swap_axes=True,rasterized=is_rasterized)
                    fig = plt.gcf()

                svg = render_matplotlib_fig_to_svg(fig)
                st.image(svg)

                # Downloads
                buf = io.BytesIO()
                fig.savefig(buf, format="pdf", bbox_inches='tight')
                st.download_button(
                    label=f"💾 Download {plot_type} (PDF)",
                    data=buf.getvalue(),
                    file_name=f"{plot_type.lower()}.pdf",
                    mime="application/pdf"
                )
                plt.close(fig)

            except Exception as e:
                st.error(f"Plotting Error: {e}")

    return valid_genes