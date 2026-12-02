import matplotlib.pyplot as plt
import towns

plt.hist(towns.quetta, bins=6, range=(0, 60))
plt.xlabel("Average maximum temperature (C)")
plt.ylabel("Number of months")
plt.title("Quetta: how the year is spread")
plt.show()
