def recurrent(levels):
    memory = 0
    for level in levels:
        memory = 0.5 * memory + level
    return memory

rising = [2, 3, 5, 8]
falling = [8, 5, 3, 2]
print("Feedforward:", sum(rising), sum(falling))
print("Recurrent:", recurrent(rising), recurrent(falling))
