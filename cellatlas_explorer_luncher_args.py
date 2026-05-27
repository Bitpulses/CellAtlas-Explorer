import os
import sys
import argparse
import warnings
import logging


from setproctitle import setproctitle
from rich.console import Console
from rich.text import Text

# Config
PROCESS_NAME = "cellatlas_explorer"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APP_FILE = os.path.join(BASE_DIR, "app.py")


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Run the CellAtlas Explorer Streamlit application.")
    
    # Added -p / --port argument with Streamlit's default port 56202
    parser.add_argument(
        "-p", "--port", 
        type=str, 
        default="56202", 
        help="The port to run the Streamlit server on (default: 56202)"
    )
    
    return parser.parse_args()

def banner_print():
    console = Console(color_system="truecolor")

    start = (255, 59, 48) # star color
    end   = (255, 149, 169) # end color
    banner = r"""
          ██████╗███████╗██╗     ██╗      █████╗ ████████╗██╗      █████╗ ███████╗    ███████╗██╗  ██╗██████╗ ██╗     ██████╗ ██████╗ ███████╗██████╗
         ██╔════╝██╔════╝██║     ██║     ██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝    ██╔════╝╚██╗██╔╝██╔══██╗██║     ██╔═══██╗██╔══██╗██╔════╝██╔══██╗
         ██║     █████╗  ██║     ██║     ███████║   ██║   ██║     ███████║███████╗    █████╗   ╚███╔╝ ██████╔╝██║     ██║   ██║██████╔╝█████╗  ██████╔╝
         ██║     ██╔══╝  ██║     ██║     ██╔══██║   ██║   ██║     ██╔══██║╚════██║    ██╔══╝   ██╔██╗ ██╔═══╝ ██║     ██║   ██║██╔══██╗██╔══╝  ██╔══██╗
         ╚██████╗███████╗███████╗███████╗██║  ██║   ██║   ███████╗██║  ██║███████║    ███████╗██╔╝ ██╗██║     ███████╗╚██████╔╝██║  ██║███████╗██║  ██║
          ╚═════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
    """

    for line in banner.splitlines():
        if not line.strip():
            console.print()
            continue

        text = Text(line)

        n = len(line)

        for i, ch in enumerate(line):
            if ch == " ":
                continue
            r = int(start[0] + (end[0] - start[0]) * i / n)
            g = int(start[1] + (end[1] - start[1]) * i / n)
            b = int(start[2] + (end[2] - start[2]) * i / n)

            text.stylize(f"rgb({r},{g},{b})", i, i + 1)

        console.print(text)


def setup_streamlit_mode():
    """Configure process title and environment variables."""
    setproctitle(PROCESS_NAME)

    os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"

    # Silence all underlying Python warnings (Pandas, NumPy, etc.) via env vars.
    # This ensures that scripts secondary-loaded by Streamlit CLI inherit this rule,
    # completely preventing source code paths from being exposed in FutureWarnings.
    os.environ["PYTHONWARNINGS"] = "ignore"

    # Fallback active-process warning filter (Double Insurance)
    warnings.filterwarnings("ignore")

    # Closing all loging info
    logging.disable(logging.CRITICAL)

        # All to devnull
    # sys.stdout = open(os.devnull, 'w')
    # sys.stderr = open(os.devnull, 'w')

def run_app(port):
    from streamlit.web.cli import main

    sys.argv = [
        PROCESS_NAME,
        "run",
        APP_FILE,
        "--server.port", port,
        #"--server.headless", "true",
        #"--server.runOnSave", "false",
        #"--server.fileWatcherType", "none",
        #"--global.developmentMode", "false",
        #"--client.toolbarMode", "hidden"
    ]

    try:
        main()
    except SystemExit:
        pass
    except Exception:
        sys.exit(1)




if __name__ == "__main__":
	args = parse_arguments()

	print("="*160)
	banner_print()
	print("="*160)
	
	setup_streamlit_mode()
	run_app(port=args.port)
