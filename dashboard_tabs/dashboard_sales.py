import streamlit as st

def render():
    st.markdown("<div class='dashboard-main'>", unsafe_allow_html=True)

    st.title("📈 Sales Metrics")
    st.markdown("---")

    st.info("This is the **Sales Metrics** section. Track commits, pull requests, and code contribution trends here.")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("🔀 Pull Requests")
            st.metric("Open PRs", "—", help="Fetch insights to load data")
            st.metric("Merged PRs", "—", help="Fetch insights to load data")

    with col2:
        with st.container(border=True):
            st.subheader("🐛 Issues")
            st.metric("Open Issues", "—", help="Fetch insights to load data")
            st.metric("Closed Issues", "—", help="Fetch insights to load data")

    st.markdown("---")

    with st.container(border=True):
        st.subheader("📅 Commit Activity")
        st.bar_chart({"Weekly Commits": [4, 7, 3, 9, 6, 12, 8]})

    st.markdown("</div>", unsafe_allow_html=True)
