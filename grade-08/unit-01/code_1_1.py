level = int(input("Water level (0 to 100): "))
if level >= 70:
    print("Open one more gate")
elif level < 30:
    print("Close one gate")
else:
    print("Keep the gates as they are")
