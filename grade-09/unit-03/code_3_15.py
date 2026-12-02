from marks import percentage, grade

class_marks = [412, 365, 290, 198, 455]
for obtained in class_marks:
    p = percentage(obtained, 500)
    print(obtained, p, grade(p))
