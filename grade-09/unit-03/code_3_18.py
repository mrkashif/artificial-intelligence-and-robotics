with open("towns.txt", "a") as f:
    f.write("Jiwani\n")

with open("towns.txt") as f:
    for line in f:
        print(line.strip())
