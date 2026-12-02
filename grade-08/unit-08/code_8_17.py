text = input("Paragraph: ")
stop_words = ["the", "a", "is", "and", "to", "of", "in"]
text = text.lower().replace(".", "").replace(",", "")
words = text.split()
counts = {}
for w in words:
    if w not in stop_words:
        counts[w] = counts.get(w, 0) + 1
for w, c in counts.items():
    if c >= 2:
        print(w, c)
