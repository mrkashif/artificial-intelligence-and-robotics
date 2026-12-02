import seaborn as sns
import matplotlib.pyplot as plt
import towns

sns.set_theme()
sns.histplot(towns.quetta, bins=6, binrange=(0, 60))
plt.xlabel("Average maximum temperature (C)")
plt.ylabel("Number of months")
plt.title("Quetta: how the year is spread")
plt.show()
