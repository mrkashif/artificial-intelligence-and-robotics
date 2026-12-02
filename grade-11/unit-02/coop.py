class Cooperative:
    def __init__(self, name):
        self.name = name
        self.racks = {}

    def add_rack(self, rack):
        self.racks[rack.name] = rack

    def find(self, batch_id):
        for rack in self.racks.values():
            for batch in rack.batches():
                if batch.batch_id == batch_id:
                    return batch
        return None

    def record(self, batch_id, moisture):
        batch = self.find(batch_id)
        if batch is None:
            return "no such batch"
        batch.record_moisture(moisture)
        return batch_id + " graded " + batch.grade()

    def week_report(self):
        counts = {"A": 0, "B": 0, "C": 0, "not measured": 0}
        for rack in self.racks.values():
            for batch in rack.batches():
                grade = batch.grade()
                counts[grade] = counts[grade] + 1
        return counts
