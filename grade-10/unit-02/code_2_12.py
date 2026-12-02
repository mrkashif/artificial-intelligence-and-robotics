import pandas as pd

book = pd.read_csv("kalam_yearbook.csv")
book["good"] = book["yield_kg"] >= 6500
book["rule"] = book["frost_nights"] <= 3
right = (book["good"] == book["rule"]).sum()
print("Right:", right, "of", len(book))
wrong = book[book["good"] != book["rule"]]
print(wrong[["year", "frost_nights", "yield_kg"]])
