# Code 4.2: a cobot chooses its speed before every move
SLOW_DISTANCE = 1.5
FORCE_LIMIT = 30
readings = [(3.0, 0), (2.1, 0), (1.2, 0), (0.8, 4), (0.6, 35), (2.5, 0)]

def choose_speed(distance, force):
    if force > FORCE_LIMIT:
        return "STOP"
    elif distance < SLOW_DISTANCE:
        return "SLOW"
    else:
        return "FULL"

for distance, force in readings:
    print(distance, "m", force, "N:", choose_speed(distance, force))
