marks = [72, 65, 88, 91, 54, 79]
pass_mark = 60
passed = []
for m in marks:
    if m >= pass_mark:
        passed.append(m)
print("Passed:", passed)
print("Number passed:", len(passed))
print("Number not passed:", len(marks) - len(passed))
