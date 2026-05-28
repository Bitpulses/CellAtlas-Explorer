"""About & Help page module"""
import os
import re
import datetime
import html as _html
import streamlit as st


ISSUE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "issue")

# Security limits
MAX_TEXT_LENGTH = 1000       # max characters per input
MAX_FOLLOWUPS = 10          # max follow-ups per issue
MAX_ISSUES = 30          # max total issues


def _md_to_html(text):
    """Convert markdown text to a single HTML fragment.

    Handles: fenced code blocks, inline code, bold, italic, links, lists.
    All output is inline HTML safe for embedding inside a single <div>.
    """
    parts = []
    lines = text.split("\n")
    i = 0
    in_code = False
    code_buf = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Fenced code block start
        if stripped.startswith("```") and not in_code:
            in_code = True
            code_buf = []
            i += 1
            continue

        # Fenced code block end
        if stripped.startswith("```") and in_code:
            in_code = False
            escaped_code = _html.escape("\n".join(code_buf)).replace("#", "&#35;")
            parts.append(
                '<div style="white-space:pre-wrap;font-family:monospace,Consolas,monospace;'
                "background:rgba(255,255,255,0.5);padding:10px 14px;border-radius:6px;"
                'font-size:13px;line-height:1.5;margin:4px 0;overflow-x:auto;">'
                f"{escaped_code}</div>"
            )
            code_buf = []
            i += 1
            continue

        # Inside code block
        if in_code:
            code_buf.append(line)
            i += 1
            continue

        # Regular text line
        escaped = _html.escape(line)

        # Bold **text**
        escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
        # Italic *text*
        escaped = re.sub(r"\*(.+?)\*", r"<em>\1</em>", escaped)
        # Inline code `text`
        escaped = re.sub(
            r"`([^`]+)`",
            r'<code style="background:rgba(255,255,255,0.4);padding:1px 5px;border-radius:3px;font-size:13px;">\1</code>',
            escaped,
        )
        # Links [text](url)
        escaped = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2" target="_blank">\1</a>', escaped)

        # Unordered list
        if escaped.strip().startswith("- "):
            escaped = "<li>" + escaped.strip()[2:] + "</li>"

        if escaped.strip():
            parts.append(f'<p style="margin:2px 0;">{escaped}</p>')
        else:
            parts.append("<br>")

        i += 1

    result = "\n".join(parts)
    # Wrap consecutive <li> in <ul>
    result = re.sub(
        r"(<li>.*?</li>(\s*<li>.*?</li>)*)",
        r"<ul style='margin:4px 0;padding-left:20px;'>\1</ul>",
        result,
        flags=re.DOTALL,
    )
    return result


def _split_sections(body):
    """Split body by '---' horizontal rules, ignoring '---' inside fenced code blocks."""
    sections = []
    current = []
    in_code = False
    for line in body.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            current.append(line)
        elif stripped == "---" and not in_code:
            sections.append("\n".join(current))
            current = []
        else:
            current.append(line)
    if current:
        sections.append("\n".join(current))
    return sections


def _parse_issue_md(filepath):
    """Parse an issue .md file into structured data."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Extract frontmatter
    fm_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if not fm_match:
        return None
    frontmatter = fm_match.group(1)
    body = content[fm_match.end():]

    issue_id = ""
    time_str = ""
    for line in frontmatter.split("\n"):
        if line.startswith("id:"):
            issue_id = line.split(":", 1)[1].strip()
        elif line.startswith("time:"):
            time_str = line.split(":", 1)[1].strip()

    sections = _split_sections(body)
    issue_text = sections[0].strip() if sections else ""

    timeline = []
    for sec in sections[1:]:
        sec = sec.strip()
        if not sec:
            continue

        dev_match = re.match(r'^###\s*👨‍💻\s*Developer\s*·\s*(.+)$', sec, re.MULTILINE)
        fu_match = re.match(r'^###\s*🙋\s*Follow-up\s*·\s*(.+)$', sec, re.MULTILINE)

        if dev_match:
            sec_time = dev_match.group(1).strip()
            body_text = re.sub(r'^###\s*👨‍💻\s*Developer\s*·\s*.+\n*', '', sec, count=1).strip()
            timeline.append({"role": "developer", "time": sec_time, "content": body_text})
        elif fu_match:
            sec_time = fu_match.group(1).strip()
            body_text = re.sub(r'^###\s*🙋\s*Follow-up\s*·\s*.+\n*', '', sec, count=1).strip()
            timeline.append({"role": "user", "time": sec_time, "content": body_text})
        else:
            timeline.append({"role": "developer", "time": "", "content": sec})

    timeline.sort(key=lambda x: x["time"])

    return {
        "id": issue_id,
        "time": time_str,
        "text": issue_text,
        "timeline": timeline,
    }


def _load_issues():
    """Load all issue .md files, sorted by filename (newest first)."""
    if not os.path.exists(ISSUE_DIR):
        return []
    issues = []
    for fname in sorted(os.listdir(ISSUE_DIR), reverse=True):
        if fname.endswith(".md"):
            parsed = _parse_issue_md(os.path.join(ISSUE_DIR, fname))
            if parsed:
                issues.append(parsed)
    return issues


def _count_issues():
    """Count total issue .md files."""
    if not os.path.exists(ISSUE_DIR):
        return 0
    return sum(1 for f in os.listdir(ISSUE_DIR) if f.endswith(".md"))


def _save_issue(text):
    """Save a new issue as a Markdown file."""
    os.makedirs(ISSUE_DIR, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(ISSUE_DIR, f"issue_{timestamp}.md")
    time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = f"---\nid: {timestamp}\ntime: {time_str}\n---\n\n{text.strip()}\n"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def _add_followup(issue_id, followup_text):
    """Append a user follow-up to an existing issue .md file."""
    filepath = os.path.join(ISSUE_DIR, f"issue_{issue_id}.md")
    if not os.path.exists(filepath):
        return
    time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(f"\n---\n\n### 🙋 Follow-up · {time_str}\n\n{followup_text.strip()}\n")


@st.dialog("Confirm Submit")
def _confirm_submit_issue(text):
    st.markdown("Are you sure you want to submit this issue?")
    st.markdown(
        f"<div style='background-color:#f0f2f6; padding:10px 14px; border-radius:6px; "
        f"font-size:14px; max-height:200px; overflow-y:auto;'>{_html.escape(text)}</div>",
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("✅ Confirm", key="confirm_submit_btn", use_container_width=True):
            _save_issue(text)
            st.success("Issue submitted successfully!")
            st.rerun()
    with col2:
        if st.button("❌ Cancel", key="cancel_submit_btn", use_container_width=True):
            st.rerun()


@st.dialog("Confirm Follow-up")
def _confirm_followup(issue_id, text):
    st.markdown("Are you sure you want to submit this follow-up?")
    st.markdown(
        f"<div style='background-color:#fef7e0; padding:10px 14px; border-radius:6px; "
        f"font-size:14px; max-height:200px; overflow-y:auto;'>{_html.escape(text)}</div>",
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("✅ Confirm", key=f"confirm_fu_btn_{issue_id}", use_container_width=True):
            _add_followup(issue_id, text)
            st.success("Follow-up added!")
            st.rerun()
    with col2:
        if st.button("❌ Cancel", key=f"cancel_fu_btn_{issue_id}", use_container_width=True):
            st.rerun()


@st.fragment
def render():
    st.title("❓ About CellAtlas Explorer")

    # =========================================================
    # Overview
    # =========================================================
    st.markdown("""   
                **CellAtlas Explorer** is a comprehensive and interactive web platform designed for scalable single-cell RNA sequencing (scRNA-seq) data analysis, visualization, and biological interpretation.
                Built on top of [Scanpy](https://scanpy.readthedocs.io/) and [Streamlit](https://streamlit.io/), the platform provides a modern no-code analytical environment that enables researchers to perform 
                end-to-end single-cell analysis workflows directly from the browser without requiring extensive programming expertise.
                
                The application integrates core components of the standard scRNA-seq pipeline into a unified and user-friendly interface, allowing users to seamlessly move from raw data exploration to downstream 
                biological discovery within a single workspace. Supported workflows include quality control (QC), normalization, highly variable gene (HVG) selection, dimensionality reduction, batch correction, 
                neighborhood graph construction, clustering, cell type annotation, differential expression analysis, trajectory-aware visualization, and functional enrichment analysis.
                
                CellAtlas Explorer is specifically designed to simplify exploratory data analysis while maintaining compatibility with state-of-the-art single-cell methodologies. 
                The platform supports native AnnData (`.h5ad`) data structures and integrates efficiently with modern Python-based single-cell ecosystems, enabling scalable analysis of large atlas-level datasets 
                containing hundreds of thousands to millions of cells.
                
                Key visualization modules include:

                * Interactive UMAP and PCA embeddings
                * Marker gene exploration and expression overlays
                * Cluster-specific differential expression analysis
                * Metadata-driven cell stratification
                * Cell composition analysis across samples or conditions
                * Gene signature and pathway activity visualization
                * Functional enrichment and biological interpretation tools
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
    ##### 2.1. Install
    ```bash
    mkdir cellatals_explorer
    cd cellatlas_explorer 
    cp /CellAtlas_Explorer_Distribution/luncher/cellatlas_explorer_luncher_v0.12.tar.gz
    
    tar –xvzf cellatlas_explorer_luncher_v0.12.tar.gz
    ```
    ##### 2.2. Lunch
    ```bash
    ./submit_slrum_jobs.sh # submit to slrum cluster
    ./cellatlas_explorer_luncher # lunch to local
    ```

    #### 3. Process your data
    - Go to the **Data Process** tab and run each pipeline step in order (*In most cases, you only need to run the normalization step.*).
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

    # st.caption(
    #     "Developer replies are edited directly in the `issue/` Markdown files. "
    #     "Full Markdown syntax (code blocks, lists, links, etc.) is supported."
    # )

    issues = _load_issues()

    if issues:
        for issue in issues:
            with st.container():
                # Issue card (gray) - single HTML block
                st.markdown(
                    f"<div style='background-color:#f0f2f6; padding:12px 16px; border-radius:8px; margin-bottom:4px;'>"
                    f"<span style='color:#808080; font-size:13px;'>🕐 {issue['time']}</span><br>"
                    f"<span style='font-size:15px;'>{issue['text']}</span>"
                    f"</div>",
                    unsafe_allow_html=True,
                )

                # Timeline: each reply is a SINGLE st.markdown call
                for item in issue["timeline"]:
                    html_body = _md_to_html(item["content"])
                    if item["role"] == "developer":
                        st.markdown(
                            f"<div style='background-color:#e8f0fe; padding:10px 16px; border-radius:8px; "
                            f"margin-left:40px; margin-bottom:4px;'>"
                            f"<span style='color:#1a73e8; font-size:12px; font-weight:600;'>👨‍💻 Developer</span> "
                            f"<span style='color:#808080; font-size:12px;'>· {item['time']}</span>"
                            f"<div style='margin-top:6px;'>{html_body}</div>"
                            f"</div>",
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            f"<div style='background-color:#fef7e0; padding:10px 16px; border-radius:8px; "
                            f"margin-left:40px; margin-bottom:4px;'>"
                            f"<span style='color:#b06000; font-size:12px; font-weight:600;'>🙋 Follow-up</span> "
                            f"<span style='color:#808080; font-size:12px;'>· {item['time']}</span>"
                            f"<div style='margin-top:6px;'>{html_body}</div>"
                            f"</div>",
                            unsafe_allow_html=True,
                        )

                # User follow-up input
                followup_count = sum(1 for t in issue["timeline"] if t["role"] == "user")
                if followup_count >= MAX_FOLLOWUPS:
                    st.caption(
                        f"⚠️ This issue has reached the follow-up limit ({MAX_FOLLOWUPS}). "
                        "Please submit a new issue instead."
                    )
                else:
                    followup_key = f"followup_{issue['id']}"
                    btn_key = f"followup_btn_{issue['id']}"
                    cols = st.columns([5, 1])
                    with cols[0]:
                        st.text_input(
                            "Follow-up",
                            placeholder="Add a follow-up question...",
                            key=followup_key,
                            label_visibility="collapsed",
                            max_chars=MAX_TEXT_LENGTH,
                        )
                    with cols[1]:
                        if st.button("Follow-up", key=btn_key):
                            followup_text = st.session_state.get(followup_key, "").strip()
                            if not followup_text:
                                st.warning("Please enter your follow-up.")
                            elif len(followup_text) > MAX_TEXT_LENGTH:
                                st.warning(f"Text too long (max {MAX_TEXT_LENGTH} characters).")
                            else:
                                _confirm_followup(issue["id"], followup_text)
    else:
        st.info("No issues submitted yet.")

    st.divider()

    total_issues = _count_issues()
    if total_issues >= MAX_ISSUES:
        st.warning(
            f"⚠️ The issue board has reached its limit ({MAX_ISSUES} issues). "
            "Please contact the administrator to add more."
        )
    else:
        new_issue = st.text_area(
            "Submit a new issue",
            placeholder="Describe your issue here...",
            key="new_issue_input",
            max_chars=MAX_TEXT_LENGTH,
        )

        if st.button("Submit", key="submit_issue_btn"):
            if not new_issue.strip():
                st.warning("Please enter your issue before submitting.")
            elif len(new_issue.strip()) > MAX_TEXT_LENGTH:
                st.warning(f"Text too long (max {MAX_TEXT_LENGTH} characters).")
            else:
                _confirm_submit_issue(new_issue.strip())
