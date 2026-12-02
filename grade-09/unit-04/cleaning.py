# cleaning.py: the four cleaning functions of Codes 4.5 to 4.7, kept in one module.

def fix_city(text):
    return text.strip().title()

def fix_date(text):
    text = text.strip()
    if "/" in text:
        parts = text.split("/")
        text = parts[2] + "-" + parts[1] + "-" + parts[0]
    return text

def to_temp(text):
    try:
        value = float(text)
    except ValueError:
        return None
    if value > 60:
        value = value / 10
    if value < -20 or value > 60:
        return None
    return value

def drop_duplicates(rows):
    seen = []
    kept = []
    for row in rows:
        key = (row["date"], row["city"])
        if key not in seen:
            seen.append(key)
            kept.append(row)
    return kept
