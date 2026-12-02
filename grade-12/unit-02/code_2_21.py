SLOTS = {"monday": [], "tuesday": ["11:00"],
         "wednesday": ["9:00", "12:00"], "thursday": ["10:00"]}
BOOKED = []

def free_slots(day):
    return SLOTS.get(day, [])

def book_slot(day, time):
    BOOKED.append(day + " at " + time)
    return "booked"

goal = "one lab slot for the coding club"
plan = ["monday", "tuesday", "wednesday", "thursday"]
for day in plan:
    slots = free_slots(day)
    if len(BOOKED) > 0:
        print(day, "-> goal met, nothing to do")
    elif len(slots) == 0:
        print(day, "-> no free slot")
    else:
        draft = day + " at " + slots[0]
        answer = input("Book " + draft + "? Type yes or no: ")
        if answer == "yes":
            print(book_slot(day, slots[0]), draft)
        else:
            print("not booked:", draft)
print("Goal:", goal)
print("Result:", BOOKED)
