import tank

log = tank.load()
print("Readings in the file:", len(log))
print(log[0])
print(tank.report(log))
