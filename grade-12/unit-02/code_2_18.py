from nltk.tokenize import word_tokenize

good = {"clean", "good", "helpful", "quiet", "fast", "fresh"}
bad = {"dirty", "slow", "cold", "noisy", "late", "stale"}

def mood(review):
    score = 0
    for w in word_tokenize(review.lower()):
        if w in good:
            score = score + 1
        if w in bad:
            score = score - 1
    return score

reviews = ["The library is quiet and the staff are helpful.",
           "The bus was late again and the seats are dirty.",
           "Fresh bread and fast service, but the tea was cold.",
           "The canteen is not clean."]
for r in reviews:
    print(mood(r), r)
