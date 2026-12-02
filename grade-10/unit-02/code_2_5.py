import pandas as pd
from sklearn.linear_model import LinearRegression

book = pd.read_csv("kalam_yearbook.csv")
train = book[book["year"] <= 2020]
model = LinearRegression()
model.fit(train[["winter_temp"]], train["bloom_day"])
print("Slope:", round(model.coef_[0], 2))
print("Intercept:", round(model.intercept_, 2))
guess = model.predict(train[["winter_temp"]])
error = train["bloom_day"] - guess
print("Total of squared errors:", round((error ** 2).sum(), 1))
