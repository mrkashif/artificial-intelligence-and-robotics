import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

shoes = pd.read_csv("sandal_workshops.csv")
features = ["sole_mm", "stitches_per_10cm", "weight_g", "strap_mm"]
X_train, X_test, y_train, y_test = train_test_split(
    shoes[features], shoes["workshop"], test_size=15,
    random_state=0, stratify=shoes["workshop"])
tree = DecisionTreeClassifier(max_depth=3, random_state=0)
tree.fit(X_train, y_train)
guess = tree.predict(X_test)
print("Right:", (guess == y_test).sum(), "of", len(y_test))
print(pd.crosstab(y_test, guess, rownames=["real"], colnames=["guess"]))
new_pair = pd.DataFrame([[14.5, 21, 490, 29]], columns=features)
print("New pair:", tree.predict(new_pair)[0])
