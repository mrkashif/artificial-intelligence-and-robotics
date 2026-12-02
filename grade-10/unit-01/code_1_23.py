import numpy as np
import pandas as pd

df = pd.read_csv("kalam_clean.csv")
bloom = df["bloom_day"].to_numpy()
harvest = df["yield_kg"].to_numpy()
maunds = harvest / 40
print(np.round(maunds[-5:], 1))
april = bloom - 30
print(april[-5:])
print(harvest[-5:] / 1000)
