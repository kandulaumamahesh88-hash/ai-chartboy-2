from datetime import datetime

# Get current time
def get_current_time():

    now = datetime.now()

    return now.strftime("%H:%M:%S")

# Get current date
def get_current_date():

    now = datetime.now()

    return now.strftime("%d-%m-%Y")

# Clean text
def clean_text(text):

    return text.strip().lower()

# Bot welcome message
def welcome_message():

    return "Hello! I am your AI Chatbot."

# Exit message
def exit_message():

    return "Goodbye! Have a nice day."