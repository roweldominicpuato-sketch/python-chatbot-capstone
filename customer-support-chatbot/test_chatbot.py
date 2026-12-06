import unittest

from chatbot import CustomerSupportChatbot


class CustomerSupportChatbotTests(unittest.TestCase):
    def setUp(self):
        self.chatbot = CustomerSupportChatbot()

    def test_greeting(self):
        self.assertEqual(
            self.chatbot.get_response("Hello"),
            "Hello! How can I help you today?",
        )

    def test_hours_question(self):
        response = self.chatbot.get_response("What time are you open?")
        self.assertIn("Monday to Friday", response)

    def test_refund_question(self):
        response = self.chatbot.get_response("Can I get a refund?")
        self.assertIn("30 days", response)

    def test_unknown_question(self):
        response = self.chatbot.get_response("Tell me a joke")
        self.assertIn("I am not sure", response)


if __name__ == "__main__":
    unittest.main()
