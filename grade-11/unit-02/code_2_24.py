from batch import Batch
from rack import Rack

rack = Rack("A", 2)
print(rack.add(Batch("B001", 32.3, 3)))
print(rack.add(Batch("B002", 27.6, 5)))
print(rack.add(Batch("B003", 21.1, 6)))
copy = rack.batches()
copy.append(Batch("B004", 18.8, 2))
print(rack.status())
print(rack.batches()[0])
