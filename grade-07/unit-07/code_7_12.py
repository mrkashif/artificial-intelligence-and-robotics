marks = int(input("Marks out of 100? "))
attendance = int(input("Attendance in percent? "))
if attendance >= 75:
    if marks >= 33:
        print("Result: Pass")
    else:
        print("Result: Fail. Marks are below 33.")
else:
    print("Result: Fail. Attendance is below 75 percent.")
