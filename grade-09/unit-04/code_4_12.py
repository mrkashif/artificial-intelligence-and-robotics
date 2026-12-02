import matplotlib.pyplot as plt
import towns

plt.plot(towns.months, towns.quetta, marker="o", label="Quetta")
plt.plot(towns.months, towns.sibi, marker="o", label="Sibi")
plt.plot(towns.months, towns.gwadar, marker="o", label="Gwadar")
plt.ylim(0, 50)
plt.xlabel("Month")
plt.ylabel("Average maximum temperature (C)")
plt.title("Three towns, one year")
plt.legend()
plt.show()
