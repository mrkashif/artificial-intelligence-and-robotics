for week in range(1, 5):
    matches = int(input("Matches out of 20? "))
    percent = matches / 20 * 100
    print("Week", week, "agreement:", percent, "percent")
    if percent < 75:
        print("Warning: collect new data and train again.")
