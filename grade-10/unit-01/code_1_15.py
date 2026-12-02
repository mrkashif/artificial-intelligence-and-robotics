import pandas as pd

df = pd.read_csv("kalam_clean.csv")
print(df.shape)
print(df.duplicated().sum(), df.isna().sum().sum())
print(df["unit"].value_counts())
print(df["winter_temp"].max(), df["yield_kg"].min())
