import pandas as pd

air = pd.read_csv("aqi_winter.csv")
print(round(air["aqi"].mean(), 1), air["aqi"].median())
by_month = air.groupby("month", sort=False)["aqi"].mean()
print(by_month.round(1))
