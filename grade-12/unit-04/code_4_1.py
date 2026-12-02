# Code 4.1: Test a shortlisting model for bias
import pandas as pd

data = pd.read_csv("camp_shortlist.csv")
suitable = data[data["suitable"] == 1]
print("Suitable applicants:", len(suitable))
print("Recall, all groups:", round(suitable["shortlisted"].mean(), 2))
recall = suitable.groupby("school")["shortlisted"].mean()
print(recall)
gap = recall.max() - recall.min()
print("Recall gap:", round(gap, 2))
if gap > 0.1:
    print("Bias warning: fix and test again before release")
else:
    print("No large gap between the groups")
