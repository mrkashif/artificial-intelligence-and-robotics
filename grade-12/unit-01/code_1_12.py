from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix
from gauge import load, three
train, test = load()
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(train[three], train["road_closed"])
line = LinearRegression().fit(train[three], train["level_cm"])
models = {"tree": tree.predict(test[three]),
          "line": (line.predict(test[three]) >= 90).astype(int),
          "always open": [0] * len(test)}
for name in models:
    m = confusion_matrix(test["road_closed"], models[name], labels=[1, 0])
    print(name, "caught", m[0][0], "missed", m[0][1],
          "false alarms", m[1][0])
