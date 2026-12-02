import pandas as pd
from sklearn.neural_network import MLPClassifier
log = pd.read_csv("road_log.csv")
X = log[["snowfall_cm", "min_temp_c"]] / 10
net = MLPClassifier(hidden_layer_sizes=(3,), activation="relu",
                    learning_rate_init=0.01, max_iter=1000, random_state=2)
net.fit(X, log["open"])
print("Weights from s:", net.coefs_[0][0].round(2))
print("Weights from t:", net.coefs_[0][1].round(2))
print("Hidden biases:", net.intercepts_[0].round(2))
print("Right:", int((net.predict(X) == log["open"]).sum()), "of", len(log))
