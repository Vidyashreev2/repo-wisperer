import streamlit as st

import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from components.sidebar import render_layout

st.set_page_config(
    page_title="Repo Whisperer",
    layout="wide",
    initial_sidebar_state="expanded"
)

render_layout(current_page="pages/chat.py")

async def get_repo_data(prompt):
    print("Starting MCP client...")
    client = MultiServerMCPClient(
        {
            "gitnexus": {
                "transport": "stdio",
                "command": "npx",
                "args": ["-y", "gitnexus", "mcp"]
            }
        }
    )
    print("MCP client started...")

    tools = await client.get_tools()
    print("Tools fetched...")
 
    client = ChatNVIDIA(
        model="meta/llama-3.1-70b-instruct",
        api_key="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", 
        temperature=0.2,
        top_p=0.7,
        max_completion_tokens=1024,
    )   

    agent = create_agent(
        client,   # or claude
        tools
    )
    print("Agent created...")

    system_prompt = """
    You are a helpful assistant. Use temp_repo as the repository name.
    """

    result = await agent.ainvoke({
        "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]
    })
    print("Result fetched...")

    return result['messages'][-1].content



if "messages" not in st.session_state:
    st.session_state.messages = []

# Main Chat UI
st.markdown('<div class="fade-in">', unsafe_allow_html=True)

# Chat container with improved styling
chat_container = st.container()

with chat_container:
    for msg in st.session_state.messages:
        is_user = msg["role"] == "user"
        role_class = "user-message" if is_user else "assistant-message"
        container_class = "user-container" if is_user else "assistant-container"
        avatar_icon = "👤" if is_user else "🤖"
        avatar_class = "user-avatar" if is_user else "assistant-avatar"
        
        st.markdown(f"""
            <div class="chat-message-container {container_class}">
                <div class="chat-avatar {avatar_class}">
                    {avatar_icon}
                </div>
                <div class="{role_class}">
                    {msg["content"]}
                </div>
            </div>
        """, unsafe_allow_html=True)

# Add some bottom padding so input doesn't overlap messages
st.markdown("<div style='margin-bottom: 100px;'></div>", unsafe_allow_html=True)

# Fixed input at bottom
if prompt := st.chat_input("Ask about your code..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Immediate rerun to show user message
    st.rerun()

# Handle AI Response if last message is from user
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    user_prompt = st.session_state.messages[-1]["content"]
    with st.spinner("Whispering to the repo..."):
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        
        retrieved = loop.run_until_complete(get_repo_data(user_prompt))
        st.session_state.messages.append({"role": "assistant", "content": retrieved})
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)