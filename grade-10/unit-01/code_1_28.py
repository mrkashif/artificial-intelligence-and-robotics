import pandas as pd

df = pd.read_csv("kalam_clean.csv")
years = df["year"].to_numpy()
frost = df["frost_nights"].to_numpy()
harvest = df["yield_kg"].to_numpy()
hard = frost >= 4
gentle = frost <= 1
print(hard.sum(), gentle.sum())
print(round(harvest[hard].mean()), round(harvest[gentle].mean()))
both = (frost >= 4) & (harvest < 5500)
print(years[both])
