class Batch:
    def __init__(self, batch_id, weight_kg, tray_day):
        self.batch_id = batch_id
        self.weight_kg = weight_kg
        self.tray_day = tray_day


b1 = Batch("B001", 32.3, 3)
b2 = Batch("B002", 27.6, 5)
print(b1.batch_id, b1.weight_kg)
print(b2.batch_id, b2.tray_day)
b1.weight_kg = 30.5
print(b1.weight_kg, b2.weight_kg)
