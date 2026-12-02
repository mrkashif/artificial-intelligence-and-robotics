# Code 5.1: the safety rules of a mine robot, checked in priority order
def decide(stop_pressed, person_near, gas_level, battery):
    if stop_pressed:
        return "stop"
    if person_near:
        return "stop"
    if gas_level > 50:
        return "return and report"
    if battery < 15:
        return "return to charge"
    return "continue"

print(decide(True, False, 10, 80))
print(decide(False, True, 10, 80))
print(decide(False, False, 70, 80))
print(decide(False, False, 10, 12))
print(decide(False, False, 10, 80))
