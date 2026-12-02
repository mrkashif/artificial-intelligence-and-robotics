import pandas as pd

df = pd.read_csv("kalam_clean.csv")
years = df["year"].to_numpy()
harvest = df["yield_kg"].to_numpy()
change = harvest[1:] - harvest[:-1]
print(change.shape)
print(years[-5:])
print(change[-5:])
