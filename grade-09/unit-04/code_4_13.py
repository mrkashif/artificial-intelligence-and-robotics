import statistics
import matplotlib.pyplot as plt
import towns

names = ["Quetta", "Sibi", "Gwadar"]
means = [statistics.mean(towns.quetta), statistics.mean(towns.sibi),
         statistics.mean(towns.gwadar)]
plt.bar(names, means)
plt.ylim(0, 50)
plt.ylabel("Mean of monthly maximums (C)")
plt.title("Mean only: the spread is not shown")
plt.show()
