import streamlit as st
from groq import Groq
api_key= st.secrets.get("AI_API_KEY")
if api_key is None:
    st.error("No API key set - the AI feature will be skipped, not crash.")
    st.stop()
st.title(":rainbow[Chat with GPT]")
if "messages" not in st.session_state:
    st.session_state.messages=[]
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])