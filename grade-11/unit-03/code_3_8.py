import pandas as pd

log = pd.read_csv("road_log.csv")
s = log["snowfall_cm"] / 10
t = log["min_temp_c"] / 10
total = -0.08 * s + 0.04 * t + 0.1
guess = (total > 0).astype(int)
print("First four guesses:", guess[:4].tolist())
print("First four answers:", log["open"][:4].tolist())
print("Right:", int((guess == log["open"]).sum()), "of", len(log))
