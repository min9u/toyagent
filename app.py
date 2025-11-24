import os
import streamlit as st
from dotenv import load_dotenv
load_dotenv()


from agent import run_agent

st.set_page_config(page_title="Toy Agent", page_icon="🤖")
st.title("🤖 Toy LLM Agent (LangChain)")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render past turns
for role, content in st.session_state.messages:
    with st.chat_message(role):
        st.markdown(content)

# Input box
prompt = st.chat_input("Ask me to research, search, or run quick code…")
if prompt:
    st.session_state.messages.append(("user", prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = run_agent(prompt)
            except Exception as e:
                answer = f"Error: {type(e).__name__}: {e}"

        st.markdown(answer)
        st.session_state.messages.append(("assistant", answer))
