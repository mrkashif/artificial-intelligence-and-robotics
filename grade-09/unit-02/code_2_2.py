# Code 2.2: learn a geyser schedule with our own module
import schedule

# hours when hot water was used, one list for each day (Monday to Sunday)
week = [[6, 7], [6, 7], [6, 7, 21], [6, 7], [6, 7, 13], [8, 9], [8, 9, 21]]

learned = schedule.busy_hours(week, 3)
print("Hot water is used at:", learned)
