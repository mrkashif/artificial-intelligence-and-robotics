# One reading every hour, in degrees Celsius
readings = [2, 8, 5]
low = 2
high = 8

outside = 0
for temp in readings:
    if temp < low or temp >= high:
        outside = outside + 1
        print("Outside the safe range:", temp)

print("Readings outside the range:", outside)
if outside > 0:
    print("Warning: a health worker must check this box.")
else:
    print("The box stayed in the safe range.")
