import pandas as pd
from sklearn.tree import DecisionTreeClassifier

log = pd.read_csv("road_log.csv")
log["closed"] = 1 - log["open"]
train = log[log["day"] <= 140]
test = log[log["day"] >= 141]
features = ["snowfall_cm", "min_temp_c", "days_since_snow"]
for depth in [1, 2, 4, 8, 12]:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0)
    tree.fit(train[features], train["closed"])
    a = tree.score(train[features], train["closed"])
    b = tree.score(test[features], test["closed"])
    print("Depth", depth, "train", round(a, 3), "test", round(b, 3))
