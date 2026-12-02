class Rack:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self._batches = []

    def add(self, batch):
        if len(self._batches) >= self.capacity:
            return False
        self._batches.append(batch)
        return True

    def batches(self):
        """Return a copy of the list, so callers cannot change it."""
        return list(self._batches)

    def status(self):
        return f"{len(self._batches)} of {self.capacity} places used"
