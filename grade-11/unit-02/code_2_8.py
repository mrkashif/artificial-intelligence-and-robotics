start_hour = 29.22
minutes = round(start_hour * 60)
day = minutes // 1440 + 1
hour = minutes // 60 % 24
minute = minutes % 60
print("Minutes from the start:", minutes)
print(f"Day {day} {hour:02d}:{minute:02d}")
