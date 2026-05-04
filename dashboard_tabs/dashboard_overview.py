import streamlit as st

def render():
    st.title("📊 Repository Intelligence")
    col1, col2, col3, col4 = st.columns(4)

    insights = st.session_state.get("insights", {
        "total_commits": 1250,
        "total_contributors": 12,
        "active_branch": "main",
        "last_commit": "2024-04-30"
    })

    col1.metric("Total Commits", insights['total_commits'])
    col2.metric("Contributors", insights['total_contributors'])
    col3.metric("Active Branch", insights['active_branch'])
    col4.metric("Last Updated", insights['last_commit'])

    with st.expander("📦 Repository Metadata", expanded=True):
        c1, c2 = st.columns(2)
        c1.markdown(f"**Name:** `{st.session_state.get('repo_name', 'code-wisperer-1')}`")
        c1.markdown(f"**Owner:** `{st.session_state.get('repo_owner', 'Admin')}`")
        c2.markdown(f"**Description:** {st.session_state.get('repo_description', 'Advanced Agentic Coding Assistant')}")

    # Professional Chat Sticker
    st.markdown('<div class="chat-sticker-container">', unsafe_allow_html=True)
    st.page_link("pages/chat.py", label="Chat with Repo Whisperer")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("""
        <p style='text-align: center; color: rgba(255,255,255,0.4); font-size: 0.8rem; margin-top: -10px;'>
            Ask questions about your codebase, get architectural insights, or debug issues instantly.
        </p>
    """, unsafe_allow_html=True)
