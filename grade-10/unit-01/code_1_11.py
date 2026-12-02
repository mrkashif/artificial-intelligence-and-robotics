import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
print(df[df["winter_temp"] > 5])
# The year-book says -1.7 for 2013
df.loc[df["year"] == 2013, "winter_temp"] = -1.7
print(df["winter_temp"].max())
