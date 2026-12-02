import pandas as pd

df = pd.read_csv("kalam_clean.csv")
years = df["year"].to_numpy()
bloom = df["bloom_day"].to_numpy()
harvest = df["yield_kg"].to_numpy()
print(round(bloom.mean(), 1), bloom.min(), bloom.max())
print(harvest.sum())
best = harvest.argmax()
print(best, years[best], harvest[best])
worst = harvest.argmin()
print(worst, years[worst], harvest[worst])
