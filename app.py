
import streamlit as st

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 My AI Chatbot")

st.write("Welcome! Ask me anything.")

user_input = st.chat_input("Type your message here...")

if user_input:
    st.chat_message("user").write(user_input)
