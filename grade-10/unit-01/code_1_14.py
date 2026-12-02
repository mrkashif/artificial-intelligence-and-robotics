import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
df = df.drop_duplicates()
df.loc[df["year"] == 2013, "winter_temp"] = -1.7
df.loc[df["year"] == 2009, "frost_nights"] = 5
df["frost_nights"] = df["frost_nights"].astype(int)
maund = df["unit"] == "maund"
df.loc[maund, "harvest"] = df.loc[maund, "harvest"] * 40
df.loc[maund, "unit"] = "kg"
df = df.reset_index(drop=True)
df = df.rename(columns={"harvest": "yield_kg"})
df.to_csv("kalam_clean.csv", index=False)
print("Saved", df.shape[0], "rows")
