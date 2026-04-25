import streamlit as st
import plotly.graph_objects as go
from typing import Union


def render_plotly(fig: go.Figure, filename: str = "plot", show_toolbar: Union[bool, str] = "hover", **kwargs):
    """Render Plotly figure with SVG export as default.
    
    Parameters
    ----------
    fig : go.Figure
        Plotly figure object to render.
    filename : str, default "plot"
        Default filename for downloaded image.
    show_toolbar : bool, default False
        Whether to display the Plotly modebar (toolbar).
        When False, toolbar appears on hover.
    **kwargs : dict
        Additional arguments passed to st.plotly_chart().
    """
    
    config = {
        "displayModeBar": show_toolbar,     # False = hover to show, True = always visible
        "displaylogo": False,
        "toImageButtonOptions": {
            "format": "svg",
            "filename": filename,
            "height": fig.layout.height or 600,
            "width": fig.layout.width or 800,
            "scale": 1
        },
        "modeBarButtonsToRemove": ["lasso2d", "select2d"]
    }
    
    # Merge with any additional user config
    if "config" in kwargs:
        config.update(kwargs.pop("config"))
    
    st.plotly_chart(fig, config=config, **kwargs)