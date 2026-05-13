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
from setproctitle import setproctitle

PROCESS_NAME = "cellatlas_worker" 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APP_FILE = os.path.join(BASE_DIR, "app.py")

def setup_stealth_mode():
    setproctitle(PROCESS_NAME)

    os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
    #sys.stdout = open(os.devnull, 'w')
    #sys.stderr = open(os.devnull, 'w')

def run_app():
    from streamlit.web.cli import main

    sys.argv = [
        PROCESS_NAME,
        "run",
        APP_FILE,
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
    setup_stealth_mode()
    run_app()
