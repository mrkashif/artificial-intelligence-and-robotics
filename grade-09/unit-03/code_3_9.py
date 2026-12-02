def percentage(obtained, total):
    return round(obtained / total * 100, 1)

def grade(percent):
    if percent >= 80:
        return "A"
    if percent >= 60:
        return "B"
    if percent >= 40:
        return "C"
    return "F"

p = percentage(372, 500)
print("Percentage:", p)
print("Grade:", grade(p))
