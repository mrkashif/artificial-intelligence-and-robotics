import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
print(df.duplicated().sum())
print(df[df.duplicated(keep=False)])
df = df.drop_duplicates()
print(df.shape)
