from collections import Counter

text = ("the library opens at eight . the canteen opens at nine . "
        "the library closes at four . the bus leaves at four .")
words = text.split()
after = {}
for i in range(len(words) - 1):
    word = words[i]
    if word not in after:
        after[word] = Counter()
    after[word][words[i + 1]] += 1
print(after["at"].most_common())

word = "the"
line = [word]
for step in range(4):
    word = after[word].most_common(1)[0][0]
    line.append(word)
print(" ".join(line))
