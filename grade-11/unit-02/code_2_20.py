from batch import Batch

b1 = Batch("B001", 32.3, 3)
b2 = Batch("B002", 27.6, 5)
print(b1.days_drying(10), b2.days_drying(10))
print(b1.status())
print(b1)
print(b2)
