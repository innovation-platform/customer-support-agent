import streamlit as st
from agent import groq_agent
if "messages" not in st.session_state:
    st.session_state.messages = []

print(st.session_state.messages)

for message in st.session_state.messages:
    if(message['role'] == 'user' or message['role'] == 'assistant' and message['content']!=""):
        with st.chat_message(message['role']):
            st.write(message['content'])

prompt=st.chat_input("Enter your message")
if(prompt):
    st.session_state.messages.append({"role":"user","content":prompt})
    with st.chat_message("user"):
        st.write(prompt)
    response=groq_agent(st.session_state.messages)
    with st.chat_message("assistant"):
        st.write(response)

        





