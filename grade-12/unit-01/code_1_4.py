import pandas as pd
from sklearn.metrics import mean_absolute_error
gauge = pd.read_csv("nullah_gauge.csv")
train = gauge[gauge["season"] == 1]
test = gauge[gauge["season"] == 2]
print(len(train), len(test))
average = train["level_cm"].mean()
misses = (train["level_cm"] - average).abs()
print(round(average, 1), round(misses.mean(), 1))
guess = [average] * len(train)
print(round(mean_absolute_error(train["level_cm"], guess), 1))
