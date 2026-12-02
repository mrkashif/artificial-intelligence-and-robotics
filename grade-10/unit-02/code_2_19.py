import pandas as pd
from sklearn.tree import DecisionTreeClassifier

last_year = pd.DataFrame({
    "attendance": [96, 90, 85, 92, 70, 66, 88, 78, 60, 95, 72, 80],
    "test": [42, 30, 25, 38, 28, 30, 18, 33, 15, 26, 35, 22],
    "result": ["pass", "pass", "pass", "pass", "pass", "fail",
               "fail", "pass", "fail", "pass", "pass", "fail"]})
this_year = pd.DataFrame({
    "attendance": [94, 68, 82, 75, 90, 62, 86, 79],
    "test": [36, 31, 21, 27, 23, 19, 40, 25],
    "result": ["pass", "fail", "fail", "pass",
               "pass", "fail", "pass", "fail"]})
features = ["attendance", "test"]
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(last_year[features], last_year["result"])
guess = tree.predict(this_year[features])
print("Right:", (guess == this_year["result"]).sum(), "of", len(this_year))
print(pd.crosstab(this_year["result"], guess, colnames=["guess"]))
