import pandas as pd
import matplotlib.pyplot as plt

book = pd.read_csv("kalam_yearbook.csv")
train = book[book["year"] <= 2020]
good = train[train["yield_kg"] >= 6500]
poor = train[train["yield_kg"] < 6500]
print("Good years:", len(good), " Other years:", len(poor))
plt.scatter(good["frost_nights"], good["rain_mm"], marker="o", label="good")
plt.scatter(poor["frost_nights"], poor["rain_mm"], marker="s", label="other")
plt.axvline(3.5, color="black")
plt.xlabel("Frost nights after blossom")
plt.ylabel("Spring rain (mm)")
plt.legend()
plt.savefig("code_2_11.png")
plt.show()
