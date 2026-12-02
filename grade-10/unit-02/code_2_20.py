import pandas as pd
import matplotlib.pyplot as plt

places = pd.read_csv("kp_places.csv")
print(places[["place", "jan_temp_c", "jul_temp_c", "rain_mm"]].head(3))
plt.scatter(places["jan_temp_c"], places["jul_temp_c"])
for i in range(len(places)):
    row = places.iloc[i]
    plt.annotate(row["place"], (row["jan_temp_c"], row["jul_temp_c"]))
plt.xlabel("January mean (°C)")
plt.ylabel("July mean (°C)")
plt.savefig("code_2_20.png")
plt.show()
