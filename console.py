replies = {
    "hello": "Hello! How are you?",
    "hi": "Hi! Welcome.",
    "python": "Python is a programming language.",
    "bye": "Goodbye!"
}

conversation = []

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot: Goodbye!")
        break

    reply = replies.get(user, "Sorry, I don't understand.")
    print("Bot:", reply)

    conversation.append({
        "role": "user",
        "content": user
    })

    conversation.append({
        "role": "assistant",
        "content": reply
    })

print("Conversation:", conversation)