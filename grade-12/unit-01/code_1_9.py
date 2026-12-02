from sklearn.tree import DecisionTreeClassifier, export_text
from gauge import load, three
train, test = load()
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(train[three], train["road_closed"])
print(export_text(tree, feature_names=three))
