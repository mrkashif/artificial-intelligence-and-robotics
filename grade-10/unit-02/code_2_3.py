import pandas as pd

book = pd.read_csv("fruit_market.csv")
grapes = sorted(book["grape_crates"])
biggest_gap = 0
cut = 0
for i in range(1, len(grapes)):
    gap = grapes[i] - grapes[i - 1]
    if gap > biggest_gap:
        biggest_gap = gap
        cut = grapes[i]
print("Biggest gap:", biggest_gap, "crates, below", cut)
high = book[book["grape_crates"] >= cut]
print("Weeks in the high-grape group:", high["week"].tolist())
