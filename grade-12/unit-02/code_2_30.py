from rulebot import faq
from learnbot import LearningBot
from cleanwords import tokens

TIMETABLE = {"monday": "English, Maths, Physics, Urdu",
             "tuesday": "Maths, Lab, Lab, English",
             "wednesday": "Physics, Chemistry, Urdu, Computer Science",
             "thursday": "Chemistry, Lab, Lab, Pakistan Studies",
             "friday": "English, Maths, Computer Science"}
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday",
        "saturday", "sunday"]

class Agent(LearningBot):
    def reply(self, question):
        days = [w for w in tokens(question) if w in DAYS]
        if not days:
            return super().reply(question)
        periods = TIMETABLE.get(days[0])
        if periods is None:
            answer = "No timetable for " + days[0] + ". Please ask at the office."
        else:
            answer = days[0] + ": " + periods
        self.memory.append((question, answer))
        return answer

agent = Agent("College Helper")
agent.learn(faq["question"], faq["intent"])
agent.threshold = 0.2
for q in ["Do we have lab on Thursday?", "What is on Sunday?",
          "When is the last bus?", "Is the counsellor free on Monday?"]:
    print(agent.reply(q))
