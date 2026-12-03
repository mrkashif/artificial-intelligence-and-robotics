def ground_pressure(mass, area):
    return mass / area

on_wheels = ground_pressure(40, 4 * 10)
on_tracks = ground_pressure(40, 2 * 50 * 8)
print("Wheels:", on_wheels, "kg per sq cm  Tracks:", on_tracks, "kg per sq cm")
print("Wheels press", round(on_wheels / on_tracks), "times harder")
