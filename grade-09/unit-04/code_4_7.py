def drop_duplicates(rows):
    seen = []
    kept = []
    for row in rows:
        key = (row["date"], row["city"])
        if key not in seen:
            seen.append(key)
            kept.append(row)
    return kept

days = [{"date": "2026-06-20", "city": "Quetta", "max_temp_c": 40.0},
        {"date": "2026-06-20", "city": "Quetta", "max_temp_c": 40.0},
        {"date": "2026-06-21", "city": "Quetta", "max_temp_c": 41.0}]
print(len(days), "rows ->", len(drop_duplicates(days)), "rows")
