from learnbot import LearningBot
from rulebot import faq

bot = LearningBot("College Helper")
bot.learn(faq["question"], faq["intent"])
for q in ["Which bus do I take home?", "I want to borrow a book",
          "My pen is missing"]:
    found, conf = bot.guess(q)
    print(q, "->", found, round(conf, 2))
