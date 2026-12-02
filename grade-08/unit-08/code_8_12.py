text = "the river runs through sindh and the river feeds the fields"
words = text.split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
for w, c in counts.items():
    if c > 1:
        print(w, c)
