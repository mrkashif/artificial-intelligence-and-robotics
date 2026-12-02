from batch import Batch
from dried import DriedBatch
from rack import Rack

graded = DriedBatch("B007", 30.5, 1)
graded.record_moisture(15.9)
rack = Rack("B", 32)
rack.add(graded)
things = [Batch("B010", 25.0, 4), graded, rack]
for thing in things:
    print(thing.status())
print(len("apricot"), len([4, 2, 6]), len({"A": 1}))
