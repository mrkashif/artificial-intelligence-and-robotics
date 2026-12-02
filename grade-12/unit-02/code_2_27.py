import pandas as pd
from rulebot import Chatbot, faq
from learnbot import LearningBot

bot = LearningBot("College Helper")
bot.learn(faq["question"], faq["intent"])
test = pd.read_csv("chat_eval.csv")
for b in [Chatbot("Rules only"), bot]:
    right = 0
    for q, i in zip(test["question"], test["intent"]):
        if b.intent(q) == i:
            right = right + 1
    print(b.name, right, "of", len(test))
for q, i in zip(test["question"], test["intent"]):
    if bot.intent(q) != i:
        print(q, "| should be", i, "| said", bot.intent(q))
