def ground_pressure(mass, area):
    return mass / area

limit = 0.1
robots = [["Rover A", 40, 800], ["Rover B", 40, 40], ["Scout", 12, 160],
          ["Carrier", 90, 600], ["Crawler", 20, 200]]
for name, mass, area in robots:
    pressure = ground_pressure(mass, area)
    if pressure > limit:
        print(name, round(pressure, 3), "kg per sq cm: it sinks")
    else:
        print(name, round(pressure, 3), "kg per sq cm: it is safe")
