print("== SORTER IMPROVEMENT CHECK ==")
total = int(input("How many testing cards? "))
first = int(input("Correct in test 1? "))
second = int(input("Correct in test 2? "))
accuracy1 = first * 100 / total
accuracy2 = second * 100 / total
print("Test 1 accuracy:", accuracy1, "percent")
print("Test 2 accuracy:", accuracy2, "percent")
print("The accuracy went up by", accuracy2 - accuracy1)
