km = int(input("Distance in kilometres? "))
card = input("Student card? Type yes or no: ")
if km <= 5:
    fare = 30
elif km <= 15:
    fare = 50
else:
    fare = 80
if card == "yes":
    fare = fare - 10
print("Your fare is", fare, "rupees.")
