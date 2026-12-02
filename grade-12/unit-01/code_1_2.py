rain = [0, 10, 20, 30, 40]
level = [46, 52, 82, 96, 124]
x_mean = sum(rain) / len(rain)
y_mean = sum(level) / len(level)
top = 0
bottom = 0
for i in range(len(rain)):
    top = top + (rain[i] - x_mean) * (level[i] - y_mean)
    bottom = bottom + (rain[i] - x_mean) ** 2
slope = top / bottom
intercept = y_mean - slope * x_mean
print("slope:", slope, "intercept:", intercept)
