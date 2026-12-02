from dried import DriedBatch

d1 = DriedBatch("B004", 18.8, 1)
print(d1.grade())
d1.record_moisture(9.5)
print(d1.days_drying(8), d1.grade())
print(d1)
try:
    d1.record_moisture(95)
except ValueError as error:
    print("Refused:", error)
print(d1.grade())
