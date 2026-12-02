import pandas as pd
from sklearn.tree import DecisionTreeClassifier

book = pd.read_csv("fruit_market.csv")
test = book[book["week"] % 3 == 0]
train = book[book["week"] % 3 != 0]
features = ["apple_crates", "grape_crates"]
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(train[features], train["busy_week"])
guess = tree.predict(test[features])
print(pd.crosstab(test["busy_week"], guess, colnames=["guess"]))
wrong = test[guess != test["busy_week"]]
print(wrong[["week", "apple_crates", "grape_crates", "busy_week"]])
