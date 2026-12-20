
import streamlit as st
from google import genai

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 My AI Chatbot")
st.caption("Powered by Google Gemini AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

try:
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask me anything...")

    if prompt:
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        history = "\n".join(
            f'{m["role"]}: {m["content"]}'
            for m in st.session_state.messages
        )

        with st.chat_message("assistant"):
            with st.spinner("Gemini is thinking..."):
                response = client.interactions.create(
                    model="gemini-3.8-flash",
                    input=history
                )
                answer = response.output_text
                st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

except Exception as e:
    st.error(f"Error: {e}")
