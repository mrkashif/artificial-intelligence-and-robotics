marks = {"Alizeh": 88, "Umar": 72, "Ashar": 91}
name = input("New name? ")
score = int(input("New mark? "))
marks[name] = score
print(marks)
print("Average:", sum(marks.values()) / len(marks))
find = input("Find whose mark? ")
print(find, "has", marks.get(find, "no mark yet"))
