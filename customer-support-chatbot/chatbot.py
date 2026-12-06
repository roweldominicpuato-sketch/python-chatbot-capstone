import re


class CustomerSupportChatbot:
    """A beginner-friendly chatbot that matches customer questions to replies."""

    def __init__(self):
        self.greetings = ["hello", "hi", "hey", "good morning", "good afternoon"]
        self.responses = [
            {
                "keywords": ["hours", "open", "opening", "closing"],
                "reply": "Our support hours are Monday to Friday, 8:00 AM to 5:00 PM.",
            },
            {
                "keywords": ["price", "pricing", "cost", "fee", "payment"],
                "reply": "You can find pricing information in the billing section of our website.",
            },
            {
                "keywords": ["refund", "return", "money back"],
                "reply": "Refund requests can be submitted within 30 days of purchase.",
            },
            {
                "keywords": ["account", "login", "password", "sign in"],
                "reply": "For account problems, try resetting your password or contact our support team.",
            },
            {
                "keywords": ["contact", "phone", "email", "agent", "human"],
                "reply": "You can reach support at support@example.com or call (555) 123-4567.",
            },
            {
                "keywords": ["shipping", "delivery", "tracking", "order"],
                "reply": "Use your order number in the tracking page to check delivery status.",
            },
            {
                "keywords": ["thanks", "thank you", "thank"],
                "reply": "You are welcome! Is there anything else I can help with?",
            },
        ]

    def get_response(self, message):
        """Return a response for a customer message."""
        text = message.lower()
        text = re.sub(r"[^\w\s]", "", text)

        if any(greeting in text for greeting in self.greetings):
            return "Hello! How can I help you today?"

        if text.strip() in {"bye", "goodbye", "exit", "quit"}:
            return "Goodbye! Thank you for contacting support."

        for option in self.responses:
            if any(re.search(r"\b" + re.escape(keyword) + r"\b", text)
                   for keyword in option["keywords"]):
                return option["reply"]

        return (
            "I am not sure how to answer that. "
            "Try asking about hours, pricing, refunds, accounts, contact details, or orders."
        )


def main():
    chatbot = CustomerSupportChatbot()
    print("Customer Support Chatbot")
    print("Type 'quit' to exit.")

    while True:
        message = input("\nYou: ").strip()

        if not message:
            print("Bot: Please enter a message.")
            continue

        reply = chatbot.get_response(message)
        print("Bot:", reply)

        if message.lower() in {"quit", "exit", "bye", "goodbye"}:
            break


if __name__ == "__main__":
    main()
