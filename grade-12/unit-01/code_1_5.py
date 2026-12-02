import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
gauge = pd.read_csv("nullah_gauge.csv")
train = gauge[gauge["season"] == 1]
y = train["level_cm"]
for cols in [["rain_mm"], ["rain_mm", "upstream_rain_mm"]]:
    line = LinearRegression()
    line.fit(train[cols], y)
    guess = line.predict(train[cols])
    print(cols)
    print("  coefficients:", line.coef_.round(2), round(line.intercept_, 1))
    print("  MAE:", round(mean_absolute_error(y, guess), 1),
          "R2:", round(r2_score(y, guess), 2))
