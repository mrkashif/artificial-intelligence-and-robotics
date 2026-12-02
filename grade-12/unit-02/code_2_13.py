from collections import Counter
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

review = "The canteen is clean. The tea is good and the samosas are good."
tokens = [t.lower() for t in word_tokenize(review) if t.isalpha()]
bag = Counter(tokens)
print(len(tokens), "tokens,", len(bag), "different")
print(bag.most_common(3))

stop = set(stopwords.words("english"))
kept = [t for t in tokens if t not in stop]
print(Counter(kept).most_common(3))
