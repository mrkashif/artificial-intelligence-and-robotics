def ground_pressure(mass, area):
    return mass / area

on_wheels = ground_pressure(40, 4 * 10)
on_tracks = ground_pressure(40, 2 * 50 * 8)
print("Wheels:", on_wheels, "kg  Tracks:", on_tracks, "kg")
print("Wheels press", round(on_wheels / on_tracks), "times harder")
