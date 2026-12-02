agree = 0
for photo in range(1, 5):
    first = input("Label from grader 1? ")
    second = input("Label from grader 2? ")
    if first == second:
        agree = agree + 1
print("The graders agree on", agree, "of 4 photographs.")
print("Agreement:", agree / 4 * 100, "percent")
