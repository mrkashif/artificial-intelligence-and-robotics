total = 0
for subject in range(1, 6):
    marks = int(input("Marks out of 100? "))
    total = total + marks
average = total / 5
print("Total:", total, "out of 500")
print("Average:", average)
