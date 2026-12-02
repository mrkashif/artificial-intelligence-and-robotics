from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
from gauge import load, three
train, test = load()
folds = TimeSeriesSplit(n_splits=5)
for depth in [1, 2, 3, None]:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0)
    s = cross_val_score(tree, train[three], train["road_closed"],
                        cv=folds, scoring="recall")
    print(depth, s.round(2), round(s.mean(), 2))
