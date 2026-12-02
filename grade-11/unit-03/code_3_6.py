days = [[0.0, -1.8, 1], [0.0, 0.48, 1], [0.8, -1.72, 0], [0.5, -2.12, 0]]
w_snow = 0.0
w_temp = 0.0
bias = 0.0
print("epoch wrong w_snow w_temp bias")
for epoch in range(1, 4):
    wrong = 0
    for s, t, answer in days:
        total = w_snow * s + w_temp * t + bias
        if total > 0:
            guess = 1
        else:
            guess = 0
        error = answer - guess
        if error != 0:
            wrong = wrong + 1
        w_snow = w_snow + 0.1 * error * s
        w_temp = w_temp + 0.1 * error * t
        bias = bias + 0.1 * error
    print(epoch, wrong, round(w_snow, 3), round(w_temp, 3), round(bias, 3))
