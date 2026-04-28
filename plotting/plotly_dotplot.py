import pandas as pd
import numpy as np
import plotly.express as px


def plotly_dotplot(
    adata,
    genes,
    groupby,
    scale=True,
    size_max=20,
    cmap="RdBu_r"
):
    """
    Plotly version of Scanpy DotPlot

    Parameters
    ----------
    adata : AnnData
    genes : list
    groupby : str
    scale : bool (Z-score normalization per gene)
    size_max : int (max dot size)
    cmap : str (color scale)
    """

    # =========================
    # 1. Extract expression
    # =========================
    X = adata[:, genes].X
    if hasattr(X, "toarray"):
        X = X.toarray()

    df = pd.DataFrame(X, columns=genes)
    df[groupby] = adata.obs[groupby].values

    # =========================
    # 2. Compute metrics
    # =========================
    dot_df = []

    for g in genes:
        grouped = df.groupby(groupby)[g]

        avg_exp = grouped.mean()
        pct_exp = grouped.apply(lambda x: (x > 0).mean() * 100)

        tmp = pd.DataFrame({
            "group": avg_exp.index,
            "gene": g,
            "avg_exp": avg_exp.values,
            "pct_exp": pct_exp.values
        })

        dot_df.append(tmp)

    dot_df = pd.concat(dot_df)

    # =========================
    # 3. Scale expression (like Seurat)
    # =========================
    if scale:
        dot_df["avg_exp"] = (
            dot_df.groupby("gene")["avg_exp"]
            .transform(lambda x: (x - x.mean()) / (x.std() + 1e-9))
        )

    # =========================
    # 4. Plot
    # =========================
    fig = px.scatter(
        dot_df,
        x="gene",
        y="group",
        size="pct_exp",
        color="avg_exp",
        color_continuous_scale=cmap,
        size_max=size_max,
    )

    # =========================
    # 5. Add size legend manually
    # =========================
    size_vals = [10, 30, 60, 90]

    for s in size_vals:
        fig.add_trace(
            px.scatter(
                x=[None],
                y=[None],
                size=[s],
            ).data[0]
        )

    for i, s in enumerate(size_vals):
        trace = fig.data[-len(size_vals) + i]
        trace.name = f"{s}%"
        trace.legendgroup = "size"
        trace.showlegend = True

    # =========================
    # 6. Layout tuning
    # =========================
    fig.update_layout(
        height=500,
        xaxis_title="Gene",
        yaxis_title=groupby,
        xaxis_tickangle=-45,
        legend=dict(
            title="Pct Expressed",
            itemsizing="constant"
        ),
        coloraxis_colorbar=dict(
            title="Avg Expression"
        ),
        margin=dict(l=20, r=20, t=40, b=80)
    )

    return fig