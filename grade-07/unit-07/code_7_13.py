umar = int(input("Runs by Umar? "))
ashar = int(input("Runs by Ashar? "))
alizeh = int(input("Runs by Alizeh? "))
highest = umar
if ashar > highest:
    highest = ashar
if alizeh > highest:
    highest = alizeh
print("The highest score is", highest)
