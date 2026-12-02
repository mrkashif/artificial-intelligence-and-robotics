import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

book = pd.read_csv("kalam_yearbook.csv")
train = book[book["year"] <= 2020]
test = book[book["year"] >= 2021]
print("Training set:", len(train), "years. Test set:", len(test), "years.")
model = LinearRegression()
model.fit(train[["winter_temp"]], train["bloom_day"])
guess = model.predict(test[["winter_temp"]])
print("Predicted:", guess.round())
print("Real:", test["bloom_day"].tolist())
error = (test["bloom_day"] - guess).abs()
print("Mean absolute error by hand:", round(error.mean(), 1))
print("Library:", round(mean_absolute_error(test["bloom_day"], guess), 1))
