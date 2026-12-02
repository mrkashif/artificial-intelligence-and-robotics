import numpy as np
import pandas as pd

log = pd.read_csv("road_log.csv")
s = log["snowfall_cm"] / 10
t = log["min_temp_c"] / 10
h1 = np.maximum(-1 * s + 0 * t + 1, 0)
h2 = np.maximum(0 * s + 1 * t + 1, 0)
h3 = np.maximum(1 * s + 0 * t - 1, 0)
total = 2 * h1 + 1 * h2 - 2 * h3 - 1.5
guess = (total > 0).astype(int)
print(round(total[0], 2), round(total[3], 2))
print(int((guess == log["open"]).sum()), "of", len(log), "days right")
