import os
import requests

API_URL = os.getenv(
    "HF_API_URL",
    "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium"
)

HF_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN") or os.getenv("HF_API_TOKEN")


def _build_headers():
    headers = {}
    if HF_TOKEN:
        headers["Authorization"] = f"Bearer {HF_TOKEN}"
    return headers


def _fallback_response(user_message):
    message = (user_message or "").strip().lower()
    if not message:
        return "I’m here to help. Ask me anything."

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! I’m your AI assistant. I’m currently running in fallback mode, but I can still help with simple questions."
    if any(word in message for word in ["how are you", "what's up", "how are you doing"]):
        return "I’m doing well and ready to help."
    if any(word in message for word in ["your name", "who are you"]):
        return "I’m your AI chatbot assistant."

    return "The AI service is currently unavailable, so I’m responding in fallback mode. Please try again shortly or configure a Hugging Face token for full functionality."


def ask_ai(user_message):
    payload = {"inputs": user_message}

    try:
        response = requests.post(
            API_URL,
            headers=_build_headers(),
            json=payload,
            timeout=15
        )
        response.raise_for_status()
        result = response.json()

        if isinstance(result, list) and result:
            if isinstance(result[0], dict) and "generated_text" in result[0]:
                return result[0]["generated_text"].strip()
            if isinstance(result[0], str):
                return result[0].strip()

        if isinstance(result, dict) and "generated_text" in result:
            return result["generated_text"].strip()

    except (requests.RequestException, ValueError, KeyError):
        return _fallback_response(user_message)

    return _fallback_response(user_message)