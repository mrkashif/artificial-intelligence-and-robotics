import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("kalam_clean.csv")
plt.scatter(df["winter_temp"], df["bloom_day"])
plt.title("Warmer winter, earlier blossom")
plt.xlabel("Winter average (°C)")
plt.ylabel("Days after 1 March")
plt.show()
