import pandas as pd

log = pd.read_csv("road_log.csv")
log["closed"] = 1 - log["open"]
train = log[log["day"] <= 140]
test = log[log["day"] >= 141]
print(len(train), "training days and", len(test), "test days")
print("Closed days in the test set:", test["closed"].sum())
always_open = [0] * len(test)
right = (test["closed"] == always_open).sum()
print("Baseline accuracy:", round(right / len(test), 3))
