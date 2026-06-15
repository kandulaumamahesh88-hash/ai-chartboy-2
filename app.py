import streamlit as st
import speech_recognition as sr
import json
import os

from utils.chat_logic import (
    build_welcome_message,
    get_bot_reply,
    get_suggested_prompts,
    save_chat_history,
)

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Smart AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
background-image: url("https://images.unsplash.com/photo-1677442136019-21780ecad995");
background-size: cover;
background-position: center;
background-repeat: no-repeat;
}

[data-testid="stHeader"]{
background: rgba(0,0,0,0);
}

.main-title{
text-align:center;
font-size:45px;
font-weight:bold;
color:white;
}

.sub-title{
text-align:center;
font-size:20px;
color:white;
margin-bottom:20px;
}

.user-box{
background:#007bff;
padding:15px;
border-radius:15px;
margin:10px;
color:white;
text-align:right;
font-size:18px;
}

.bot-box{
background:#28a745;
padding:15px;
border-radius:15px;
margin:10px;
color:white;
text-align:left;
font-size:18px;
}

.sidebar-box{
background:rgba(255,255,255,0.1);
padding:10px;
border-radius:10px;
margin-bottom:10px;
color:white;
}

.welcome-card{
background:rgba(255,255,255,0.14);
border:1px solid rgba(255,255,255,0.2);
padding:16px;
border-radius:16px;
margin-bottom:18px;
color:white;
}

.prompt-pill{
background:rgba(0,123,255,0.2);
border:1px solid rgba(0,123,255,0.35);
border-radius:999px;
padding:6px 10px;
margin:4px 0;
display:inline-block;
color:#e8f1ff;
}

</style>
""", unsafe_allow_html=True)

# =========================
# SESSION STATE
# =========================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "messages" not in st.session_state:
    st.session_state.messages = []

if "recent_searches" not in st.session_state:
    st.session_state.recent_searches = []

# =========================
# USER FILE
# =========================

USER_FILE = "users.json"

if not os.path.exists(USER_FILE):
    with open(USER_FILE, "w") as file:
        json.dump({}, file)

with open(USER_FILE, "r") as file:
    users = json.load(file)

# =========================
# LOGIN / SIGNUP
# =========================

if not st.session_state.logged_in:

    st.title("🔐 Login / Signup")

    option = st.selectbox(
        "Choose Option",
        ["Login", "Signup"]
    )

    username = st.text_input("👤 Username")

    password = st.text_input(
        "🔑 Password",
        type="password"
    )

    # SIGNUP
    if option == "Signup":

        if st.button("Create Account"):

            if username in users:

                st.error("User already exists")

            else:

                users[username] = password

                with open(USER_FILE, "w") as file:
                    json.dump(users, file)

                st.success("Account Created")

    # LOGIN
    else:

        if st.button("Login"):

            if username in users and users[username] == password:

                st.session_state.logged_in = True

                st.session_state.username = username

                st.success("Login Successful")

                st.rerun()

            else:

                st.error("Invalid Username or Password")

# =========================
# MAIN CHATBOT
# =========================

else:

    # =====================
    # RIGHT SIDEBAR
    # =====================

    with st.sidebar:

        st.markdown("## ⚙ MENU")

        st.markdown(f"""
<div class='sidebar-box'>
👤 User: {st.session_state.username}
</div>
""", unsafe_allow_html=True)

        if st.button("🆕 New Chat"):

            st.session_state.messages = []

            st.session_state.recent_searches = []

            st.rerun()

        st.button("🔬 Research")

        st.button("📚 Project Library")

        st.button("📱 Apps")

        st.button("📤 Share")

        st.button("⭐ Upgrade")

        st.markdown("## 🕘 Recent Searches")

        for item in st.session_state.recent_searches[-5:]:

            st.write("🔎", item)

        if st.button("🚪 Logout"):

            st.session_state.logged_in = False

            st.rerun()

    # =====================
    # TITLE
    # =====================

    st.markdown(
        "<div class='main-title'>🤖 Smart AI Chatbot</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='sub-title'>🎤 Talk Like a Friend</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
<div class='welcome-card'>
<h3>✨ Welcome back, {st.session_state.username.title()}</h3>
<p>{build_welcome_message(st.session_state.username)}</p>
<p><strong>Try one of these:</strong></p>
<div>
{''.join(f"<span class='prompt-pill'>{prompt}</span>" for prompt in get_suggested_prompts())}
</div>
</div>
""",
        unsafe_allow_html=True,
    )

    # =====================
    # VOICE INPUT
    # =====================

    if st.button("🎤 Speak"):

        recognizer = sr.Recognizer()

        try:

            with sr.Microphone() as source:

                st.info("Listening...")

                audio = recognizer.listen(source)

                voice_text = recognizer.recognize_google(audio)

                st.success(f"You Said: {voice_text}")

                user_input = voice_text

        except:

            st.error("Voice not recognized")

            user_input = ""

    else:

        user_input = st.text_input(
            "💬 Type your message..."
        )

    # =====================
    # SEND BUTTON
    # =====================

    if st.button("🚀 Send"):

        if user_input:

            st.session_state.recent_searches.append(user_input)

            response = get_bot_reply(user_input, st.session_state.username)
            answer = response["answer"]
            google_link = response["google_link"]
            youtube_link = response["youtube_link"]

            bot_reply = f"""
━━━━━━━━━━━━━━━

📚 Smart Information:

{answer}

━━━━━━━━━━━━━━━

🔎 Google Search:
{google_link}

━━━━━━━━━━━━━━━

🎥 YouTube Videos:
{youtube_link}

━━━━━━━━━━━━━━━
"""

            st.session_state.messages.append({
                "role": "user",
                "content": user_input
            })

            st.session_state.messages.append({
                "role": "bot",
                "content": bot_reply
            })

            save_chat_history(user_input, answer)

    # =====================
    # DISPLAY CHAT
    # =====================

    for msg in st.session_state.messages:

        if msg["role"] == "user":

            st.markdown(
                f"""
<div class='user-box'>
🧑 {msg['content']}
</div>
""",
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f"""
<div class='bot-box'>
🤖 {msg['content']}
</div>
""",
                unsafe_allow_html=True
            )

    # =====================
    # FOOTER
    # =====================

    st.markdown("""
<div style='text-align:center;
margin-top:30px;
color:white;
font-size:20px;'>

🚀 Smart AI Chatbot | Python + Streamlit

</div>
""", unsafe_allow_html=True)