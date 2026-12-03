def share(total, people):
    return total / people


costs = {"bus": 1200, "lunch": 850, "tickets": 400}
total = 0
for item in costs:
    total = total + costs[item]
    if costs[item] > 1000:
        print(item, "costs more than 1000")
print("Total:", total)
print("Each of 5 pays:", share(total, 5))
