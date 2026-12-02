import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

air = pd.read_csv("aqi_winter.csv")
calm = air["wind_kmh"] < 5
print(air.groupby(calm)["aqi"].agg(["mean", "count"]).round(1))
sns.boxplot(x=calm, y=air["aqi"])
plt.title("AQI on calm and windy days (fictional data)")
plt.xlabel("Calm day: wind under 5 km/h")
plt.savefig("calm_days.png")
plt.show()
