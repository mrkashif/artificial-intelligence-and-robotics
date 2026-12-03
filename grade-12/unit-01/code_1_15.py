rain = [0, 1, 2, 3, 4]
level = [46, 52, 82, 96, 124]
w = 0.0
b = 0.0
rate = 0.05
for epoch in range(1, 301):
    loss = 0
    grad_w = 0
    grad_b = 0
    for i in range(5):
        error = (w * rain[i] + b) - level[i]
        loss = loss + error ** 2 / 5
        grad_w = grad_w + 2 * error * rain[i] / 5
        grad_b = grad_b + 2 * error / 5
    w = w - rate * grad_w
    b = b - rate * grad_b
    if epoch in [1, 2, 10, 50, 300]:
        print(epoch, round(loss, 1), round(w, 2), round(b, 2))
