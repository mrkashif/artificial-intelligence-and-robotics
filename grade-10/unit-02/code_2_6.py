import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

book = pd.read_csv("kalam_yearbook.csv")
train = book[book["year"] <= 2020]
model = LinearRegression()
model.fit(train[["winter_temp"]], train["bloom_day"])
new = pd.DataFrame({"winter_temp": [-3.0, -2.0, 0.0]})
print("Predicted days:", model.predict(new).round(1))
plt.scatter(train["winter_temp"], train["bloom_day"])
plt.plot(train["winter_temp"], model.predict(train[["winter_temp"]]))
plt.xlabel("Winter average (°C)")
plt.ylabel("First blossom (days after 1 March)")
plt.savefig("code_2_6.png")
plt.show()
