import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
print(df[df["frost_nights"].isna()])
# The year-book says 5 for 2009
df.loc[df["year"] == 2009, "frost_nights"] = 5
df["frost_nights"] = df["frost_nights"].astype(int)
print(df["frost_nights"].isna().sum())
