import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

book = pd.read_csv("kalam_yearbook.csv")
train = book[book["year"] <= 2020]
test = book[book["year"] >= 2021]

def remember(winter):
    nearest = (train["winter_temp"] - winter).abs().idxmin()
    return train.loc[nearest, "bloom_day"]

for name, rows in [["training", train], ["test", test]]:
    copied = []
    for winter in rows["winter_temp"]:
        copied.append(remember(winter))
    error = mean_absolute_error(rows["bloom_day"], copied)
    print("Memory model,", name, "years:", round(error, 1))
model = LinearRegression()
model.fit(train[["winter_temp"]], train["bloom_day"])
for name, rows in [["training", train], ["test", test]]:
    guess = model.predict(rows[["winter_temp"]])
    error = mean_absolute_error(rows["bloom_day"], guess)
    print("Line,", name, "years:", round(error, 1))
