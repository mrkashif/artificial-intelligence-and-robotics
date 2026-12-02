from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from rulebot import Chatbot
from cleanwords import tokens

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
