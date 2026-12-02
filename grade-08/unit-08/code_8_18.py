while True:
    word = input("Type a word: ").strip().lower()
    if word == "stop":
        break
    print(word, "has", len(word), "letters")
print("The loop has ended.")
