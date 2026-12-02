def evaluate(real, guess):
    tp = fp = fn = 0
    for i in range(len(real)):
        if real[i] == 1 and guess[i] == 1:
            tp = tp + 1
        if real[i] == 0 and guess[i] == 1:
            fp = fp + 1
        if real[i] == 1 and guess[i] == 0:
            fn = fn + 1
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    return round(precision, 3), round(recall, 3)

real = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0]
guess = [1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0]
print("Precision and recall:", evaluate(real, guess))
