score = 0
for i in range(1, 4):
    print("Work out 7 x", i)
    answer = int(input("Your answer? "))
    if answer == 7 * i:
        print("Correct!")
        score = score + 1
    else:
        print("Not quite. The answer is", 7 * i)
print("You scored", score, "out of 3")
