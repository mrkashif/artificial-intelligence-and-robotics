kg = 2
price = 1200
w = 0
step_size = 100
for round_no in range(1, 9):
    guess = w * kg
    error = price - guess
    print("Round", round_no, "weight =", w, "error =", error)
    if error > 0:
        w = w + step_size
    elif error < 0:
        w = w - step_size
print("Trained weight:", w)
print("Prediction for 3 kg:", w * 3)
