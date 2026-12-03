def ask_date():
    while True:
        text = input("Date (YYYY-MM-DD)? ").strip()
        if len(text) == 10 and text[4] == "-" and text[7] == "-":
            return text
        print("Please type the date like 2026-06-15.")

def ask_temp():
    while True:
        text = input("Highest temperature in C? ").strip()
        if text.isdigit() and int(text) <= 60:
            return int(text)
        print("Please type a whole number from 0 to 60.")

date = ask_date()
temp = ask_temp()
print("Accepted:", date, temp)
