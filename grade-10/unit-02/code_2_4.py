import pandas as pd

last_year = pd.DataFrame({
    "attendance": [96, 90, 85, 92, 70, 66, 88, 78, 60, 95, 72, 80],
    "result": ["pass", "pass", "pass", "pass", "pass", "fail",
               "fail", "pass", "fail", "pass", "pass", "fail"]})
passed = last_year["result"] == "pass"
for limit in [60, 70, 80, 90]:
    said_pass = last_year["attendance"] >= limit
    right = (said_pass == passed).sum()
    print("Pass if attendance >=", limit, "gives", right, "of 12 right")
