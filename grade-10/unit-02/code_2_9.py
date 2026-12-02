import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

book = pd.read_csv("kalam_yearbook.csv")
train = book[book["year"] <= 2020]
test = book[book["year"] >= 2021]
features = ["frost_nights", "rain_mm"]
model = LinearRegression()
model.fit(train[features], train["yield_kg"])
print("Slopes:", model.coef_.round(1), "Intercept:", round(model.intercept_))
kilos = model.predict(test[features])
error = mean_absolute_error(test["yield_kg"], kilos)
print("Predicted:", kilos.round(-1))
print("Real:", test["yield_kg"].tolist())
print("Mean absolute error:", round(error), "kg")
spring = pd.DataFrame({"frost_nights": [2], "rain_mm": [250]})
kg = int(round(model.predict(spring)[0], -1))
print("New spring:", kg, "kg, give or take", int(round(error, -1)), "kg")
