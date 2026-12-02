import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("kalam_clean.csv")
plt.plot(df["year"], df["bloom_day"], marker="o")
plt.title("First blossom, 1996 to 2025")
plt.xlabel("Year")
plt.ylabel("Days after 1 March")
plt.show()
