from sklearn.tree import DecisionTreeClassifier, export_text
X = [[0.0, 0.0], [0.0, 0.0], [13.0, 12.6], [0.0, 0.0], [22.5, 12.4],
     [4.0, 11.9], [0.0, 0.0], [0.0, 41.3], [35.2, 18.7], [0.0, 0.0]]
closed = [0, 0, 0, 0, 0, 0, 0, 1, 1, 0]
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(X, closed)
print(export_text(tree, feature_names=["rain", "upstream"]))
print(tree.predict([[0.0, 30.0], [25.0, 5.0]]))
