import io
import logging
from typing import Optional
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

def render_matplotlib_fig_to_svg(
    fig: Optional[Figure],
    close_fig: bool = True
) -> str:
    """
    Convert a Matplotlib Figure to an SVG string in a robust and safe way.

    Improvements:
    - Handles None input safely
    - Uses BytesIO for proper Unicode handling
    - Ensures buffer cleanup via try/finally
    - Optional figure closing to avoid memory leaks
    - Adds logging for easier debugging
    - Graceful fallback for encoding issues

    Parameters
    ----------
    fig : matplotlib.figure.Figure or None
        The figure to render.
    close_fig : bool, default=True
        Whether to close the figure after rendering to free memory.

    Returns
    -------
    str
        SVG string or HTML error message.
    """

    if fig is None:
        return "<p>No figure to render</p>"

    if not hasattr(fig, "savefig"):
        return "<p>Invalid figure object</p>"

    buf = io.BytesIO()

    try:
        # Ensure layout is adjusted before saving
        try:
            fig.tight_layout()
        except Exception:
            # Some figures (e.g., complex grids) may fail here
            pass

        fig.savefig(
            buf,
            format="svg",
            bbox_inches="tight",
            dpi=300,
            transparent=True
        )

        buf.seek(0)

        try:
            return buf.getvalue().decode("utf-8")
        except UnicodeDecodeError:
            # Fallback decoding
            return buf.getvalue().decode("utf-8", errors="replace")

    except Exception as e:
        logging.exception("Failed to render matplotlib figure to SVG")
        return f"<p>Error rendering figure: {str(e)}</p>"

    finally:
        try:
            buf.close()
        except Exception:
            pass

        if close_fig:
            try:
                plt.close(fig)
            except Exception:
                pass