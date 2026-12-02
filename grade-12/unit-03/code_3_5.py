def decide(tilt, signal, reading_ok):
    if not reading_ok:
        return "Stop. Call the team."
    if not signal:
        return "Back up to the last signal. Wait."
    if tilt > 20:
        return "Too steep. Stop. Call the team."
    return "Drive one short step."

tests = [[5, True, True], [25, True, True], [20, True, True],
         [5, False, True], [5, True, False]]
for tilt, signal, reading_ok in tests:
    print(tilt, signal, reading_ok, "->", decide(tilt, signal, reading_ok))
