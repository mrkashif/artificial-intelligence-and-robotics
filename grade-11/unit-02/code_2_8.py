kanal = {"Rahim": 4, "Sakina": 2, "Ghulam": 6}
order = list(kanal)
flow_left = 70
i = 0
while flow_left > 0 and i < len(order):
    name = order[i]
    hours = kanal[name] * 14
    given = min(hours, flow_left)
    flow_left = flow_left - given
    print(name, "gets", given, "of", hours, "hours")
    i = i + 1
print("Households served:", i, "of", len(order))
