print("Bot: Assalam-o-Alaikum. Type bye to finish.")
while True:
    msg = input("You: ").strip().lower()
    if msg == "bye":
        print("Bot: Goodbye.")
        break
    elif "hello" in msg:
        print("Bot: Hello there.")
    elif "name" in msg:
        print("Bot: I am OMASH.")
    else:
        print("Bot: Pardon?")
