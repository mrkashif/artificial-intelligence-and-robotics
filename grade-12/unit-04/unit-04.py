# Artificial Intelligence and Robotics, Grade XII
# Unit 4: Capstone: Build for Your Community
#
# Every program from this unit, in book order.
# Keep this file in the same folder as the data files beside it, then run it.

# ---- Page 44: Stage 3 · A Rule From the Data ----
import pandas as pd
log = pd.read_csv("nullah_gauge.csv")
train = log[log["season"] == 1]
floods = train[train["level_cm"] >= 100]
print(len(floods), floods["upstream_rain_mm"].min())

# The book prints:
#   10 19.3

# ---- Page 44: Stage 3 · A Rule From the Data ----
test = log[log["season"] == 2]
warn = test["upstream_rain_mm"] >= 19
flood = test["level_cm"] >= 100
print((warn & flood).sum(), (~warn & flood).sum(), (warn & ~flood).sum())

# The book prints:
#   6 1 9

# ---- Page 48: Lab Time ----
def board(upstream_mm, warden_closed):
    if warden_closed:
        return "RED: road closed"
    if upstream_mm is None:
        return "AMBER: no reading today, take care"
    if upstream_mm >= 19:
        return "AMBER: water may rise today"
    return "GREEN: no warning today"

print(board(41.3, False))
print(board(18.7, True))
print(board(None, False))
print(board(0.0, False))

# The book prints:
#   AMBER: water may rise today
#   RED: road closed
#   AMBER: no reading today, take care
#   GREEN: no warning today
