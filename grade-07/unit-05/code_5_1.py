start_level = 80
use_per_hour = 10
reserve = 20
spare = start_level - reserve
hours = spare / use_per_hour
print("Charge it can spend:", spare, "percent")
print("Hours of work:", hours)
