import pandas as pd

book = pd.read_csv("fruit_market.csv")
X = book[["apple_crates", "grape_crates"]]
y = book["busy_week"]
print(X.head(3))
print(y.head(3).tolist())
print("Rows and columns in X:", X.shape)
print("Busy weeks:", (y == "yes").sum(), "of", len(y))
