import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
maund = df["unit"] == "maund"
df.loc[maund, "harvest"] = df.loc[maund, "harvest"] * 40
df.loc[maund, "unit"] = "kg"
print(df[df["year"] <= 2001][["year", "harvest", "unit"]])
