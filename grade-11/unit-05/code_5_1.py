# Code 5.1: A fairness check on a triage model
large = [(True, True), (False, False), (True, True), (False, False)]
small = [(False, True), (True, True), (False, False), (False, False)]

def recall(pairs):
    urgent = 0
    found = 0
    for said, really in pairs:
        if really:
            urgent = urgent + 1
            if said:
                found = found + 1
    return found * 100 / urgent

print("All clinics:", recall(large + small), "percent")
groups = {"large": large, "small": small}
for name, pairs in groups.items():
    score = recall(pairs)
    print(name, "clinics:", score, "percent")
    if score < 80:
        print("  Too low: check this group.")
    else:
        print("  Passes the check.")
