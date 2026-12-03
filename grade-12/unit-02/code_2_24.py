from rulebot import faq
from learnbot import LearningBot

bot = LearningBot("College Helper")
bot.learn(faq["question"], faq["intent"])
bot.threshold = 0.2
CASES = [("Which bus do I take home?", "transport"),
         ("I want to borrow a book", "library"),
         ("Is the library open after 4", "library"),
         ("Does the canteen open before assembly", "canteen"),
         ("Can first-years join the club", "club"),
         ("Tell me a joke", None),
         ("What is the capital of France", None),
         ("My pen is missing", None)]
passed = 0
for question, want in CASES:
    got = bot.intent(question)
    if got == want:
        passed = passed + 1
        print("PASS", question)
    else:
        print("FAIL", question, "| wanted", want, "| got", got)
print(passed, "of", len(CASES), "cases passed")
if passed == len(CASES):
    print("Gate passed: every case gave the wanted intent.")
