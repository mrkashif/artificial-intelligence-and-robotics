length = 4.5
colour = 8
grams = 12
w1 = 2
w2 = 1
w3 = 0.5
bias = -20
total = length * w1 + colour * w2 + grams * w3 + bias
print("Total:", total)
if total > 0:
    print("Grade A")
else:
    print("Reject")
