import sqlite3

# Connect Database
conn = sqlite3.connect("chatbot.db")

# Create Cursor
cursor = conn.cursor()

# Create Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    password TEXT
)
""")

# Create Chats Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    message TEXT,

    reply TEXT
)
""")

# Save changes
conn.commit()

print("✅ Database Created Successfully")