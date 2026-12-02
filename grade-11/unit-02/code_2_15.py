import rota

kanal = rota.load_households("water_turns.csv")
plan = rota.build_rota(kanal)
for name, hours, start in plan:
    print(f"{name:12} {hours:5.1f} hours  {rota.clock(start)}")
name, hours, start = plan[-1]
print("Water off at", rota.clock(start + hours))
