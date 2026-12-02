from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix
from sklearn.metrics import precision_score, recall_score
from gauge import load, three
train, test = load()
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(train[three], train["road_closed"])
said = tree.predict(test[three])
truth = test["road_closed"]
print(confusion_matrix(truth, said, labels=[1, 0]))
print(round(precision_score(truth, said), 3))
print(round(recall_score(truth, said), 3))
