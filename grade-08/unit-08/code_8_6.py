items = ["Pencil", "Copy", "Eraser"]
prices = [20, 120, 15]
total = 0
for i in range(len(items)):
    print(f"{items[i]}: Rs. {prices[i]}")
    total = total + prices[i]
print(f"Total: Rs. {total}")
