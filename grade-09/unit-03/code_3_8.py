def add_water(level, litres):
    level = level + litres
    return level

tank = 300
tank = add_water(tank, 200)
print("The tank now holds", tank, "litres.")
