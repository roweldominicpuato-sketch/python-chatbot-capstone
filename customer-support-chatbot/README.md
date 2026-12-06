# Beginner Customer Support Chatbot

A simple Python terminal chatbot for a capstone project. It uses keyword matching,
which means beginners can read and change it without learning an API or AI library.

## Requirements

- Python 3.10 or newer

## Run the chatbot

Open a terminal in this folder and run:

```powershell
python chatbot.py
```

Try questions such as:

- "What are your business hours?"
- "How much does it cost?"
- "Can I get a refund?"
- "I forgot my password."
- "How do I track my order?"

Type `quit` or `exit` to close the program.

## Run the tests

```powershell
python -m unittest -v
```

## How it works

1. The user types a message.
2. `get_response()` changes it to lowercase and removes punctuation.
3. It checks for a greeting or goodbye.
4. It compares words in the message with a list of keywords.
5. It returns the matching reply, or a fallback reply if it does not understand.

## Customize it

Open `chatbot.py` and add a new item to the `responses` list:

```python
{
    "keywords": ["warranty", "guarantee"],
    "reply": "Our products include a one-year warranty.",
},
```
