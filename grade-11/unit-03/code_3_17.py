import pandas as pd
from sklearn.metrics import precision_score, recall_score

log = pd.read_csv("road_log.csv")
log["closed"] = 1 - log["open"]
test = log[log["day"] >= 141]
heavy = test["snowfall_cm"] >= 8
fresh_cold = (test["days_since_snow"] <= 1) & (test["min_temp_c"] < -4)
guess = (heavy | fresh_cold).astype(int)
print(pd.crosstab(test["closed"], guess, rownames=["real"], colnames=["guess"]))
print("Precision:", round(precision_score(test["closed"], guess), 3))
print("Recall:", round(recall_score(test["closed"], guess), 3))
