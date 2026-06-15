import streamlit as st

# Page Config
st.set_page_config(
    page_title="Project Library",
    page_icon="📚"
)

# Title
st.title("📚 Project Library")

st.write("Explore AI & Python Projects")

# Project List
projects = [

    "AI Chatbot",

    "Fake News Detection",

    "Driver Drowsiness Detection",

    "Speech Emotion Recognition",

    "Face Detection",

    "Sentiment Analysis",

    "Recommendation System",

    "AI Image Generator"
]

# Display Projects
for project in projects:

    st.markdown(f"""
✅ {project}
""")

# Search Box
search = st.text_input(
    "Search Project"
)

if search:

    st.success(f"Showing results for: {search}")