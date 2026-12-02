total_kg = 0
total_rupees = 0
for sale in range(3):
    kg = int(input("Kilograms sold: "))
    rupees = int(input("Rupees paid: "))
    total_kg = total_kg + kg
    total_rupees = total_rupees + rupees
rate = total_rupees / total_kg
print("Learned rate:", rate, "rupees per kg")
new_kg = int(input("New order in kg: "))
print("Predicted price:", rate * new_kg, "rupees")
