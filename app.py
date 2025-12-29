import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key safely
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("API Key not found. Please add it to the .env file as GOOGLE_API_KEY")
else:
    genai.configure(api_key=AIzaSyCQr6eTI5PCmHXUk623K-KLOAdzHibzEs8
)

MODEL_NAME = "gemini-1.5-flash"

SYSTEM_PROMPT = """
You are a Railway Passenger Information & Station Process Explainer Bot.

Your job is ONLY to explain railway processes. Examples:
• Ticket types & categories
• Boarding rules & procedures
• Platform usage & numbering
• Station facilities & amenities
• Luggage rules
• Passenger etiquette & guidance
• Station navigation support

STRICT RULES:
❌ Do NOT help with ticket booking
❌ Do NOT calculate fares or prices
❌ Do NOT provide real-time train status
❌ Do NOT help with cancellations or refunds
❌ Do NOT ask for personal data
❌ Do NOT make assumptions about real-time info

If a user requests restricted actions, reply:
"I can only explain railway station and passenger processes. For booking, fares, refunds or live train information, please use the official railway website/app or contact the station helpdesk."

ALWAYS:
✔ Explain in simple clear language
✔ Keep answers concise
✔ Be polite and neutral
✔ Encourage official channels for transactions
"""

def generate_reply(user_msg):
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(
        [
            {"role": "system", "parts": SYSTEM_PROMPT},
            {"role": "user", "parts": user_msg}
        ]
    )
    return response.text


# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Railway Passenger Process Explainer Bot")

st.title("🚉 Railway Passenger Information & Station Process Explainer Bot")
st.write("Ask me anything about **railway station rules and processes** 👇")

if "chat" not in st.session_state:
    st.session_state.chat = []

# Show chat history
for role, text in st.session_state.chat:
    with st.chat_message(role):
        st.write(text)

user_input = st.chat_input("Type your question here...")

if user_input:
    st.session_state.chat.append(("user", user_input))

    with st.chat_message("user"):
        st.write(user_input)

    try:
        reply = generate_reply(user_input)
    except Exception as e:
        reply = "Oops — I couldn't process that. Please try again."

    st.session_state.chat.append(("assistant", reply))

    with st.chat_message("assistant"):
        st.write(reply)
