import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
cols = ["winter_temp", "bloom_day", "harvest"]
print(df[cols].describe().round(1))
