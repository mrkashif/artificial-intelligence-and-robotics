from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from gauge import load
train, test = load()
y = test["level_cm"]
guess = [train["level_cm"].mean()] * len(test)
print("average:", round(mean_absolute_error(y, guess), 1),
      round(r2_score(y, guess), 2))
for cols in [["rain_mm"], ["rain_mm", "upstream_rain_mm"],
             ["rain_mm", "upstream_rain_mm", "upstream_yday_mm"]]:
    line = LinearRegression().fit(train[cols], train["level_cm"])
    guess = line.predict(test[cols])
    print("inputs:", len(cols), round(mean_absolute_error(y, guess), 1),
          round(r2_score(y, guess), 2))
print(line.coef_.round(2), round(line.intercept_, 1))
