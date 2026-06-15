import json

FILE_NAME = "data/chat_history.json"

def save_chat(user_message, bot_message):

    try:

        with open(FILE_NAME, "r") as file:
            chats = json.load(file)

    except:
        chats = []

    chats.append({
        "user": user_message,
        "bot": bot_message
    })

    with open(FILE_NAME, "w") as file:
        json.dump(chats, file, indent=4)