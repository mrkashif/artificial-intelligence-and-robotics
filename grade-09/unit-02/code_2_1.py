# schedule.py: a small module that learns the busy hours of a geyser
def busy_hours(history, min_days):
    counts = {}
    for day in history:
        for hour in day:
            counts[hour] = counts.get(hour, 0) + 1
    hours = []
    for hour in sorted(counts):
        if counts[hour] >= min_days:
            hours.append(hour)
    return hours
