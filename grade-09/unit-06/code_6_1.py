# Code 6.1: Check a voice-command app for bias
def accuracy(correct, tries):
    return correct * 100 / tries

# language: [commands understood, commands tried]
results = {"Urdu": [38, 40], "Pashto": [18, 20],
           "Balochi": [6, 10], "Brahui": [6, 10]}

all_correct = 0
all_tries = 0
for language, counts in results.items():
    all_correct = all_correct + counts[0]
    all_tries = all_tries + counts[1]
print("All speakers:", accuracy(all_correct, all_tries), "percent")

for language, counts in results.items():
    score = accuracy(counts[0], counts[1])
    if score < 80:
        print(language, score, "percent: too low, check the data")
    else:
        print(language, score, "percent: good")
