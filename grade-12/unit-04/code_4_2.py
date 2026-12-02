# Code 4.2: Test the bias check on files with known answers
import pandas as pd

def recall_gap(file_name):
    data = pd.read_csv(file_name)
    suitable = data[data["suitable"] == 1]
    recall = suitable.groupby("school")["shortlisted"].mean()
    return round(recall.max() - recall.min(), 2)

files = ["camp_shortlist.csv", "camp_retest.csv", "camp_edge.csv"]
for name in files:
    gap = recall_gap(name)
    if gap > 0.1:
        print(name, "gap", gap, "Bias warning")
    else:
        print(name, "gap", gap, "Pass")
