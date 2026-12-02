from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

digits = load_digits()
X_train, X_test, y_train, y_test = train_test_split(
    digits.data / 16, digits.target, test_size=0.25, random_state=0)
for size in [20, 50, 100, 200, 400, 800, 1347]:
    net = MLPClassifier(hidden_layer_sizes=(32,), max_iter=1000, random_state=0)
    net.fit(X_train[:size], y_train[:size])
    score = accuracy_score(y_test, net.predict(X_test))
    print(size, "training pictures:", round(score, 2))
print("Weights into the hidden layer:", net.coefs_[0].shape)
