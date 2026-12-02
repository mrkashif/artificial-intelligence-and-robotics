def read_kanal(text):
    try:
        value = int(text)
    except ValueError:
        return None, "not a whole number: " + text
    if value < 0:
        return None, "kanal cannot be negative"
    return value, "ok"


for typed in ["6", "six", "-2", "0"]:
    print(typed, read_kanal(typed))
