import streamlit as st
import base64

@st.cache_data
def get_base64(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_bg(png_file):
    bin_str = get_base64(png_file)
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: linear-gradient(rgba(13, 9, 39, 0.60),rgba(13, 9, 39, 0.60)), url("data:image/png;base64,{bin_str}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


@st.cache_data
def _get_css() -> str:
    """Read the CSS file once and cache it."""
    with open("assets/styles.css", encoding="utf-8") as f:
        return f.read()

def _load_css() -> None:
    """Inject global stylesheet into the page."""
    st.markdown(f"<style>{_get_css()}</style>", unsafe_allow_html=True)