import streamlit as st

# Page Config
st.set_page_config(
    page_title="Research",
    page_icon="🔬"
)

# Title
st.title("🔬 Research Center")

st.write("Search and learn new technologies.")

# User Input
topic = st.text_input(
    "Enter Research Topic"
)

# Search Button
if st.button("Search"):

    if topic:

        google_link = f"https://www.google.com/search?q={topic}"

        youtube_link = f"https://www.youtube.com/results?search_query={topic}"

        st.success(f"Research Topic: {topic}")

        st.markdown("### 🔎 Google Search")

        st.write(google_link)

        st.markdown("### 🎥 YouTube Videos")

        st.write(youtube_link)

        st.markdown("### 📚 Information")

        st.write(
            f"{topic} is an interesting topic. "
            "Use Google and YouTube links above to learn more."
        )