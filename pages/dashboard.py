import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu
from components.sidebar import render_layout
from dashboard_tabs import overview_tab, analytics_tab, users_tab

# =======================
# PAGE CONFIG
# =======================
st.set_page_config(
    page_title="Repo Whisperer | Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Layout (includes CSS and Sidebar)
render_layout(current_page="pages/dashboard.py")

# Spacer for fixed header
st.markdown("<div style='height: 60px;'></div>", unsafe_allow_html=True)



# =======================
# TOP NAVBAR (TABS)
# =======================
with st.spinner("Loading dashboard..."):
    st.markdown('<div class="dashboard-header">', unsafe_allow_html=True)
    selected = option_menu(
        menu_title=None,
        options=["Overview", "Analytics", "Users"],
        icons=["bar-chart", "currency-dollar", "people"],
        orientation="horizontal",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#6366f1", "font-size": "18px"}, 
            "nav-link": {"font-size": "14px", "text-align": "center", "margin":"0px", "--hover-color": "rgba(255,255,255,0.05)"},
            "nav-link-selected": {"background": "linear-gradient(180deg, #008cdd7c 0%, transparent 100%)", "border-bottom": "2px solid #6366f1"},
        }
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # Add spacing to compensate for fixed/sticky headers
    st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)

    # =======================
    if selected == "Overview":
        overview_tab()
        
    # =======================
    # ANALYTICS
    # =======================
    elif selected == "Analytics":
        analytics_tab()

    # =======================
    # USERS
    # =======================
    elif selected == "Users":
        users_tab()