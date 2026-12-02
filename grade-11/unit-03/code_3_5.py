def step(total):
    if total > 0:
        return 1
    return 0

def relu(total):
    if total > 0:
        return total
    return 0

print("total step relu")
for total in [-2, -0.5, 0, 0.5, 2]:
    print(total, step(total), relu(total))
