import pandas as pd
from sklearn.neural_network import MLPClassifier
import matplotlib.pyplot as plt

log = pd.read_csv("road_log.csv")
X = log[["snowfall_cm", "min_temp_c"]] / 10
y = log["open"]
net = MLPClassifier(hidden_layer_sizes=(3,), activation="relu",
                    learning_rate_init=0.01, max_iter=1000, random_state=2)
net.fit(X, y)
print("Epochs:", net.n_iter_)
for epoch in range(0, net.n_iter_, 40):
    print(epoch + 1, round(net.loss_curve_[epoch], 3))
print("Weights from s:", net.coefs_[0][0].round(2))
print("Weights from t:", net.coefs_[0][1].round(2))
print("Hidden biases:", net.intercepts_[0].round(2))
print("Right:", int((net.predict(X) == y).sum()), "of", len(log))
plt.plot(net.loss_curve_)
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.savefig("loss_curve.png")
plt.show()
