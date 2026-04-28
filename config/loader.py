import os
import streamlit as st
import sys
import yaml

@st.cache_data
def get_config():
    base = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.getcwd()
    path = os.path.join(base, "config.yaml")

    if not os.path.exists(path):
        raise FileNotFoundError(f"config.yaml not found: {path}")

    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}