"""Download page module"""
import streamlit as st


@st.fragment
def render():
    st.title("📥 Download")

    st.button("Download Core Atlas")
