import math

def hand(shoulder, elbow):
    a = math.radians(shoulder)
    b = math.radians(shoulder + elbow)
    x = 30 * math.cos(a) + 20 * math.cos(b)
    y = 30 * math.sin(a) + 20 * math.sin(b)
    return round(x, 1), round(y, 1)

print("S", "E", "x", "y")
for shoulder in [0, 45, 90]:
    for elbow in [0, 45, 90]:
        x, y = hand(shoulder, elbow)
        print(shoulder, elbow, x, y)
