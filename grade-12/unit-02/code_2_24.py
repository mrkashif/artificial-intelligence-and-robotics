import nltk
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from cleanwords import tokens

print(nltk.word_tokenize("How many books can I borrow?"))
print(tokens("How many books can I borrow?"))
faq = pd.read_csv("school_faq.csv")
vec = CountVectorizer(analyzer=tokens)
counts = vec.fit_transform(faq["question"])
print(counts.shape)
