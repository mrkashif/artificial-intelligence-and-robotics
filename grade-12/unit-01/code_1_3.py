from sklearn.linear_model import LinearRegression
rain = [[0], [10], [20], [30], [40]]
level = [46, 52, 82, 96, 124]
line = LinearRegression()
line.fit(rain, level)
print("slope:", round(line.coef_[0], 2))
print("intercept:", round(line.intercept_, 2))
guess = line.predict([[25]])
print("25 mm of rain gives", round(guess[0], 1), "cm")
