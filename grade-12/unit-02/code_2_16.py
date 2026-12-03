from nltk.tokenize import word_tokenize

good = {"clean", "good", "helpful", "quiet", "fast", "fresh"}
bad = {"dirty", "slow", "cold", "noisy", "late", "stale"}

def mood(review):
    total = 0
    sign = 1
    for w in word_tokenize(review.lower()):
        if w in ["not", "never", "n't"]:
            sign = -1
        if w in good:
            total = total + sign
            sign = 1
        if w in bad:
            total = total - sign
            sign = 1
    return total

for r in ["The canteen is not clean.", "The bus is never late.",
          "The tea is good.", "The library is not noisy but not clean."]:
    print(mood(r), r)
