import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("kalam_clean.csv")
recent = df[df["year"] >= 2021]
plt.bar(recent["year"], recent["yield_kg"])
plt.ylim(0, 9000)
plt.title("Harvest, 2021 to 2025")
plt.xlabel("Year")
plt.ylabel("Harvest (kg)")
plt.show()
