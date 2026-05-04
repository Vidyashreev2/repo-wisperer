import streamlit as st
from components.utils import _load_css

_load_css()
def _render_header() -> None:
    """Render the fixed top header bar."""
    _load_css()
    # ── Project title ─────────────────────────────────────────────────────
    st.markdown(
        """
        <header class="sidebar-header">
            <h3>Repo Whisperer</h3>
        </header>
        <hr style="margin: 0.5rem 0 1rem 0; opacity: 0.2;"/>
        """,
        unsafe_allow_html=True,
    )


def app_header() -> None:
    _load_css()
    st.markdown(
        """
        <header class="custom-header">
           <h3>Repo Whisperer</h3>
        </header>
        """,
        unsafe_allow_html=True,
    )