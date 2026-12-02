import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
recent = df[df["year"] >= 2021]
print(recent[["year", "bloom_day", "harvest"]])
