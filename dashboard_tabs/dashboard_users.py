import streamlit as st
import pandas as pd

def render():
    st.title("👥 User Engagement")

    u1, u2, u3 = st.columns(3)
    u1.metric("Active Users", "1,284", "+12%")
    u2.metric("New Signups", "342", "+5%")
    u3.metric("Retention Rate", "88%", "-2%")

    user_data = pd.DataFrame({
        'User': ['Alex Rivera', 'Sarah Chen', 'Mike Ross', 'Elena Gilbert', 'James Wilson'],
        'Status': ['Active', 'Active', 'Inactive', 'Active', 'Pending'],
        'Last Seen': ['2 mins ago', '1 hour ago', '2 days ago', 'Just now', '5 hours ago'],
        'Usage': ['High', 'Medium', 'Low', 'High', 'Low']
    })

    st.markdown("### Recent Activity")
    st.dataframe(user_data, use_container_width=True)

    st.markdown("""
    <div class='card'>
        <h4>User Feedback</h4>
        <p>"The AI integration is seamless and saves hours every day."</p>
    </div>
    """, unsafe_allow_html=True)
