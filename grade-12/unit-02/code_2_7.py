import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

frames = pd.read_csv("margalla_frames.csv")
animals = frames[frames["label"] != "empty"]
sns.countplot(data=animals, x="hour", hue="label", order=range(24))
plt.title("Animal frames by hour (fictional data)")
plt.savefig("frames_by_hour.png")
plt.show()

daytime = animals[(animals["hour"] >= 8) & (animals["hour"] <= 17)]
print(len(animals), len(daytime))
