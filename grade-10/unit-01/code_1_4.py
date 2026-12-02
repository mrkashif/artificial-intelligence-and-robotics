import pandas as pd

df = pd.read_csv("kalam_yearbook_typed.csv")
print(df.shape)
print(list(df.columns))
print(df.tail(3))
