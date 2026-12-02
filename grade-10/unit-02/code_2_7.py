import pandas as pd
from sklearn.linear_model import LinearRegression

survey = pd.DataFrame({
    "hours": [2, 3, 4, 5, 6, 7, 8, 9, 10, 12],
    "marks": [15, 20, 21, 26, 27, 30, 34, 33, 38, 44]})
model = LinearRegression()
model.fit(survey[["hours"]], survey["marks"])
print("Slope:", round(model.coef_[0], 1), "marks for each hour")
print("Intercept:", round(model.intercept_, 1), "marks")
new = pd.DataFrame({"hours": [5, 11]})
print("Predicted marks:", model.predict(new).round())
