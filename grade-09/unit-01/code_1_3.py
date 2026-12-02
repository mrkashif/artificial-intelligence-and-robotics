wakes = 2000     # times the camera wakes in a day
one_in = 50      # one wake in fifty has an animal in it
card = 8000      # pictures the memory card can hold

saved = wakes
print("No check:  ", saved, "a day,", int(card / saved), "days")

saved = int(wakes / one_in)
print("With check:", saved, "a day,", int(card / saved), "days")
