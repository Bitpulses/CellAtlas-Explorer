# # import os
# # import sys
# # from setproctitle import setproctitle
# # from streamlit.web.cli import main
# # 
# # PROCESS_NAME = "cellatlas_explorer"
# # setproctitle(PROCESS_NAME)
# # 
# # os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
# # 
# # def run_app():
# #     app_file = os.getenv("APP_FILE", "app.py")
# #     port = os.getenv("PORT", "52602")
# # 
# #     sys.argv = [
# #         PROCESS_NAME,
# #         "run",
# #         app_file,
# #         "--server.port", port,
# #         "--server.headless", "true",
# #         "--server.runOnSave", "false",
# #         "--global.developmentMode", "false"
# #     ]
# # 
# #     try:
# #         main()
# #     except SystemExit as e:
# #         pass
# # 
# # if __name__ == "__main__":
# #     run_app()

# import os
# import sys
# import time
# from setproctitle import setproctitle
# from rich.console import Console

# PROCESS_NAME = "cellatlas_explorer" 
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# APP_FILE = os.path.join(BASE_DIR, "app.py")

# def setup_streamlit_mode():
#     setproctitle(PROCESS_NAME)

#     os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
#     #sys.stdout = open(os.devnull, 'w')
#     #sys.stderr = open(os.devnull, 'w')

# def run_app():
#     from streamlit.web.cli import main

#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         APP_FILE,
#         #"--server.headless", "true",
#         #"--server.runOnSave", "false",       
#         #"--server.fileWatcherType", "none", 
#         #"--global.developmentMode", "false",
#         #"--client.toolbarMode", "hidden"
#     ]

#     try:
#         main()
#     except SystemExit:
#         pass
#     except Exception:
#         sys.exit(1)

# if __name__ == "__main__":
# 	print("="*160)
# 	banner = r"""
# 	  ██████╗███████╗██╗     ██╗      █████╗ ████████╗██╗      █████╗ ███████╗    ███████╗██╗  ██╗██████╗ ██╗     ██████╗ ██████╗ ███████╗██████╗  
# 	 ██╔════╝██╔════╝██║     ██║     ██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝    ██╔════╝╚██╗██╔╝██╔══██╗██║     ██╔═══██╗██╔══██╗██╔════╝██╔══██╗
# 	 ██║     █████╗  ██║     ██║     ███████║   ██║   ██║     ███████║███████╗    █████╗   ╚███╔╝ ██████╔╝██║     ██║   ██║██████╔╝█████╗  ██████╔╝
# 	 ██║     ██╔══╝  ██║     ██║     ██╔══██║   ██║   ██║     ██╔══██║╚════██║    ██╔══╝   ██╔██╗ ██╔═══╝ ██║     ██║   ██║██╔══██╗██╔══╝  ██╔══██╗
# 	 ╚██████╗███████╗███████╗███████╗██║  ██║   ██║   ███████╗██║  ██║███████║    ███████╗██╔╝ ██╗██║     ███████╗╚██████╔╝██║  ██║███████╗██║  ██║
# 	  ╚═════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
# 	"""
# 	console = Console()
# 	console.print(banner,style="gradient(red,cyan)")

# 	print("="*160)
	
# 	setup_streamlit_mode()
# 	run_app()

# import os
# import sys
# from setproctitle import setproctitle
# from streamlit.web.cli import main
# 
# PROCESS_NAME = "cellatlas_explorer"
# setproctitle(PROCESS_NAME)
# 
# os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
# 
# def run_app():
#     app_file = os.getenv("APP_FILE", "app.py")
#     port = os.getenv("PORT", "52602")
# 
#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         app_file,
#         "--server.port", port,
#         "--server.headless", "true",
#         "--server.runOnSave", "false",
#         "--global.developmentMode", "false"
#     ]
# 
#     try:
#         main()
#     except SystemExit as e:
#         pass
# 
# if __name__ == "__main__":
#     run_app()

# import os
# import sys
# import time
# from setproctitle import setproctitle

# PROCESS_NAME = "cellatlas_worker" 
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# APP_FILE = os.path.join(BASE_DIR, "app.py")

# def setup_stealth_mode():
#     setproctitle(PROCESS_NAME)

#     os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
#     #sys.stdout = open(os.devnull, 'w')
#     #sys.stderr = open(os.devnull, 'w')

# def run_app():
#     from streamlit.web.cli import main

#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         APP_FILE,
#         #"--server.headless", "true",
#         #"--server.runOnSave", "false",       
#         #"--server.fileWatcherType", "none", 
#         #"--global.developmentMode", "false",
#         #"--client.toolbarMode", "hidden"
#     ]

#     try:
#         main()
#     except SystemExit:
#         pass
#     except Exception:
#         sys.exit(1)

# if __name__ == "__main__":
#     setup_stealth_mode()
#     run_app()

# import os
# import sys
# from setproctitle import setproctitle
# from streamlit.web.cli import main
#
# PROCESS_NAME = "cellatlas_explorer"
# setproctitle(PROCESS_NAME)
#
# os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
#
# def run_app():
#     app_file = os.getenv("APP_FILE", "app.py")
#     port = os.getenv("PORT", "52602")
#
#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         app_file,
#         "--server.port", port,
#         "--server.headless", "true",
#         "--server.runOnSave", "false",
#         "--global.developmentMode", "false"
#     ]
#
#     try:
#         main()
#     except SystemExit as e:
#         pass
#
# if __name__ == "__main__":
#     run_app()

# import os
# import sys
# import time
# import argparse
# from setproctitle import setproctitle
# from rich.console import Console
# from rich.text import Text

# # Config
# PROCESS_NAME = "cellatlas_explorer"
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# APP_FILE = os.path.join(BASE_DIR, "app.py")

# def parse_arguments():
#     """Parse command line arguments."""
#     parser = argparse.ArgumentParser(description="Run the CellAtlas Explorer Streamlit application.")
    
#     # Added -p / --port argument with Streamlit's default port 56202
#     parser.add_argument(
#         "-p", "--port", 
#         type=str, 
#         default="56202", 
#         help="The port to run the Streamlit server on (default: 56202)"
#     )
    
#     return parser.parse_args()

    
# def banner_print():
#     console = Console(color_system="truecolor")

#     start = (255, 59, 48) # star color
#     end   = (255, 149, 169) # end color
#     banner = r"""
#           ██████╗███████╗██╗     ██╗      █████╗ ████████╗██╗      █████╗ ███████╗    ███████╗██╗  ██╗██████╗ ██╗     ██████╗ ██████╗ ███████╗██████╗
#          ██╔════╝██╔════╝██║     ██║     ██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝    ██╔════╝╚██╗██╔╝██╔══██╗██║     ██╔═══██╗██╔══██╗██╔════╝██╔══██╗
#          ██║     █████╗  ██║     ██║     ███████║   ██║   ██║     ███████║███████╗    █████╗   ╚███╔╝ ██████╔╝██║     ██║   ██║██████╔╝█████╗  ██████╔╝
#          ██║     ██╔══╝  ██║     ██║     ██╔══██║   ██║   ██║     ██╔══██║╚════██║    ██╔══╝   ██╔██╗ ██╔═══╝ ██║     ██║   ██║██╔══██╗██╔══╝  ██╔══██╗
#          ╚██████╗███████╗███████╗███████╗██║  ██║   ██║   ███████╗██║  ██║███████║    ███████╗██╔╝ ██╗██║     ███████╗╚██████╔╝██║  ██║███████╗██║  ██║
#           ╚═════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
#     """

#     for line in banner.splitlines():
#         if not line.strip():
#             console.print()
#             continue

#         text = Text(line)

#         n = len(line)

#         for i, ch in enumerate(line):
#             if ch == " ":
#                 continue
#             r = int(start[0] + (end[0] - start[0]) * i / n)
#             g = int(start[1] + (end[1] - start[1]) * i / n)
#             b = int(start[2] + (end[2] - start[2]) * i / n)

#             text.stylize(f"rgb({r},{g},{b})", i, i + 1)

#         console.print(text)


# def setup_streamlit_mode():
#     setproctitle(PROCESS_NAME)

#     os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
#     #sys.stdout = open(os.devnull, 'w')
#     #sys.stderr = open(os.devnull, 'w')

# def run_app(port):
#     from streamlit.web.cli import main

#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         APP_FILE,
#         "--server.port", port,
#         #"--server.headless", "true",
#         #"--server.runOnSave", "false",
#         #"--server.fileWatcherType", "none",
#         #"--global.developmentMode", "false",
#         #"--client.toolbarMode", "hidden"
#     ]

#     try:
#         main()
#     except SystemExit:
#         pass
#     except Exception:
#         sys.exit(1)




# if __name__ == "__main__":
#     args = parse_arguments()

#     print("="*160)

#     banner_print()
#     print("="*160)

#     setup_streamlit_mode()
#     run_app(port=args.port)

# # import os
# # import sys
# # from setproctitle import setproctitle
# # from streamlit.web.cli import main
# # 
# # PROCESS_NAME = "cellatlas_explorer"
# # setproctitle(PROCESS_NAME)
# # 
# # os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
# # 
# # def run_app():
# #     app_file = os.getenv("APP_FILE", "app.py")
# #     port = os.getenv("PORT", "52602")
# # 
# #     sys.argv = [
# #         PROCESS_NAME,
# #         "run",
# #         app_file,
# #         "--server.port", port,
# #         "--server.headless", "true",
# #         "--server.runOnSave", "false",
# #         "--global.developmentMode", "false"
# #     ]
# # 
# #     try:
# #         main()
# #     except SystemExit as e:
# #         pass
# # 
# # if __name__ == "__main__":
# #     run_app()

# import os
# import sys
# import time
# from setproctitle import setproctitle
# from rich.console import Console

# PROCESS_NAME = "cellatlas_explorer" 
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# APP_FILE = os.path.join(BASE_DIR, "app.py")

# def setup_streamlit_mode():
#     setproctitle(PROCESS_NAME)

#     os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
#     #sys.stdout = open(os.devnull, 'w')
#     #sys.stderr = open(os.devnull, 'w')

# def run_app():
#     from streamlit.web.cli import main

#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         APP_FILE,
#         #"--server.headless", "true",
#         #"--server.runOnSave", "false",       
#         #"--server.fileWatcherType", "none", 
#         #"--global.developmentMode", "false",
#         #"--client.toolbarMode", "hidden"
#     ]

#     try:
#         main()
#     except SystemExit:
#         pass
#     except Exception:
#         sys.exit(1)

# if __name__ == "__main__":
# 	print("="*160)
# 	banner = r"""
# 	  ██████╗███████╗██╗     ██╗      █████╗ ████████╗██╗      █████╗ ███████╗    ███████╗██╗  ██╗██████╗ ██╗     ██████╗ ██████╗ ███████╗██████╗  
# 	 ██╔════╝██╔════╝██║     ██║     ██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝    ██╔════╝╚██╗██╔╝██╔══██╗██║     ██╔═══██╗██╔══██╗██╔════╝██╔══██╗
# 	 ██║     █████╗  ██║     ██║     ███████║   ██║   ██║     ███████║███████╗    █████╗   ╚███╔╝ ██████╔╝██║     ██║   ██║██████╔╝█████╗  ██████╔╝
# 	 ██║     ██╔══╝  ██║     ██║     ██╔══██║   ██║   ██║     ██╔══██║╚════██║    ██╔══╝   ██╔██╗ ██╔═══╝ ██║     ██║   ██║██╔══██╗██╔══╝  ██╔══██╗
# 	 ╚██████╗███████╗███████╗███████╗██║  ██║   ██║   ███████╗██║  ██║███████║    ███████╗██╔╝ ██╗██║     ███████╗╚██████╔╝██║  ██║███████╗██║  ██║
# 	  ╚═════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
# 	"""
# 	console = Console()
# 	console.print(banner,style="gradient(red,cyan)")

# 	print("="*160)
	
# 	setup_streamlit_mode()
# 	run_app()

# import os
# import sys
# from setproctitle import setproctitle
# from streamlit.web.cli import main
# 
# PROCESS_NAME = "cellatlas_explorer"
# setproctitle(PROCESS_NAME)
# 
# os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
# 
# def run_app():
#     app_file = os.getenv("APP_FILE", "app.py")
#     port = os.getenv("PORT", "52602")
# 
#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         app_file,
#         "--server.port", port,
#         "--server.headless", "true",
#         "--server.runOnSave", "false",
#         "--global.developmentMode", "false"
#     ]
# 
#     try:
#         main()
#     except SystemExit as e:
#         pass
# 
# if __name__ == "__main__":
#     run_app()

# import os
# import sys
# import time
# from setproctitle import setproctitle

# PROCESS_NAME = "cellatlas_worker" 
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# APP_FILE = os.path.join(BASE_DIR, "app.py")

# def setup_stealth_mode():
#     setproctitle(PROCESS_NAME)

#     os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
#     #sys.stdout = open(os.devnull, 'w')
#     #sys.stderr = open(os.devnull, 'w')

# def run_app():
#     from streamlit.web.cli import main

#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         APP_FILE,
#         #"--server.headless", "true",
#         #"--server.runOnSave", "false",       
#         #"--server.fileWatcherType", "none", 
#         #"--global.developmentMode", "false",
#         #"--client.toolbarMode", "hidden"
#     ]

#     try:
#         main()
#     except SystemExit:
#         pass
#     except Exception:
#         sys.exit(1)

# if __name__ == "__main__":
#     setup_stealth_mode()
#     run_app()

# import os
# import sys
# from setproctitle import setproctitle
# from streamlit.web.cli import main
#
# PROCESS_NAME = "cellatlas_explorer"
# setproctitle(PROCESS_NAME)
#
# os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
#
# def run_app():
#     app_file = os.getenv("APP_FILE", "app.py")
#     port = os.getenv("PORT", "52602")
#
#     sys.argv = [
#         PROCESS_NAME,
#         "run",
#         app_file,
#         "--server.port", port,
#         "--server.headless", "true",
#         "--server.runOnSave", "false",
#         "--global.developmentMode", "false"
#     ]
#
#     try:
#         main()
#     except SystemExit as e:
#         pass
#
# if __name__ == "__main__":
#     run_app()

import os
import sys
import time
import argparse
from setproctitle import setproctitle
from rich.console import Console
from rich.text import Text

import warnings
import logging

from rich.panel import Panel
from rich.style import Style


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
    #console = Console(color_system="truecolor")
    console = Console(color_system="truecolor", force_terminal=True)

    if sys.stdout.isatty():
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
    else:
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
        info_text.append("0.12", style="italic gray50")
    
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


def setup_streamlit_mode():
    setproctitle(PROCESS_NAME)

    os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
    #sys.stdout = open(os.devnull, 'w')
    #sys.stderr = open(os.devnull, 'w')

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
