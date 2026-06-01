from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.style import Style
import sys

def banner_print():
    # Force truecolor and terminal output so colors are preserved in cluster logs
    console = Console(color_system="truecolor", force_terminal=True)

    start = (255, 59, 48)   # Start RGB color (Red)
    end   = (255, 149, 169) # End RGB color (Pink)
    
    banner = r"""
          ██████╗███████╗██╗     ██╗      █████╗ ████████╗██╗      █████╗ ███████╗    ███████╗██╗  ██╗██████╗ ██╗     ██████╗ ██████╗ ███████╗██████╗
         ██╔════╝██╔════╝██║     ██║     ██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝    ██╔════╝╚██╗██╔╝██╔══██╗██║     ██╔═══██╗██╔══██╗██╔════╝██╔══██╗
         ██║     █████╗  ██║     ██║     ███████║   ██║   ██║     ███████║███████╗    █████╗   ╚███╔╝ ██████╔╝██║     ██║   ██║██████╔╝█████╗  ██████╔╝
         ██║     ██╔══╝  ██║     ██║     ██╔══██║   ██║   ██║     ██╔══██║╚════██║    ██╔══╝   ██╔██╗ ██╔═══╝ ██║     ██║   ██║██╔══██╗██╔══╝  ██╔══██╗
         ╚██████╗███████╗███████╗███████╗██║  ██║   ██║   ███████╗██║  ██║███████║    ███████╗██╔╝ ██╗██║     ███████╗╚██████╔╝██║  ██║███████╗██║  ██║
          ╚═════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
"""

    for line in banner.splitlines():
        # Avoid processing completely empty lines to prevent breaking the structure
        if not line.strip():
            console.print()
            continue

        text = Text()
        n = len(line)

        # Build the line character-by-character to prevent alignment shifting on the compute node
        for i, ch in enumerate(line):
            # Calculate the gradient RGB values for the current character
            r = int(start[0] + (end[0] - start[0]) * i / n)
            g = int(start[1] + (end[1] - start[1]) * i / n)
            b = int(start[2] + (end[2] - start[2]) * i / n)
            
            # Create a separate Style object for this specific color
            style = Style(color=f"rgb({r},{g},{b})")
            
            # Append the character and its style simultaneously
            text.append(ch, style=style)

        console.print(text)




def modern_colored_banner():
    # Setup truecolor console for compute nodes
    console = Console(color_system="truecolor", force_terminal=True)

    # 1. Define your signature gradient colors
    start_color = (255, 59, 48)   # Red
    end_color   = (255, 149, 169) # Pink

    raw_title = "CELLATLAS EXPLORER"
    title_text = Text()
    n = len(raw_title)

    # 2. Build the title character-by-character to apply the gradient smoothly
    for i, ch in enumerate(raw_title):
        r = int(start_color[0] + (end_color[0] - start_color[0]) * i / n)
        g = int(start_color[1] + (end_color[1] - start_color[1]) * i / n)
        b = int(start_color[2] + (end_color[2] - start_color[2]) * i / n)
        
        # Make the letters Bold and apply the calculated RGB gradient color
        style = Style(color=f"rgb({r},{g},{b})", meta={"bold": True})
        title_text.append(ch, style=style)

    # 3. Add extra system info underneath the colored title (Optional)
    info_text = Text("\n\n» Status: ", style="bold rgb(255,149,169)")
    info_text.append("RUNNING\n", style="bold green")
    info_text.append("» Environment: ", style="bold rgb(255,149,169)")
    info_text.append("COMPUTE NODE\n", style="bold cyan")
    info_text.append("» Version: ", style="bold rgb(255,149,169)")
    info_text.append("1.0.0", style="italic gray50")

    # Combine the colored title and information together
    full_body = Text.assemble(title_text, info_text)

    # 4. Wrap everything inside the sleek Panel box
    banner_panel = Panel(
        full_body,
        border_style="rgb(255,149,169)",  # Pink border lines
        expand=False,                      # Prevents stretching to the edge
        padding=(1, 5)                     # Adds clean spacing inside the box
    )

    console.print()
    console.print(banner_panel)
    console.print()

if __name__ == "__main__":
    if sys.stdout.isatty():
        banner_print()
    else:
        modern_colored_banner()