import unittest

from utils.chat_logic import build_welcome_message, get_bot_reply, get_suggested_prompts


class ChatLogicTests(unittest.TestCase):
    def test_welcome_message_is_personalized(self):
        message = build_welcome_message("Ava")
        self.assertIn("Ava", message)
        self.assertIn("welcome", message.lower())

    def test_suggested_prompts_are_available(self):
        prompts = get_suggested_prompts()
        self.assertGreaterEqual(len(prompts), 3)
        self.assertIn("Explain Python", prompts)

    def test_bot_reply_includes_helpful_links(self):
        reply = get_bot_reply("Tell me about AI", "Ava")
        self.assertIn("AI", reply["answer"])
        self.assertIn("https://www.google.com/search", reply["google_link"])
        self.assertIn("https://www.youtube.com/results", reply["youtube_link"])


if __name__ == "__main__":
    unittest.main()
