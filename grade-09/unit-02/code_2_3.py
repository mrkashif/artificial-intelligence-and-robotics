# Code 2.3: learn the weekdays and the weekend separately
import schedule

weekdays = [[6, 7], [6, 7], [6, 7, 21], [6, 7], [6, 7, 13]]
weekend = [[8, 9], [8, 9, 21]]

print("Monday to Friday:", schedule.busy_hours(weekdays, 3))
print("Saturday and Sunday:", schedule.busy_hours(weekend, 2))
