import pandas as pd

air = pd.read_csv("aqi_winter.csv")
print(air.shape)
print(air.head(3))
print(air.isna().sum().sum())
print(round(air["aqi"].mean(), 1), air["aqi"].median())
