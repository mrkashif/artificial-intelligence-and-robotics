# tank.py: the functions of the Water Log
FILE = "tank_log.txt"
USE_A_DAY = 100
def to_litres(text):
    if not text.isdigit():
        return None
    n = int(text)
    if n > 2000:
        return None
    return n
def add_reading(log, date_text, litres):
    log.append({"date": date_text, "litres": litres})
def days_left(litres):
    return litres // USE_A_DAY
def save(log):
    with open(FILE, "w") as f:
        for row in log:
            f.write(row["date"] + "," + str(row["litres"]) + "\n")
def load():
    log = []
    try:
        with open(FILE) as f:
            for line in f:
                parts = line.strip().split(",")
                log.append({"date": parts[0], "litres": int(parts[1])})
    except FileNotFoundError:
        print("No log file yet. Starting a new one.")
    return log
def report(log):
    if len(log) == 0:
        return "The log is empty."
    last = log[-1]
    days = days_left(last["litres"])
    return "Last reading " + last["date"] + ": " + str(last["litres"]) + " litres, about " + str(days) + " days left"
