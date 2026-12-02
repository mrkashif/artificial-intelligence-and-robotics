import matplotlib.pyplot as plt
import towns

plt.scatter(towns.quetta, towns.sibi)
plt.xlabel("Quetta monthly maximum (C)")
plt.ylabel("Sibi monthly maximum (C)")
plt.title("One dot for each month of the year")
plt.show()
