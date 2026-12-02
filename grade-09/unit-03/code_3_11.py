import marks

subjects = {"English": 68, "Mathematics": 81, "Computer": 90}
total = 0
for name in subjects:
    total = total + subjects[name]
p = marks.percentage(total, 300)
print("Total:", total, "out of 300")
print("Percentage:", p)
print("Grade:", marks.grade(p))
