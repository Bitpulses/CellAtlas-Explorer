


import streamlit as st

from src.home import render as render_home
from src.data_browser import render as render_data_browser
from src.cell_retrieval import render as render_cell_retrieval
from src.gene_retrieval import render as render_gene_retrieval
from src.uhaf import render as render_uhaf
from src.spatial import render as render_spatial
from src.download import render as render_download
from src.reference import render as render_reference
from src.help import render as render_help

st.set_page_config(
    page_title="CellAtlas Explorer",
    page_icon="🔍",
    layout="wide"
)

# ===== CSS 核心修改 =====
st.markdown("""
<style>

/* ===== 去掉顶部 ===== */
header[data-testid="stHeader"] { display: none !important; }
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

.block-container {
    padding-top: 0rem !important;
}

/* ===== segmented_control 样式重写 ===== */

/* 外层容器（去背景/边框） */
div[data-testid="stSegmentedControl"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    margin-bottom: 0 !important;
}

/* 按钮组容器 */
div[data-baseweb="button-group"] {
    background: transparent !important;
    border: none !important;
    gap: 8px;
}

/* 每个按钮 */
div[data-baseweb="button-group"] button {
    background: transparent !important;
    border: none !important;
    color: #666;
    font-size: 15px;
    font-weight: 500;
    padding: 6px 12px;
    border-radius: 6px;
}

/* hover */
div[data-baseweb="button-group"] button:hover {
    color: #4A90E2;
    background: #f0f7ff;
}

/* ===== 选中状态（关键）===== */
div[data-baseweb="button-group"] button[aria-pressed="true"] {
    color: #5BC0EB !important;   /* 天蓝色 */
    font-size: 18px !important;  /* 字体变大 */
    font-weight: 600;
    background: transparent !important;
}

/* ===== divider 紧贴 ===== */
hr {
    margin-top: 0px !important;
    margin-bottom: 10px !important;
}

</style>
""", unsafe_allow_html=True)


def main():
    menu_options = [
        "Data Overview", "Data Process", "Cell Browser",
        "Gene Search", "Differential Expression", "Functional Enrichment",
        "Download", "About"
    ]

    # 导航（无label）
    selected = st.segmented_control(
        "",
        options=menu_options,
        default="Data Overview",
        label_visibility="collapsed"
    )

    # 紧贴的分割线
    st.divider()

    # 页面分发
    if selected == "Data Overview":
        render_home()
    elif selected == "Data Process":
        render_data_browser()
    elif selected == "Cell Browser":
        render_cell_retrieval()
    elif selected == "Gene Search":
        render_gene_retrieval()
    elif selected == "Differential Expression":
        render_uhaf()
    elif selected == "Functional Enrichment":
        render_spatial()
    elif selected == "Download":
        render_download()
    elif selected == "About":
        render_reference()


if __name__ == "__main__":
    main()