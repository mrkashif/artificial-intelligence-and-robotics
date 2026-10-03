# Artificial Intelligence and Robotics, Grade XII
# Unit 9: Agentic AI and the Chatbot Build
#
# Every program from this unit, in book order.
# Keep this file in the same folder as the data files beside it, then run it.

# Teacher setup, once (see the book): nltk word lists
import nltk
for name in ["punkt_tab", "stopwords", "wordnet"]:
    nltk.download(name, quiet=True)

# ---- Page 143: Step 1 · The Ladder, Inside a Class ----
import pandas as pd
faq = pd.read_csv("school_faq.csv")
ANSWERS = dict(zip(faq.intent, faq.answer))
SORRY = "I do not know that. Please ask at the office."
RULES = {"timetable": "timetable", "library": "library",
         "lab": "lab_rules", "lost": "lost_found",
         "exam": "exam_dates", "leave": "leave",
         "uniform": "uniform", "canteen": "canteen",
         "bus": "transport", "counsellor": "counsellor",
         "club": "club", "hello": "greeting"}

class Chatbot:
    def __init__(self, name):
        self.name = name
        self.memory = []

    def intent(self, question):
        q = question.lower()
        for word in RULES:          # the elif ladder, as a table
            if word in q:
                return RULES[word]  # the first match wins
        return None

    def reply(self, question):
        answer = ANSWERS.get(self.intent(question), SORRY)
        self.memory.append((question, answer))
        return answer

bot = Chatbot("College Helper")
print(bot.reply("Which bus do I take home?"))
print(bot.reply("Can you do my homework?"))
print(len(bot.memory))

# The book prints:
#   The college bus leaves the main gate at 2:15. Metro feeder stops are two minutes' walk from the gate.
#   I do not know that. Please ask at the office.
#   2

# ---- Page 144: Step 2 · Words into Tokens ----
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
STOP = set(stopwords.words("english"))
lemma = WordNetLemmatizer()

def tokens(text):
    words = nltk.word_tokenize(text.lower())
    return [lemma.lemmatize(w) for w in words
            if w.isalpha() and w not in STOP]

print(nltk.word_tokenize("How many books can I borrow?"))
print(tokens("How many books can I borrow?"))

# The book prints:
#   ['How', 'many', 'books', 'can', 'I', 'borrow', '?']
#   ['many', 'book', 'borrow']

# ---- Page 144: Step 2 · Words into Tokens ----
from sklearn.feature_extraction.text import CountVectorizer
vec = CountVectorizer(analyzer=tokens)
counts = vec.fit_transform(faq.question)
print(counts.shape)

# The book prints:
#   (48, 80)

# ---- Page 145: Step 3 · Learning the Replies ----
from sklearn.naive_bayes import MultinomialNB
class LearningBot(Chatbot):
    threshold = 0.0

    def learn(self, questions, intents):
        self.vec = CountVectorizer(analyzer=tokens)
        counts = self.vec.fit_transform(questions)
        self.model = MultinomialNB().fit(counts, intents)

    def guess(self, question):
        counts = self.vec.transform([question])
        probs = self.model.predict_proba(counts)[0]
        best = probs.argmax()
        return self.model.classes_[best], probs[best]

    def intent(self, question):
        found, conf = self.guess(question)
        if conf < self.threshold:
            return None
        return found

bot = LearningBot("College Helper")
bot.learn(faq.question, faq.intent)
for q in ["Which bus do I take home?", "I want to borrow a book",
          "My pen is missing"]:
    found, conf = bot.guess(q)
    print(q, "->", found, round(conf, 2))

# The book prints:
#   Which bus do I take home? -> transport 0.32
#   I want to borrow a book -> library 0.32
#   My pen is missing -> canteen 0.08

# ---- Page 146: Step 4 · Judged on Questions It Never Saw ----
test = pd.read_csv("chat_eval.csv")
for b in [Chatbot("Rules only"), bot]:
    said = [b.intent(q) for q in test.question]
    right = sum(s == i for s, i in zip(said, test.intent))
    print(b.name, right, "of", len(test), round(right / len(test), 2))
# said still holds the learned bot's answers
for q, i, s in zip(test.question, test.intent, said):
    if s != i:
        print(q, "| should be", i, "| said", s)

# The book prints:
#   Rules only 7 of 12 0.58
#   College Helper 9 of 12 0.75
#   Do we have lab on Thursday | should be timetable | said lab_rules
#   What if I was absent yesterday | should be leave | said canteen
#   Are you there | should be greeting | said canteen

# ---- Page 147: Step 5 · Saying I Do Not Know ----
off = pd.read_csv("chat_offtopic.csv")
for t in [0.1, 0.15, 0.2, 0.25]:
    bot.threshold = t
    said = [bot.intent(q) for q in test.question]
    right = sum(s == i for s, i in zip(said, test.intent))
    wrong = sum(s is not None and s != i for s, i in zip(said, test.intent))
    declined = sum(bot.intent(q) is None for q in off.question)
    print(t, right, wrong, said.count(None), declined)

# The book prints:
#   0.1 9 1 2 4
#   0.15 8 1 3 4
#   0.2 7 1 4 6
#   0.25 3 0 9 6

# ---- Page 147: Step 5 · Saying I Do Not Know ----
bot.threshold = 0.2
print(bot.reply("Tell me a joke"))

# The book prints:
#   I do not know that. Please ask at the office.

# ---- Page 149: Noor's Test from Gilgit ----
for word in ["bus", "exam", "lab"]:
    found, conf = bot.guess(word)
    print(word, "->", found, round(conf, 2))

# The book prints:
#   bus -> transport 0.21
#   exam -> exam_dates 0.27
#   lab -> lab_rules 0.22

# ---- Page 150: Step 7 · From Chatbot to Agent ----
TIMETABLE = {"monday": "English, Maths, Physics, Urdu",
             "tuesday": "Maths, Lab, Lab, English",
             "wednesday": "Physics, Chemistry, Urdu, Computer Science",
             "thursday": "Chemistry, Lab, Lab, Pakistan Studies",
             "friday": "English, Maths, Computer Science"}

def lookup_timetable(day):      # the one tool: it can only read
    return TIMETABLE.get(day)

print(lookup_timetable("tuesday"))
print(lookup_timetable("sunday"))

# The book prints:
#   Maths, Lab, Lab, English
#   None

# ---- Page 151: The Agent, and Its First Mistake ----
DAYS = ["monday", "tuesday", "wednesday", "thursday",
        "friday", "saturday", "sunday"]

class Agent(LearningBot):
    def reply(self, question):
        days = [w for w in tokens(question) if w in DAYS]  # perceive
        if not days:                                       # decide
            return super().reply(question)
        day = days[0].title()
        periods = lookup_timetable(days[0])                # act
        if periods is None:                                # check
            answer = f"No timetable for {day}. Please ask at the office."
        else:
            answer = f"{day}: {periods}"
        self.memory.append((question, answer))
        return answer

agent = Agent("College Helper")
agent.learn(faq.question, faq.intent)
agent.threshold = 0.2
for q in ["Do we have lab on Thursday?", "What is on Sunday?",
          "When is the last bus?", "Is the counsellor free on Monday?"]:
    print(agent.reply(q))

# The book prints:
#   Thursday: Chemistry, Lab, Lab, Pakistan Studies
#   No timetable for Sunday. Please ask at the office.
#   The college bus leaves the main gate at 2:15. Metro feeder stops are two minutes' walk from the gate.
#   Monday: English, Maths, Physics, Urdu
