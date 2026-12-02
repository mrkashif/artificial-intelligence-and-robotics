import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
print(df["unit"].value_counts())
print(df.loc[df["unit"] == "maund", ["year", "harvest"]])
