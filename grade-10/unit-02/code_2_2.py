import pandas as pd

book = pd.read_csv("fruit_market.csv")
busy = book["busy_week"] == "yes"
best_limit = 0
best_right = 0
for limit in [300, 400, 500, 600, 700]:
    said_busy = book["apple_crates"] > limit
    right = (said_busy == busy).sum()
    print("Busy if apples >", limit, "gives", right, "of 30 right")
    if right > best_right:
        best_limit = limit
        best_right = right
print("Learned rule: busy if apple crates >", best_limit)
