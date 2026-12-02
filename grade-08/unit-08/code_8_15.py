spam_words = ["win", "free", "prize", "click", "lottery"]
message = "Click now to WIN a FREE prize!"
words = message.lower().replace("!", "").split()
score = 0
for word in words:
    if word in spam_words:
        score = score + 1
if score >= 2:
    print("Spam, score =", score)
else:
    print("Not spam")
