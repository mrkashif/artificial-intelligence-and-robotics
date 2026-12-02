bill = int(input("Bill in rupees? "))
if bill >= 1000:
    bill = bill - 100
    print("You get 100 rupees off.")
print("Please pay", bill, "rupees.")
