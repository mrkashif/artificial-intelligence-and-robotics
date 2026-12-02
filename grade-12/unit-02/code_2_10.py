import pandas as pd
import matplotlib.pyplot as plt

air = pd.read_csv("aqi_winter.csv")
plt.figure(figsize=(8, 3))
plt.plot(air["day"], air["aqi"], color="grey")
plt.axhline(air["aqi"].mean(), color="black", linestyle="--")
plt.title("Winter air, 120 days (fictional data)")
plt.xlabel("Day of winter, 1 November to 28 February")
plt.ylabel("AQI")
plt.tight_layout()
plt.savefig("winter_air.png")
plt.show()
print((air["aqi"] > air["aqi"].mean()).sum(), "days above the mean")
