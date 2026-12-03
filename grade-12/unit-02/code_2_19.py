import pandas as pd

faq = pd.read_csv("college_faq.csv")
ANSWERS = dict(zip(faq["intent"], faq["answer"]))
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
        for word in RULES:
            if word in q:
                return RULES[word]
        return None

    def reply(self, question):
        answer = ANSWERS.get(self.intent(question), SORRY)
        self.memory.append((question, answer))
        return answer
