passed = 0
for student in range(1, 6):
    marks = int(input("Marks? "))
    if marks >= 33:
        passed = passed + 1
print("Students who passed:", passed, "out of 5")
