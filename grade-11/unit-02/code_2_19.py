class Batch:
    def __init__(self, batch_id, weight_kg, tray_day):
        self.batch_id = batch_id
        self.weight_kg = weight_kg
        self.tray_day = tray_day

    def days_drying(self, today):
        return today - self.tray_day

    def status(self):
        return "drying"

    def __str__(self):
        text = f"Batch {self.batch_id}: {self.weight_kg} kg"
        return text + f", tray day {self.tray_day}"
