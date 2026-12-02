import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

log = pd.read_csv("apricot_batches.csv")
features = ["sun_hours", "humidity_pct"]
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(log[features], log["grade"])
print(export_text(tree, feature_names=features))
print(tree.predict(log[features].head(6)))
