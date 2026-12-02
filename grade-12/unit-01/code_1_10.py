from sklearn.tree import DecisionTreeClassifier
from gauge import load, three
train, test = load()
for depth in [1, 2, 3, 5, None]:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0)
    tree.fit(train[three], train["road_closed"])
    own = tree.score(train[three], train["road_closed"])
    new = tree.score(test[three], test["road_closed"])
    print(depth, tree.get_n_leaves(), round(own, 3), round(new, 3))
