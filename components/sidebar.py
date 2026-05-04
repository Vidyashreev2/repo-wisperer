import streamlit as st
from components.header import _render_header, app_header
from components.utils import _load_css

# ── Navigation map: label → file path (relative to project root) ──────────────
NAV_ROUTES = {
    "🏠 Home":       "app.py",
    "📊 Dashboard":  "pages/dashboard.py",
    "🤖 Chatbot":    "pages/chat.py",
}

_load_css()

def _render_sidebar(current_page: str) -> None:
    """
    Renders a multilevel sidebar nav using st.page_link() for smooth, 
    single-page transitions (no full page reload/flicker).
    """
    with st.sidebar:
        # ── Project title ──────────────────────────────────────────────────────
        _render_header()

        for label, page_file in NAV_ROUTES.items():
            # Main nav items -- native Streamlit page_link
            st.page_link(page_file, label=label, use_container_width=True)

def render_layout(current_page: str) -> None:
    """
    Call once at the top of each page (after st.set_page_config).

    Injects CSS, renders the fixed header, and renders the sidebar nav.

    Args:
        current_page: File path of the current page relative to project root,
                      e.g. ``"pages/dashboard.py"`` or ``"app.py"``.
    """
    _load_css()
    app_header()
    _render_sidebar(current_page)

