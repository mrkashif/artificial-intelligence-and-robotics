def fix_city(text):
    return text.strip().title()

def fix_date(text):
    text = text.strip()
    if "/" in text:
        parts = text.split("/")
        text = parts[2] + "-" + parts[1] + "-" + parts[0]
    return text

for name in ["quetta", "QUETTA", "Quetta "]:
    print("[" + name + "] ->", "[" + fix_city(name) + "]")
print(fix_date("15/06/2026"), fix_date("2026-06-15"))
