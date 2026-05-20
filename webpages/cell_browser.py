"""Cell Analysis page module"""
import streamlit as st

@st.fragment
def render():
    import streamlit as st
    import plotly.express as px
    import plotly.graph_objects as go
    from utils.load_data import get_adata
    from utils.render_plotly import render_plotly
    from config.loader import get_config
    import pandas as pd
    from utils.colors import get_categorical_color_map

    dataconfig = get_config()

    st.markdown("## 🧫 Cell Analysis")

    # =========================
    # Load data
    # =========================
    adata = st.session_state.get("adata_proc", get_adata())
    obs = adata.obs.copy()

    # =========================
    # Auto detect columns
    # =========================
    celltype_col = dataconfig.get("celltype_column_name", None)
    celltype_col = dataconfig.get("metadata_columns", {}).get("celltype_column_name","celltype")

    if celltype_col is None:
        st.error("No celltype/cluster column found in adata.obs")
        return

    group_col = dataconfig.get("metadata_columns", {}).get("group_column_name","group")
    if group_col is None:
        st.error("No group column found in adata.obs")
        return

    # Identify categorical columns for grouping and coloring
    categorical_cols = [col for col in obs.columns if obs[col].dtype.name in ['category', 'object']]
    # Pre-calculate unique values for consistent color mapping
    all_groups_dict = {col: sorted(obs[col].unique().tolist()) for col in categorical_cols}

    st.divider()

    # custom or group umap
    st.markdown("### Cell UMAP")

    if "X_umap" in adata.obsm:
        # 1. Prepare base data
        df = pd.DataFrame(adata.obsm["X_umap"], columns=["UMAP1", "UMAP2"])
        


        # --- UI Selection Area ---
        c1, c2, c3 = st.columns([1, 1, 3])
        
        with c1:
            split_by = st.selectbox("Split By:", categorical_cols, index=categorical_cols.index(group_col))
        with c2:
            remaining_cols = [g for g in categorical_cols if g != split_by]
            default_idx = remaining_cols.index(celltype_col) if celltype_col in remaining_cols else 0

            color_col = st.selectbox("Color By:", remaining_cols, index=default_idx)  
        with c3:
            # Filter groups based on the selected Split By column
            available_options = all_groups_dict[split_by]
            selected_groups = st.multiselect(
                f"Select {split_by} subset:", 
                options=available_options,
                default=available_options[:6]
            )

        if selected_groups:
            # Sync metadata to DataFrame
            df[split_by] = obs[split_by].values
            df[color_col] = obs[color_col].values if color_col != split_by else df[split_by]
            
            # Filter DataFrame to include only selected groups
            df_plot = df[df[split_by].isin(selected_groups)].copy()
            
            color_map = get_categorical_color_map(
                adata.obs[color_col].astype(str).unique()
                )
            
            
            # 3. Core Plotting Logic
            fig = px.scatter(
                df_plot,
                x="UMAP1",
                y="UMAP2",
                color=color_col,
                color_discrete_map=color_map,
                facet_col=split_by,
                facet_col_wrap=3,
                render_mode="svg",
                category_orders={
                    # Maintain global color palette consistency
                    color_col: all_groups_dict[color_col],
                    # Only include selected groups to prevent empty facet titles
                    split_by: [g for g in available_options if g in selected_groups]
                }
            )

            # 4. Visual Enhancements
            fig.update_traces(marker=dict(size=6, opacity=1))
            
            # Hide axes for a cleaner UMAP look
            fig.update_xaxes(visible=False, showticklabels=False)
            fig.update_yaxes(visible=False, showticklabels=False)

            # Clean up facet titles: remove 'ColumnName=' prefix
            fig.for_each_annotation(lambda a: a.update(
                text=f"<b>{a.text.split('=')[-1]}</b>", 
                font=dict(size=14)
            ))

            # Dynamic height calculation based on row count
            num_rows = (len(selected_groups) - 1) // 3 + 1
            dynamic_height = 350 * num_rows

            fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=50, b=10),
                legend=dict(
                    title_text=color_col,
                    bgcolor="rgba(255,255,255,0.5)",
                    itemsizing="constant",
                ),
                height=dynamic_height
            )

            # Rendering
            render_plotly(fig=fig, filename="umap_facet_custom", use_container_width=True)
        else:
            st.info("Please select at least one group to visualize.")

    else:
        st.warning("No UMAP coordinates found in adata.obsm['X_umap']")
    
    st.subheader("📊 Cell Distribution")

    # =========================
    # 1️⃣ Celltype Bar Plot
    # =========================

    col1, col2 = st.columns([1, 1]) 
    
    with col1:

        sub_col1, _ = st.columns(2)
        with sub_col1:
            default_idx = categorical_cols.index(celltype_col) if celltype_col in categorical_cols else 0

            bar_data_col = st.selectbox("Select column for counting",
                                        [col for col in obs.columns if obs[col].dtype.name in ['category', 'object']],
                                        index=default_idx)
    
        # Convert to string (avoid plotly category bug)
        obs[bar_data_col] = obs[bar_data_col].astype(str)
        cell_counts = obs[bar_data_col].value_counts().reset_index()
        cell_counts.columns = [bar_data_col, "count"]
        cell_counts["fraction"] = cell_counts["count"].transform(lambda x: x / x.sum())

        st.dataframe(cell_counts, use_container_width=True)

        color_map = get_categorical_color_map(
            adata.obs[bar_data_col].astype(str).unique()
            )
            
    with col2:
        fig_bar = px.bar(
            cell_counts, 
            x=bar_data_col, 
            y="count", 
            color=bar_data_col,
            color_discrete_map=color_map,
            text="count")
        fig_bar.update_traces(marker=dict(line=dict(color="black", width=1)), textposition="outside")
        fig_bar.update_layout(height=450,xaxis_tickangle=-45, xaxis_title_font=dict(size=16),yaxis_title_font=dict(size=16),
                          legend_title_font=dict(size=16),font=dict(family="Arial", size=16))
        fig_bar.update_xaxes(tickangle=-45)

        render_plotly(fig_bar, filename="celltype_bar_plot", use_container_width=True)


    col1, col2 = st.columns([1, 1]) 

    with col1:
        # =========================
        # 2️⃣ Group × Celltype Composition
        # =========================
        st.subheader("📊 Group Composition")

        sub_col1, sub_col2, sub_col3 = st.columns(3)

        with sub_col1:
            first_group_col = st.selectbox("Group column",categorical_cols,
                                     index=categorical_cols.index(group_col)
                                     )
        with sub_col2:
            remaining_cols = [col for col in categorical_cols if col != first_group_col]
            default_idx = remaining_cols.index(celltype_col) if celltype_col in remaining_cols else 0

            second_group_col = st.selectbox(
                "Celltype column",
                remaining_cols,
                index=default_idx)
            
        color_map = get_categorical_color_map(
            adata.obs[second_group_col].astype(str).unique()
            )
        
        with sub_col3:
            mode = st.selectbox("Mode", ['Count', 'Fraction',"Sankey"], index=1)
            
        comp_df = (
            obs.groupby([first_group_col, second_group_col])
            .size()
            .reset_index(name="Count")
        )

        # Normalize to proportion
        comp_df["Fraction"] = comp_df.groupby(first_group_col)["Count"].transform(lambda x: x / x.sum())

        st.dataframe(comp_df, use_container_width=True)

    with col2:
        if  mode == "Sankey":
            sankey_df = comp_df.copy()

            # Create nodes
            groups = list(sankey_df[first_group_col].unique())
            celltypes = list(sankey_df[second_group_col].unique())

            labels = groups + celltypes

            # Mapping
            group_map = {g: i for i, g in enumerate(groups)}
            celltype_map = {c: i + len(groups) for i, c in enumerate(celltypes)}

            # Links
            source = sankey_df[first_group_col].map(group_map)
            target = sankey_df[second_group_col].map(celltype_map)
            value = sankey_df["Count"]

            fig_sankey = go.Figure(
                data=[
                    go.Sankey(
                        arrangement="snap", 
                        node=dict(
                            pad=15,
                            thickness=25,
                            line=dict(color="black", width=1),
                            label=labels,
                        ),
                        link=dict(
                            source=source,
                            target=target,
                            value=value
                        )
                    )
                ]
            )

            fig_sankey.update_layout(height=600,width = 500)

            st.plotly_chart(fig_sankey, use_container_width=False)

        else:
            y_val = "Count" if  mode == "Count" else "Fraction"


            fig_stack = px.bar(
                comp_df,
                x=first_group_col,
                y=y_val,
                color=second_group_col,
                color_discrete_map=color_map

                #color_discrete_sequence=px.colors.qualitative.Dark24
            )

            fig_stack.update_traces(marker=dict(line=dict(color="black", width=1)), textposition="outside")

            fig_stack.update_layout(height=600,xaxis_tickangle=-45, xaxis_title_font=dict(size=16),yaxis_title_font=dict(size=16),
                            legend_title_font=dict(size=16),font=dict(family="Arial", size=16))

            fig_stack.update_xaxes(tickangle=-45)

            render_plotly(fig_stack, filename="celltype_bar_plot", use_container_width=True)

