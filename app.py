
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Gemini API key missing. Check your .env file.")
    st.stop()

# Connect Gemini
client = genai.Client(api_key=API_KEY)

# Page setup
st.set_page_config(
    page_title="Customer Support AI",
    page_icon="🤖"
)

st.title("🤖 AI Customer Support")
st.write("Welcome! How can I help you today?")

# AI instructions
SYSTEM_PROMPT = """
You are a professional customer support assistant.

- Reply politely.
- Understand English and Roman Urdu.
- Answer product-related questions.
- Explain delivery and refund policies.
- Never invent product prices or order status.
- If you don't know something, say so.
"""

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Get customer message
user_input = st.chat_input("Type your question...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                history = []

                for msg in st.session_state.messages:
                    history.append({
                        "role": (
                            "user"
                            if msg["role"] == "user"
                            else "model"
                        ),
                        "parts": [{"text": msg["content"]}]
                    })

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=history,
                    config={
                        "system_instruction": SYSTEM_PROMPT
                    }
                )

                answer = response.text

                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
