from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def features(picture):
    top = int(picture[:4].sum())
    bottom = int(picture[4:].sum())
    left = int(picture[:, :4].sum())
    right = int(picture[:, 4:].sum())
    return [top, bottom, left, right]

digits = load_digits()
rows = []
for picture in digits.images:
    rows.append(features(picture))
print("Picture 0:", rows[0])
X_train, X_test, y_train, y_test = train_test_split(
    rows, digits.target, test_size=0.25, random_state=0)
tree = DecisionTreeClassifier(max_depth=5, random_state=0)
tree.fit(X_train, y_train)
print("Accuracy:", round(accuracy_score(y_test, tree.predict(X_test)), 2))
