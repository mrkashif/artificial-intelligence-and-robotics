# Artificial Intelligence and Robotics, Grade XII
# Unit 3: AI for Humanity
#
# Every program from this unit, in book order.
# Keep this file in the same folder as the data files beside it, then run it.

# ---- Page 31: Moving the Limit ----
import pandas as pd
log = pd.read_csv("nullah_gauge.csv")
flood = log["level_cm"] >= 100
for limit in [35, 25, 15]:
    warn = log["upstream_rain_mm"] >= limit
    caught = (warn & flood).sum()
    false_alarms = (warn & ~flood).sum()
    missed = (~warn & flood).sum()
    print(limit, caught, false_alarms, missed)

# The book prints:
#   35 7 0 10
#   25 12 3 5
#   15 17 25 0
