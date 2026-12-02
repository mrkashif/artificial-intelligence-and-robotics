import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

STOP = set(stopwords.words("english"))
lemma = WordNetLemmatizer()

def tokens(text):
    words = nltk.word_tokenize(text.lower())
    return [lemma.lemmatize(w) for w in words
            if w.isalpha() and w not in STOP]
