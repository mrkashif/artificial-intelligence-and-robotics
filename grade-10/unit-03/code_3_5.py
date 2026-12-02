import math

def hand(shoulder, elbow):
    a = math.radians(shoulder)
    b = math.radians(shoulder + elbow)
    x = 15 * math.cos(a) + 10 * math.cos(b)
    y = 15 * math.sin(a) + 10 * math.sin(b)
    return round(x, 1), round(y, 1)

poses = [(0, 0), (90, 0), (30, 45), (60, 60), (45, -90)]
for shoulder, elbow in poses:
    x, y = hand(shoulder, elbow)
    print(shoulder, elbow, x, y)
