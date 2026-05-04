import streamlit as st
import subprocess
from git import Repo
import os
import shutil
from components.header import _load_css
from components.utils import set_bg

# ---------- Page Config ----------
st.set_page_config(
    page_title="Repo Whisperer",
    layout="wide",
    initial_sidebar_state="collapsed"
)
# Hide sidebar completely
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none !important;

}
[data-testid="stSidebarNav"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

# Apply background
set_bg(r"assets/images/background.jpg")
_load_css()




def run_pipeline(repo_url):
    temp_dir = "./temp_repo"
    st.session_state.temp_dir = temp_dir
    if os.path.exists(temp_dir): shutil.rmtree(temp_dir)
    with st.spinner(" Extracting Repository..."):
        Repo.clone_from(repo_url, temp_dir)

    # run gitnexus analyze
    with  st.spinner("Analyzing Repository..."):
        subprocess.run(["npx", "--y", "gitnexus", "analyze"], cwd=temp_dir)
        st.session_state.repo_name = os.path.basename(repo_url.rstrip('/'))
        st.session_state.repo_owner = repo_url.split('/')[-2] if '/' in repo_url else "Unknown"
        readme_path = os.path.join(temp_dir, "README.md")
        if os.path.exists(readme_path):
            with open(readme_path, "r", encoding="utf-8") as f:
                st.session_state.repo_description = f.read(100) + "..."
        else:
            st.session_state.repo_description = "No description provided."
        st.session_state.processing_complete = True


# ---------- App Content ----------

# Spacer to prevent content from hiding under the fixed header


# Use columns to center the content horizontally
col1, col2, col3 = st.columns([0.5, 3, 0.5])

with col2:
    st.markdown("<h1 class='main-title'>Repo Whisperer</h1>", unsafe_allow_html=True)
    st.markdown("<h4 class='main-subtitle'>AI-Powered Repository Intelligence & Graph Analysis</h4>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='description-container'>
        <p class='description-text'>
            Repo Whisperer delivers deep repository intelligence beyond traditional metrics. 
            By combining knowledge graph extraction with advanced AI, it identifies critical system components 
            and prioritizes refactoring through <b>Structural Impact Radius</b> and <b>Criticality Index</b>. 
            The result is faster onboarding, reduced engineering overhead, and a transparent view of technical health.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<p class="cta-text">Provide your GitHub repository URL to begin analysis.</p>', unsafe_allow_html=True)
    if "repo_url" not in st.session_state:
        st.session_state.repo_url = ""
        
    repo_url = st.text_input("GitHub URL", 
        value=st.session_state.repo_url, 
        key="input_repo_url",
        label_visibility="collapsed",
        placeholder="https://github.com/...")
    st.session_state.repo_url = repo_url

    # Center the button as well
    btn_col1, btn_col2, btn_col3 = st.columns([1, 2, 1])
    with btn_col2:
        if st.button("🚀 Start Extraction", use_container_width=True, type="primary"):
            if repo_url:
                # run_pipeline(repo_url) # Uncomment when ready for real extraction
                st.session_state.processing_complete = True
                st.success("Extraction complete! Redirecting...")
                st.switch_page("pages/dashboard.py")
            else:
                st.warning("Please enter a valid GitHub URL.")


