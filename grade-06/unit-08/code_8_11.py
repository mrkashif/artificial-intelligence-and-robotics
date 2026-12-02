samosa_price = 30
juice_price = 50
samosas = int(input("How many samosas? "))
juices = int(input("How many juice packs? "))
total = samosa_price * samosas + juice_price * juices
print()
print("=== SCHOOL TUCK SHOP ===")
print("Samosas:", samosas, "at", samosa_price, "rupees each")
print("Juice packs:", juices, "at", juice_price, "rupees each")
print("------------------------")
print("Total bill:", total, "rupees")
print("Thank you. Please come again.")
