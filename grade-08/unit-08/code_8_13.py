full = input("Full name: ").strip()
parts = full.split()
first = parts[0].title()
last = parts[-1].title()
print(first, last)
initials = ""
for p in parts:
    initials = initials + p[0].upper() + "."
print(initials)
