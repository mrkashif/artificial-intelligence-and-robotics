# Code 5.2: a version with a bug. Find it.
def decide(stop_pressed, person_near, gas_level, battery):
    if stop_pressed:
        return "stop"
    if battery < 15:
        return "return to charge"
    if person_near:
        return "stop"
    if gas_level > 50:
        return "return and report"
    return "continue"

print(decide(False, True, 10, 12))
