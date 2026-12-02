import math
import statistics

temps = [38, 51, 44, 33, 47, 41]
mean = statistics.mean(temps)
print(mean)
print(round(mean, 1), statistics.median(temps))
print(math.ceil(130 / 40), "buses for 130 students")
print(math.floor(7.9), math.sqrt(81))
