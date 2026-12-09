import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

# Page configuration
st.set_page_config(
    page_title="AI Intelligent Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Intelligent Chatbot")
st.caption("Powered by Groq AI")

# Check API key
if not API_KEY:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()

# Connect to Groq
client = Groq(api_key=API_KEY)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Chat Settings")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    chat_text = "\n\n".join(
        f"{m['role']}: {m['content']}"
        for m in st.session_state.messages
    )

    st.download_button(
        "📥 Download Conversation",
        data=chat_text or "No conversation yet.",
        file_name="chat_history.txt"
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):

            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a friendly and helpful AI chatbot. "
                                "Answer clearly and politely. "
                                "Respond in the language used by the user."
                            )
                        }
                    ] + st.session_state.messages
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"API Error: {e}")