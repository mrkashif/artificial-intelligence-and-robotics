import pandas as pd
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import precision_score, recall_score

log = pd.read_csv("road_log.csv")
log["closed"] = 1 - log["open"]
train = log[log["day"] <= 140]
test = log[log["day"] >= 141]
features = ["snowfall_cm", "min_temp_c", "days_since_snow"]
net = MLPClassifier(hidden_layer_sizes=(3,), learning_rate_init=0.01,
                    max_iter=2000, random_state=2)
net.fit(train[features] / 10, train["closed"])
guess = net.predict(test[features] / 10)
print(pd.crosstab(test["closed"], guess, rownames=["real"], colnames=["guess"]))
print("Precision:", round(precision_score(test["closed"], guess), 3))
print("Recall:", round(recall_score(test["closed"], guess), 3))
