import statistics
import towns

slope, intercept = statistics.linear_regression(towns.quetta, towns.sibi)
print("slope:", round(slope, 2))
print("intercept:", round(intercept, 1))

quetta = 20
sibi = round(slope, 2) * quetta + round(intercept, 1)
print("Quetta", quetta, "C, so Sibi about", round(sibi, 1), "C")
