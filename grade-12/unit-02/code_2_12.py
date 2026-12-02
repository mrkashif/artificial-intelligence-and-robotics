from nltk.tokenize import word_tokenize

notice = "The library doesn't open before 8:30."
print(notice.split())
print(word_tokenize(notice))
print(len(word_tokenize(notice)), "tokens")
