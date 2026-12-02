import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import confusion_matrix

frames = pd.read_csv("margalla_frames.csv")
X = frames[["hour", "temp_c"]]
y = frames["label"] != "empty"
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(X_train, y_train)
print(export_text(tree, feature_names=["hour", "temp_c"]))
guess = tree.predict(X_test)
print("Test frames:", len(y_test), " with an animal:", y_test.sum())
print("Accuracy:", round(tree.score(X_test, y_test), 2))
print(confusion_matrix(y_test, guess, labels=[True, False]))
print("Frames to send:", guess.sum())
