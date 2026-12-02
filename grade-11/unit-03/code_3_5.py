def neuron(inputs, weights, bias):
    total = bias
    for i in range(len(inputs)):
        total = total + inputs[i] * weights[i]
    return max(total, 0)

s = 0 / 10
t = -18 / 10
hidden = [neuron([s, t], [-1, 0], 1),
          neuron([s, t], [0, 1], 1),
          neuron([s, t], [1, 0], -1)]
print("Hidden layer:", hidden)
total = 2 * hidden[0] + 1 * hidden[1] - 2 * hidden[2] - 1.5
print("Output total:", total)
print("Open?", total > 0)
