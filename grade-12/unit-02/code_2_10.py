import pandas as pd

air = pd.read_csv("aqi_winter.csv")
by_month = air.groupby("month", sort=False)["aqi"].mean()
print(by_month.round(1))
