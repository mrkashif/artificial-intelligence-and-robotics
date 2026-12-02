import statistics
import towns

def five_numbers(values):
    s = sorted(values)
    half = len(s) // 2
    lower = s[:half]
    upper = s[len(s) - half:]
    return [s[0], statistics.median(lower), statistics.median(s),
            statistics.median(upper), s[-1]]

for name, temps in [("Quetta", towns.quetta), ("Sibi", towns.sibi),
                    ("Gwadar", towns.gwadar)]:
    print(name, "mean", round(statistics.mean(temps), 1),
          "range", max(temps) - min(temps))
    print("  five numbers:", five_numbers(temps))
