import streamlit as st

st.set_page_config(
    page_title="Smart AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 Smart AI Chatbot")

user_input = st.text_input("Type a message")

if st.button("Send"):

    if user_input:

        text = user_input.lower()

        if text in ["hi", "hello"]:
            reply = "👋 Hello Friend! How can I help you today?"

        elif "python" in text:
            reply = "🐍 Python is a powerful programming language used for AI, Web Development, Automation, and Data Science."

        elif "ai" in text:
            reply = "🤖 AI stands for Artificial Intelligence. It helps machines perform tasks that normally require human intelligence."

        else:
            reply = f"You said: {user_input}"

        st.session_state.messages.append(
            {"role": "user", "content": user_input}
        )

        st.session_state.messages.append(
            {"role": "bot", "content": reply}
        )

for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.write(f"🧑 You: {msg['content']}")

    else:
        st.write(f"🤖 Bot: {msg['content']}")