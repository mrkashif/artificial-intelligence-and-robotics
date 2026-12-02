import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
rain = df["rain_mm"]
print(type(rain))
print(rain.head(3))
print(rain.mean().round(1), rain.min(), rain.max())
