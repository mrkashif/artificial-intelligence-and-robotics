import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

book = pd.read_csv("kalam_yearbook.csv")
book["good"] = (book["yield_kg"] >= 6500).map({True: "yes", False: "no"})
train = book[book["year"] <= 2020]
test = book[book["year"] >= 2021]
features = ["frost_nights", "rain_mm"]
tree = DecisionTreeClassifier(max_depth=1, random_state=0)
tree.fit(train[features], train["good"])
print(export_text(tree, feature_names=features))
print("Guess:", tree.predict(test[features]))
print("Real:", test["good"].tolist())
