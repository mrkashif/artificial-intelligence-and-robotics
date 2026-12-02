hours = 29.22
if hours <= 0:
    kind = "no turn"
elif hours < 4:
    kind = "one daytime turn"
elif hours <= 12:
    kind = "one full turn"
else:
    kind = "split over two days"
print(hours, "hours:", kind)
