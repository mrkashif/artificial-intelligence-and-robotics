import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

last_year = pd.DataFrame({
    "attendance": [96, 90, 85, 92, 70, 66, 88, 78, 60, 95, 72, 80],
    "test": [42, 30, 25, 38, 28, 30, 18, 33, 15, 26, 35, 22],
    "result": ["pass", "pass", "pass", "pass", "pass", "fail",
               "fail", "pass", "fail", "pass", "pass", "fail"]})
features = ["attendance", "test"]
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(last_year[features], last_year["result"])
print(export_text(tree, feature_names=features))
this_year = pd.DataFrame({"attendance": [90, 65, 85], "test": [24, 35, 20]})
print("Predicted:", tree.predict(this_year))
