import math

upper = 30
lower = 20
targets = [(30, 30), (45, 30), (5, 5), (0, 50)]

for x, y in targets:
    d = math.sqrt(x * x + y * y)
    if d > upper + lower:
        print(x, y, round(d, 1), "Too far. Out of reach.")
    elif d < upper - lower:
        print(x, y, round(d, 1), "Too close. Out of reach.")
    else:
        print(x, y, round(d, 1), "Inside the workspace.")
