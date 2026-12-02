import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

book = pd.read_csv("fruit_market.csv")
test = book[book["week"] % 3 == 0]
train = book[book["week"] % 3 != 0]
features = ["apple_crates", "grape_crates"]
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(train[features], train["busy_week"])
print(export_text(tree, feature_names=features))
guess = tree.predict(test[features])
right = (guess == test["busy_week"]).sum()
print("Right:", right, "of", len(test))
