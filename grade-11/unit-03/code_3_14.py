levels = [2, 3, 5, 8]
memory = 0
for level in levels:
    memory = 0.5 * memory + level
    print("level", level, "memory", memory)
if memory > 10:
    print("Warning: the river is rising.")
else:
    print("No warning.")
