# Artificial Intelligence and Robotics, Grade XII
# Unit 8: Language AI: NLP and LLMs
#
# Every program from this unit, in book order.
# Keep this file in the same folder as the data files beside it, then run it.

# Teacher setup, once (see the book): nltk word lists
import nltk
for name in ["punkt_tab", "stopwords", "wordnet"]:
    nltk.download(name, quiet=True)

# ---- Page 126: Text Into Tokens ----
from nltk.tokenize import word_tokenize

notice = "The library doesn't open before 8:30."
print(notice.split())
print(word_tokenize(notice))

# The book prints:
#   ['The', 'library', "doesn't", 'open', 'before', '8:30.']
#   ['The', 'library', 'does', "n't", 'open', 'before', '8:30', '.']

# ---- Page 127: A Bag of Words ----
# The book shows this line on its own; it is part of the next program.
# counts[w] = counts.get(w, 0) + 1

# ---- Page 127: A Bag of Words ----
from collections import Counter
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

review = "The canteen is clean. The tea is good and the samosas are good."
tokens = [t.lower() for t in word_tokenize(review) if t.isalpha()]
bag = Counter(tokens)
print(len(tokens), "tokens,", len(bag), "different")
print(bag.most_common(3))

stop = set(stopwords.words("english"))
print(Counter(t for t in tokens if t not in stop).most_common(3))

# The book prints:
#   13 tokens, 9 different
#   [('the', 3), ('is', 2), ('good', 2)]
#   [('good', 2), ('canteen', 1), ('clean', 1)]

# ---- Page 128: Reading the Mood ----
from nltk.tokenize import word_tokenize

good = {"clean", "good", "helpful", "quiet", "fast", "fresh"}
bad = {"dirty", "slow", "cold", "noisy", "late", "stale"}

def mood(review):
    words = [w.lower() for w in word_tokenize(review)]
    return sum(w in good for w in words) - sum(w in bad for w in words)

reviews = ["The library is quiet and the staff are helpful.",
           "The bus was late again and the seats are dirty.",
           "Fresh bread and fast service, but the tea was cold.",
           "The canteen is not clean."]
for r in reviews:
    print(mood(r), r)

# The book prints:
#   2 The library is quiet and the staff are helpful.
#   -2 The bus was late again and the seats are dirty.
#   1 Fresh bread and fast service, but the tea was cold.
#   1 The canteen is not clean.

# ---- Page 129: Why Urdu Tokenises Differently ----
from nltk.tokenize import word_tokenize

print(word_tokenize("The library is closed tomorrow."))
for t in word_tokenize("کل لائبریری بند ہے۔"):
    print(t)

# The book prints:
#   ['The', 'library', 'is', 'closed', 'tomorrow', '.']
#   کل
#   لائبریری
#   بند
#   ہے۔

# ---- Page 129: Why Urdu Tokenises Differently ----
from collections import Counter

msgs = ["kal library band hai", "kal library bund hai",
        "kal laibrery band he"]
bag = Counter(w for m in msgs for w in m.split())
print(len(bag), "different tokens")
print(sorted(bag))

# The book prints:
#   7 different tokens
#   ['band', 'bund', 'hai', 'he', 'kal', 'laibrery', 'library']

# ---- Page 130: From Counting to Guessing ----
from collections import Counter

text = ("the library opens at eight . the canteen opens at nine . "
        "the library closes at four . the bus leaves at four .")
words = text.split()
after = {}
for i in range(len(words) - 1):
    after.setdefault(words[i], Counter())[words[i + 1]] += 1

print(after["at"].most_common())
print(after["the"].most_common())

# The book prints:
#   [('four', 2), ('eight', 1), ('nine', 1)]
#   [('library', 2), ('canteen', 1), ('bus', 1)]

# ---- Page 130: From Counting to Guessing ----
word = "the"
line = [word]
for step in range(4):
    word = after[word].most_common(1)[0][0]
    line.append(word)
print(" ".join(line))

# The book prints:
#   the library opens at four
