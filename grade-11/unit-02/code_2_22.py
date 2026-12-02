class Rack:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.batches = []

    def add(self, batch_id):
        if len(self.batches) >= self.capacity:
            return False
        self.batches.append(batch_id)
        return True


rack = Rack("A", 2)
print(rack.add("B001"), rack.add("B002"), rack.add("B003"))
rack.batches.append("B004")
print(len(rack.batches), "batches on a rack for", rack.capacity)
