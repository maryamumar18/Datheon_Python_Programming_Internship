import json
import re

with open("TASK 2/sample_faq.json") as f:
    data = json.load(f)

print("Bot: Say hello to your assistant for today")

print("Bot: You can ask me things like:")
for faq in data["faqs"]:
    print("-", faq["question"])

state = "start"

while True:
    greeting = input("You: ").lower().strip()

    if greeting in ["bye", "exit", "quit"]:
        print("Bot: Goodbye!")
        break

    if state == "resolved" and greeting in ["yes", "yeah", "thanks", "thank you"]:
        print("Bot: Glad i could help! Ask another question, or type bye to exit.")
        state = "helping"
        continue

    if state == "resolved" and greeting in ["no", "nah", "nope", "not really"]:
        print(
            "Bot: Sorry about that. Try asking in a different way, or type bye to exit."
        )
        state = "helping"
        continue

    if greeting in data["greetings"]:
        print("Bot: Hello! How can i help you today?")
        state = "helping"
    elif re.search(r"\b(hours|open|time)\b", greeting):
        print("Bot:", data["faqs"][0]["answer"])
        print("Bot: Did that help? (yes/no)")
        state = "resolved"
    elif re.search(r"\b(submit|upload|submitting|project)\b", greeting):
        print("Bot:", data["faqs"][1]["answer"])
        print("Bot: Did that help? (yes/no)")
        state = "resolved"
    elif re.search(r"\b(certificate|certificates)\b", greeting):
        print("Bot:", data["faqs"][2]["answer"])
        print("Bot: Did that help? (yes/no)")
        state = "resolved"
    else:
        print(
            "Bot: Sorry, I didn't get that. try asking about hours, submitting your project, or certificates."
        )
