# Task 2: Rule-Based Chatbot

A terminal chatbot that answers questions about opening hours, project submission and certificates. It matches keywords with regex and reads its answers from a JSON file.

## How It Works

- Loads greetings and FAQ answers from `sample_faq.json`.
- Cleans each message (lowercase, no extra spaces) before checking it.
- Uses regex (`re`) to spot keywords inside a sentence, such as "open", "upload" or "certificate".
- Asks "Did that help? (yes/no)" and remembers where the conversation is, using a state variable.
- Gives a helpful fallback reply when it doesn't understand.
- Ends when the user types `bye`, `exit` or `quit`.

## Example Conversation

    You: hi
    Bot: Hello! How can I help you today?
    You: when do you open
    Bot: We operate Monday through Friday from 9:00 AM to 6:00 PM IST.
    Bot: Did that help? (yes/no)
    You: yes
    Bot: Glad I could help! Ask another question, or type bye to exit.
    You: bye
    Bot: Goodbye!

## How to Run

Run this from the main project folder (the one containing `TASK 1` and `TASK 2`), because the chatbot looks for its JSON file from there:

`python "TASK 2/chatbot.py"`

## Files

- `chatbot.py`: the chatbot
- `sample_faq.json`: greetings and FAQ answers

## Tools Used

- Python
- `re` (regex)
- `json`

## What I Learned

1. How to use regex to find keywords in a user's message.
2. How to load a JSON file and use it to power a bot.
3. How indentation, or a single small mistake, can cause errors in my code.
4. How to use `if`, `elif` and `else` more properly.