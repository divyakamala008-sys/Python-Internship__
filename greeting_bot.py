print("===== WELCOME TO GREETING BOT =====")

name = input("Enter your name: ")

print(f"Hello {name}!")

mood = input("How are you? (good/bad): ")

if mood == "good":
    print("That's great! Have a nice day!")

elif mood == "bad":
    print("Don't worry! Have a nice day!")

else:
    print("Nice to meet you!")