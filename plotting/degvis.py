# vis module
def plot_volcano(df, logfc_cutoff=0.58, padj_cutoff=0.05):
    import numpy as np
    import matplotlib.pyplot as plt
    import pandas as pd
    from adjustText import adjust_text

    df["neg_log10p"] = -np.log10(df["pvals_adj"] + 1e-300)

    comps = df["comparison"].unique()
    n = len(comps)
    cols = 3
    rows = (n - 1) // cols + 1

    fig, axes = plt.subplots(rows, cols, figsize=(cols * 5, rows * 5))
    axes = axes.flatten()

    colors = {"UP": "#e74c3c", "DN": "#3498db", "NS": "#95a5a6"}

    for i, comp in enumerate(comps):
        ax = axes[i]
        sub = df[df["comparison"] == comp].copy()

        print(sub["regulation"].value_counts())
        
        sub["regulation"] = "NS"
        sig = sub["pvals_adj"] < padj_cutoff
        sub.loc[sig & (sub["logfoldchanges"] > logfc_cutoff), "regulation"] = "UP"
        sub.loc[sig & (sub["logfoldchanges"] < -logfc_cutoff), "regulation"] = "DN"

        for reg, c in colors.items():
            d = sub[sub["regulation"] == reg]
            ax.scatter(d["logfoldchanges"], d["neg_log10p"],
                    c=c, s=30, alpha=1, edgecolors="none", rasterized=True)

        ax.axvline(logfc_cutoff, ls="--", lw=1, c="black", alpha=0.3)
        ax.axvline(-logfc_cutoff, ls="--", lw=1, c="black", alpha=0.3)
        ax.axhline(-np.log10(padj_cutoff), ls="--", lw=1, c="black", alpha=0.3)
        
        # annotation
        sig_df = sub[sub["regulation"] != "NS"]
        if not sig_df.empty:
            labels = pd.concat([
                sig_df.nlargest(10, "scores"),
                sig_df.nsmallest(10, "scores")
            ]).drop_duplicates()

            texts = [
                ax.text(r.logfoldchanges, r.neg_log10p, r.names, fontsize=9)
                for r in labels.itertuples()
            ]

            adjust_text(texts, ax=ax,
                        arrowprops=dict(arrowstyle="->", lw=0.5),
                        expand_points=(3, 1.5),
                        force_points=0.1)

        ax.set(title=comp, xlabel="log2FC", ylabel="-log10(p-adj)")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    for ax in axes[n:]:
        fig.delaxes(ax)

    fig.tight_layout()
    return fig


def plot_diffpct(df, logfc_cutoff=0.58, padj_cutoff=0.05,colormap="viridis"):
    import numpy as np
    import matplotlib.pyplot as plt
    import pandas as pd
    from adjustText import adjust_text
    
    df = df.copy()
    df["neg_log10p"] = -np.log10(df["pvals_adj"] + 1e-300)

    comps = df["comparison"].unique()
    n = len(comps)
    cols = 3
    rows = (n - 1) // cols + 1

    fig, axes = plt.subplots(rows, cols, figsize=(cols * 5, rows * 5))
    axes = axes.flatten()

    for i, comp in enumerate(comps):
        ax = axes[i]
        sub = df[df["comparison"] == comp].copy()

        # categre
        sub["regulation"] = "NS"
        sig = sub["pvals_adj"] < padj_cutoff
        sub.loc[sig & (sub["logfoldchanges"] > logfc_cutoff), "regulation"] = "UP"
        sub.loc[sig & (sub["logfoldchanges"] < -logfc_cutoff), "regulation"] = "DN"

        # scatter
        sc = ax.scatter(
            sub["diff_pct"],
            sub["logfoldchanges"],
            c=sub["neg_log10p"],
            cmap=colormap,
            s=30,
            alpha=1,
            edgecolors="none",
            rasterized=True
        )
        plt.colorbar(sc, ax=ax, shrink=0.3, pad=0.05, label="-log10(p-adj)")

        # reference lines
        ax.axhline(0, ls="--", lw=1, c="black", alpha=0.3)
        ax.axvline(0, ls="--", lw=1, c="black", alpha=0.3)

        # annotation
        sig_df = sub[sub["regulation"] != "NS"]
        if not sig_df.empty:
            labels = pd.concat([
                sig_df.nlargest(10, "scores"),
                sig_df.nsmallest(10, "scores")
            ]).drop_duplicates()

            texts = [
                ax.text(r.diff_pct, r.logfoldchanges, r.names, fontsize=9)
                for r in labels.itertuples()
            ]

            adjust_text(
                texts,
                ax=ax,
                arrowprops=dict(arrowstyle="->", lw=0.5),
                expand_points=(3, 3),
                force_points=0.1
            )

        ax.set_box_aspect(1)

        ax.set(
            title=comp,
            xlabel="Diff Percentage",
            ylabel="log2(Fold Change)"
        )

        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_linewidth(1)

    for ax in axes[n:]:
        fig.delaxes(ax)

    fig.tight_layout()
    return fig