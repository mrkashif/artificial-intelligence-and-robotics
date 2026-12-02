units = int(input("Units used this month? "))
if units <= 100:
    rate = 10
elif units <= 200:
    rate = 15
else:
    rate = 20
bill = units * rate
print("Rate:", rate, "rupees per unit")
print("Bill:", bill, "rupees")
