def band(temp):
    if temp >= 45:
        return "red"
    if temp >= 40:
        return "orange"
    if temp >= 35:
        return "yellow"
    return "none"

for t in [51, 44, 38, 33]:
    print(t, band(t))
