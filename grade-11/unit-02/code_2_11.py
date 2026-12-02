import csv


def load_households(path):
    kanal = {}
    with open(path) as f:
        for row in csv.DictReader(f):
            kanal[row["household"]] = int(row["kanal"])
    return kanal


def clock(start_hour):
    minutes = round(start_hour * 60)
    day = minutes // 1440 + 1
    return f"Day {day} {minutes // 60 % 24:02d}:{minutes % 60:02d}"


def build_rota(kanal, week_hours=168):
    """Return a list of (name, hours, start) tuples."""
    total_kanal = sum(kanal.values())
    rota = []
    start = 0.0
    for name in kanal:
        hours = kanal[name] * week_hours / total_kanal
        rota.append((name, hours, start))
        start = start + hours
    return rota
