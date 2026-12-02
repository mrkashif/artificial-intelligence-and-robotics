TIMETABLE = {"monday": "English, Maths, Physics, Urdu",
             "tuesday": "Maths, Lab, Lab, English",
             "wednesday": "Physics, Chemistry, Urdu, Computer Science",
             "thursday": "Chemistry, Lab, Lab, Pakistan Studies",
             "friday": "English, Maths, Computer Science"}

def lookup_timetable(day):
    return TIMETABLE.get(day)

goal = "Computer Science"
plan = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]
found = []
for day in plan:
    periods = lookup_timetable(day)
    if periods is None:
        print(day, "-> no timetable, ask the office")
    elif goal in periods:
        print(day, "-> yes")
        found.append(day)
    else:
        print(day, "-> no")
print(goal, "is on:", found)
