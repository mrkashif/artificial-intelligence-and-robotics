from batch import Batch


class DriedBatch(Batch):
    def __init__(self, batch_id, weight_kg, tray_day):
        super().__init__(batch_id, weight_kg, tray_day)
        self._moisture_pct = None

    def record_moisture(self, value):
        if value < 5 or value > 40:
            raise ValueError(f"moisture {value}% is not a real reading")
        self._moisture_pct = value

    def grade(self):
        if self._moisture_pct is None:
            return "not measured"
        if self._moisture_pct < 16:
            return "A"
        if self._moisture_pct < 20:
            return "B"
        return "C"

    def status(self):
        return "grade " + self.grade()
