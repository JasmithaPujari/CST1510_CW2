import streamlit as st
from groq import Groq
import os
prompt = st.chat_input("Enter your prompt here:")
if "messages" not in st.session_state:
   st.session_state.messages = []

if prompt:
   st.session_state.messages.append({"role":"user","content":prompt})
   st.chat_message("user").write(prompt)
   client=Groq(api_key=os.getenv ("AI_API_KEY"))
   with st.spinner("Thinking..."):
        completion=client.chat.completions.create(
          model="openai/gpt-oss-120b",
          messages=st.session_state.messages,
       )
   reply = completion.choices[0].message.content
   st.session_state.messages.append({"role":"assistant","content":reply})
   st.chat_message("assistant").write(reply)j j 