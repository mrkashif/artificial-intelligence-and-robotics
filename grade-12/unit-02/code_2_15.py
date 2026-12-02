from collections import Counter

text = ("the library opens at eight . the canteen opens at nine . "
        "the library closes at four . the bus leaves at four .")
words = text.split()
after = {}
for i in range(len(words) - 2):
    pair = words[i] + " " + words[i + 1]
    if pair not in after:
        after[pair] = Counter()
    after[pair][words[i + 2]] += 1
print(after["opens at"].most_common())
print(after["closes at"].most_common())

first, second = "the", "library"
line = [first, second]
for step in range(3):
    word = after[first + " " + second].most_common(1)[0][0]
    line.append(word)
    first, second = second, word
print(" ".join(line))
