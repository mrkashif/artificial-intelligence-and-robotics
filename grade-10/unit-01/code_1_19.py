import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("kalam_clean.csv")
sns.scatterplot(data=df, x="winter_temp", y="bloom_day",
                hue="frost_nights", palette="crest")
plt.title("Warmer winter, earlier blossom")
plt.show()
