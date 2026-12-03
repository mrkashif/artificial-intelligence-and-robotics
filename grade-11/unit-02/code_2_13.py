import rota

tests = [(0, "Day 1 00:00"), (24, "Day 2 00:00"),
         (29.22, "Day 2 05:13"), (168, "Day 8 00:00")]
for hours, expected in tests:
    got = rota.clock(hours)
    print(hours, got, got == expected)

plan = rota.build_rota({"Rahim": 4, "Sakina": 2, "Ghulam": 6})
name, hours, start = plan[-1]
assert round(start + hours, 2) == 168
print("Total check passed")
