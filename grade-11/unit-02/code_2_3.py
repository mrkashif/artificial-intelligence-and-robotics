text = input("Kanal of land: ")
kanal = int(text)
hours = kanal * 168 / 46
print("You typed", text, "and its type is", type(text))
print(f"{kanal} kanal gets {hours:.1f} hours")
print("As text: " + str(round(hours, 1)) + " hours")
