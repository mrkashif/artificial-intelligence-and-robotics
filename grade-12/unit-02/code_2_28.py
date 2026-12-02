import pandas as pd
from rulebot import faq
from learnbot import LearningBot

bot = LearningBot("College Helper")
bot.learn(faq["question"], faq["intent"])
test = pd.read_csv("chat_eval.csv")
off = pd.read_csv("chat_offtopic.csv")
for t in [0.1, 0.15, 0.2, 0.25]:
    bot.threshold = t
    right, wrong, unsure = 0, 0, 0
    for q, i in zip(test["question"], test["intent"]):
        said = bot.intent(q)
        if said is None:
            unsure = unsure + 1
        elif said == i:
            right = right + 1
        else:
            wrong = wrong + 1
    declined = 0
    for q in off["question"]:
        if bot.intent(q) is None:
            declined = declined + 1
    print(t, right, wrong, unsure, declined)
