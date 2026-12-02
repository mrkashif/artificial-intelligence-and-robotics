import pandas as pd

df = pd.read_csv("kalam_clean.csv")
years = df["year"].to_numpy()
bloom = df["bloom_day"].to_numpy()
early = bloom < 50
print(early[-5:])
print(years[early])
print(bloom[early])
print(early.sum())
