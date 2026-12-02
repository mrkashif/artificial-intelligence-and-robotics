import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("kalam_clean.csv")
avg = df.groupby("frost_nights")["yield_kg"].mean().round(-1).astype(int)
print(avg)
plt.bar(avg.index, avg.values)
plt.title("Average harvest and frost after blossom")
plt.xlabel("Frost nights after blossom")
plt.ylabel("Average harvest (kg)")
plt.show()
