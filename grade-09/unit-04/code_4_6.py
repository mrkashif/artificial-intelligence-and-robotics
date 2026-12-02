def to_temp(text):
    try:
        value = float(text)
    except ValueError:
        return None
    if value > 60:
        value = value / 10
    if value < -20 or value > 60:
        return None
    return value

for t in ["38", "", "forty-one", "450", "4500"]:
    print("[" + t + "] ->", to_temp(t))
