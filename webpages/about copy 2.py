"""About & Help page module"""
import os
import json
import datetime
import streamlit as st


ISSUE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "issue")


def _load_issues():
    """Load all issue JSON files from the issue directory, sorted by time (newest first)."""
    if not os.path.exists(ISSUE_DIR):
        return []
    issues = []
    for fname in sorted(os.listdir(ISSUE_DIR), reverse=True):
        if fname.endswith(".json"):
            with open(os.path.join(ISSUE_DIR, fname), "r", encoding="utf-8") as f:
                data = json.load(f)
                data["_file"] = fname
                issues.append(data)
    return issues


def _save_issue(text):
    """Save a new issue as a JSON file."""
    os.makedirs(ISSUE_DIR, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(ISSUE_DIR, f"issue_{timestamp}.json")
    issue = {
        "id": timestamp,
        "text": text.strip(),
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "replies": [],
        "followups": [],
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(issue, f, ensure_ascii=False, indent=2)


def _add_followup(issue_id, followup_text):
    """Append a user follow-up to an existing issue."""
    filepath = os.path.join(ISSUE_DIR, f"issue_{issue_id}.json")
    if not os.path.exists(filepath):
        return
    with open(filepath, "r", encoding="utf-8") as f:
        issue = json.load(f)
    if "followups" not in issue:
        issue["followups"] = []
    issue["followups"].append({
        "text": followup_text.strip(),
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(issue, f, ensure_ascii=False, indent=2)


def render():
    st.title("❓ About CellAtlas Explorer")

    # =========================================================
    # Overview
    # =========================================================
    st.markdown("""
    **CellAtlas Explorer** is an interactive web application for single-cell RNA-seq data analysis
    and visualization. Built on top of [Scanpy](https://scanpy.readthedocs.io/) and
    [Streamlit](https://streamlit.io/), it provides a no-code interface for the full
    scRNA-seq analysis workflow — from raw count QC to functional enrichment — all within
    a single browser tab.
    """)

    st.divider()

    # =========================================================
    # Page Features
    # =========================================================
    st.header("📖 Page Features")

    st.markdown("""
    ### 📊 Data Overview
    Summarize your dataset at a glance:
    - **Key metrics**: total cells, genes, donors/samples, and cell types.
    - **UMAP scatter plot** colored by cell type.
    - **Cell type composition bar chart** showing fractions and percentages.
    - **QC violin plots** for quality metrics (genes per cell, total counts, mitochondrial %, hemoglobin %).
    - **Metadata table & statistics** with crosstab analysis and interactive charts.

    ### ⚙️ Data Process
    Step-by-step preprocessing pipeline:
    - **QC Filtering** — filter cells by gene counts, total counts, mitochondrial and hemoglobin percentages.
    - **Normalization** — library-size normalization (target 10,000) and log1p transformation.
    - **HVG Selection** — identify highly variable genes.
    - **Scaling** — z-score standardization with a configurable max value.
    - **PCA** — principal component analysis.
    - **Harmony** — batch correction integration.
    - **Clustering** — neighbor graph construction and Leiden clustering.
    - **UMAP** — 2D dimensionality reduction visualization.

    Each step tracks its completion status and can be run sequentially.

    ### 🧫 Cell Analysis
    Explore cell populations interactively:
    - **Faceted UMAP** — split and color by any categorical metadata column, with a subset selector.
    - **Cell distribution bar chart** — count or fraction of cells per category.
    - **Group composition** — stacked bar chart, fraction bar chart, or Sankey diagram showing
      the relationship between two categorical columns.

    ### 🧬 Gene Search
    Search and visualize gene expression:
    - Enter gene symbols (comma or space separated) in the left panel.
    - Choose from four plot types:
      - **Feature Plot** — gene expression on UMAP/tSNE/PCA embedding.
      - **Violin Plot** — expression distribution grouped by cell type.
      - **Dot Plot** — mean expression and fraction of expressing cells.
      - **Heatmap** — expression heatmap across cell groups.
    - All plots support customizable colormaps, palettes, and PDF download.

    ### 🧬 Differential Expression
    Identify differentially expressed genes (DEGs):
    - Compare groups using **Wilcoxon**, **t-test**, or **logreg**.
    - Two modes: **Group vs Rest** or **Group vs Group**.
    - Adjustable p-value and log-fold-change cutoffs with real-time filtering.
    - **Volcano plot** and **Diff% plot** for quick visual assessment.
    - **Dot plot / Heatmap** of top DEGs.
    - Full results downloadable as CSV.

    ### 🧪 Functional Enrichment
    Pathway and gene-set analysis of DEGs:
    - **ORA** (Over-Representation Analysis) — test a discrete gene list for enrichment.
    - **GSEA** (Gene Set Enrichment Analysis) — rank all genes by score or logFC.
    - Supports MSigDB gene sets (HALLMARK, GO, KEGG, etc.) for Mouse and Human.
    - Enrichment dot plots and GSEA running-enrichment plots for top pathways.

    ### 📥 Download
    Export processed data and results.

    ### ❓ About
    This page — project overview, feature descriptions, and usage guide.
    """)

    st.divider()

    # =========================================================
    # Usage Guide
    # =========================================================
    st.header("🚀 Usage Guide")

    st.markdown("""
    #### 1. Prepare your data
    Place your `.h5ad` file in the `data/` directory and update `config.yaml`:
    ```yaml
    data:
        adata_data_path: data/your_data.h5ad
    metadata_columns:
        celltype_column_name: celltype
        samples_column_name: sample
        group_column_name: group
    ```

    #### 2. Launch the app
    ```bash
    pip install -r requirements.txt
    streamlit run app.py
    ```

    #### 3. Process your data
    - Go to the **Data Process** tab and run each pipeline step in order.
    - The processed data is automatically shared with all downstream tabs via session state.

    #### 4. Explore
    - **Cell Analysis** — browse UMAP, cell distributions, and compositions.
    - **Gene Search** — type gene names and choose a plot type.
    - **Differential Expression** — select groups, run DEG, and download results.
    - **Functional Enrichment** — run ORA or GSEA on DEG results.

    #### Tips
    - Gene names are case-sensitive and must match `adata.var_names`.
    - For large datasets (>50k cells), consider using the rasterized option for faster rendering.
    - The pipeline steps must be completed in order — each step depends on the previous one.
    """)

    st.divider()

    # =========================================================
    # The Most Common Issue
    # =========================================================
    st.header("💡 The Most Common Issue")

    issues = _load_issues()

    if issues:
        for issue in issues:
            with st.container():
                # Issue card
                st.markdown(
                    f"<div style='background-color:#f0f2f6; padding:12px 16px; border-radius:8px; margin-bottom:4px;'>"
                    f"<span style='color:#808080; font-size:13px;'>🕐 {issue['time']}</span><br>"
                    f"<span style='font-size:15px;'>{issue['text']}</span>"
                    f"</div>",
                    unsafe_allow_html=True,
                )
                # Merge replies & followups into a single chronological timeline
                timeline = []
                for r in issue.get("replies", []):
                    timeline.append({**r, "role": "developer"})
                for f in issue.get("followups", []):
                    timeline.append({**f, "role": "user"})
                timeline.sort(key=lambda x: x["time"])

                for item in timeline:
                    if item["role"] == "developer":
                        st.markdown(
                            f"<div style='background-color:#e8f0fe; padding:10px 16px; border-radius:8px; "
                            f"margin-left:40px; margin-bottom:4px;'>"
                            f"<span style='color:#1a73e8; font-size:12px; font-weight:600;'>👨‍💻 Developer</span> "
                            f"<span style='color:#808080; font-size:12px;'>· {item['time']}</span><br>"
                            f"<span style='font-size:14px;'>{item['text']}</span>"
                            f"</div>",
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            f"<div style='background-color:#fef7e0; padding:10px 16px; border-radius:8px; "
                            f"margin-left:40px; margin-bottom:4px;'>"
                            f"<span style='color:#b06000; font-size:12px; font-weight:600;'>🙋 Follow-up</span> "
                            f"<span style='color:#808080; font-size:12px;'>· {item['time']}</span><br>"
                            f"<span style='font-size:14px;'>{item['text']}</span>"
                            f"</div>",
                            unsafe_allow_html=True,
                        )

                # User follow-up input
                followup_key = f"followup_{issue['id']}"
                btn_key = f"followup_btn_{issue['id']}"
                cols = st.columns([5, 1])
                with cols[0]:
                    st.text_input(
                        "Follow-up",
                        placeholder="Add a follow-up question...",
                        key=followup_key,
                        label_visibility="collapsed",
                    )
                with cols[1]:
                    if st.button("Follow-up", key=btn_key):
                        followup_text = st.session_state.get(followup_key, "").strip()
                        if followup_text:
                            _add_followup(issue["id"], followup_text)
                            st.success("Follow-up added!")
                            st.rerun()
                        else:
                            st.warning("Please enter your follow-up.")
    else:
        st.info("No issues submitted yet.")

    st.divider()

    new_issue = st.text_area(
        "Submit a new issue",
        placeholder="Describe your issue here...",
        key="new_issue_input",
    )

    if st.button("Submit", key="submit_issue_btn"):
        if new_issue.strip():
            _save_issue(new_issue)
            st.success("Issue submitted successfully!")
            st.rerun()
        else:
            st.warning("Please enter your issue before submitting.")
