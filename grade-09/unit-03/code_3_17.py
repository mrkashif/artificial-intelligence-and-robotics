with open("towns.txt") as f:
    text = f.read()
print(text)

with open("towns.txt") as f:
    for line in f:
        print(line.strip(), len(line), len(line.strip()))
