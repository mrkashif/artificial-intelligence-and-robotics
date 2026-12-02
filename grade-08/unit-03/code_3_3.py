dates = 0
figs = 0
for n in range(1, 4):
    label = input("Label of a neighbour? Type date or fig: ")
    if label == "date":
        dates = dates + 1
    else:
        figs = figs + 1
print("Votes for date:", dates)
print("Votes for fig:", figs)
if dates > figs:
    print("Prediction: date")
else:
    print("Prediction: fig")
