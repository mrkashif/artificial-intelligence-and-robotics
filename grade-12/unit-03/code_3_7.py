def decide(tilt, signal, reading_ok):
    if not reading_ok:
        return "Stop. Call the team."
    if not signal:
        return "Back up to the last signal. Wait."
    if tilt >= 20:
        return "Too steep. Stop. Call the team."
    return "Drive one short step."

tests = [[21, True, True, "Too steep. Stop. Call the team."],
         [20, True, True, "Drive one short step."],
         [25, False, True, "Back up to the last signal. Wait."],
         [5, True, False, "Stop. Call the team."]]
for tilt, signal, reading_ok, expected in tests:
    actual = decide(tilt, signal, reading_ok)
    if actual == expected:
        print("PASS", tilt, signal, reading_ok)
    else:
        print("FAIL", tilt, signal, reading_ok, "got:", actual)
