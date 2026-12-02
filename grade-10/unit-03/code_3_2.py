import math

upper = 30   # shoulder to elbow, cm
lower = 20   # elbow to gripper, cm
elbow = 45   # degrees, held still

for shoulder in range(0, 91, 30):
    a = math.radians(shoulder)
    b = math.radians(shoulder + elbow)
    x = upper * math.cos(a) + lower * math.cos(b)
    y = upper * math.sin(a) + lower * math.sin(b)
    print(shoulder, round(x, 1), round(y, 1))
