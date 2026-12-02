import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

book = pd.read_csv("fruit_market.csv")
test = book[book["week"] % 3 == 0]
train = book[book["week"] % 3 != 0]
features = ["apple_crates", "grape_crates"]
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(train[features], train["busy_week"])
guess = tree.predict(test[features])
print("Tree accuracy:", accuracy_score(test["busy_week"], guess))
lazy = ["no"] * len(test)
print("Always-no accuracy:", accuracy_score(test["busy_week"], lazy))
