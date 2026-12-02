# Code 4.4: an exoskeleton adds only the help that is needed
NEEDED = 100
HELP_LIMIT = 60
efforts = [30, 45, 55, 70, 85, 100]

for effort in efforts:
    motor = NEEDED - effort
    if motor > HELP_LIMIT:
        motor = HELP_LIMIT
    print("Patient", effort, "plus motor", motor, "makes", effort + motor)
