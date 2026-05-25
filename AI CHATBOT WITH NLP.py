import json
import random

with open("intents.json") as file:
    data = json.load(file)
def reply(user_text):
    user_text = user_text.lower()

    for intent in data["intents"]:

        for pattern in intent["patterns"]:

            if pattern in user_text:

                return random.choice(intent["responses"])
    return "i dont know about that"

# chatbot
print("student chatbot")
print("type quit to stop\n")

while True:
    user_input = input("you : ")
    if user_input.lower() == "quit":
        print("bot : bye")
        break

    answer = reply(user_input)
    print("bot :", answer)

