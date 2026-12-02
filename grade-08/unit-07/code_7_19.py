hours = [1, 2, 3, 4, 5]
marks = [10, 20, 30, 40, 50]
w = 0.0
learning_rate = 0.01
for round_no in range(1, 11):
    total_error = 0
    for i in range(len(hours)):
        guess = w * hours[i]
        error = marks[i] - guess
        w = w + learning_rate * error * hours[i]
        total_error = total_error + abs(error)
    print("Round", round_no, "dial =", round(w, 2),
          "error =", round(total_error, 1))
print("Prediction for 6 hours:", round(w * 6))
