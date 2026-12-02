signal = ("red", "yellow", "green")
for colour in signal:
    print(colour)
choice = input("Type a colour: ")
if choice in signal:
    print(choice, "is a signal colour.")
else:
    print(choice, "is not a signal colour.")
