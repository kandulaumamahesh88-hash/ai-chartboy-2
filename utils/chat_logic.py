from urllib.parse import quote_plus

from utils.memory import save_chat


def build_welcome_message(username: str) -> str:
    name = (username or "friend").strip().title()
    return (
        f"Welcome back, {name}! Your AI assistant is ready to help with ideas, "
        "research, coding help, and quick answers."
    )


def get_suggested_prompts() -> list[str]:
    return [
        "Explain Python",
        "Plan a study routine",
        "Summarize a topic",
        "Suggest project ideas",
    ]


def get_bot_reply(user_input: str, username: str) -> dict:
    text = (user_input or "").strip().lower()
    name = (username or "friend").strip().title()

    if not text:
        answer = "Please enter a question or topic and I’ll help you with it."
    elif any(word in text for word in ("hi", "hello", "hey")):
        answer = f"Hi {name}! I’m excited to help you today. What would you like to explore?"
    elif "how are you" in text:
        answer = "I’m doing great and ready to help. What would you like to work on today?"
    elif "python" in text:
        answer = "Python is a strong choice for AI, automation, web apps, and data work. I can help with examples, debugging, or project ideas."
    elif "ai" in text:
        answer = "AI helps machines learn patterns, automate tasks, and assist with conversations, analysis, and recommendations."
    elif "chatbot" in text:
        answer = "A chatbot can answer questions, guide users, and make digital experiences feel more interactive."
    elif "study" in text or "learn" in text:
        answer = "A focused study plan works best when you break your goal into small steps and review them regularly."
    else:
        answer = f"That sounds interesting! I can help you explore '{user_input.strip()}' with examples, summaries, and useful resources."

    query = quote_plus(user_input.strip())
    return {
        "answer": answer,
        "google_link": f"https://www.google.com/search?q={query}",
        "youtube_link": f"https://www.youtube.com/results?search_query={query}",
    }


def save_chat_history(user_input: str, bot_reply: str) -> None:
    save_chat(user_input, bot_reply)
