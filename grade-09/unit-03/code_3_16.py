import tank

for typed in ["480", "abc", "-5", "5000", "0"]:
    print(typed, "->", tank.to_litres(typed))
