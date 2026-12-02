# Code 4.3: Find survey rows that point to one or two people
import pandas as pd

survey = pd.read_csv("club_survey.csv")
print("Rows:", len(survey))
sizes = survey.groupby(["age", "sector", "section"]).size()
small = sizes[sizes < 3]
print("Groups smaller than 3:", len(small))
print("Rows in those groups:", small.sum())
smaller = survey.drop(columns=["sector"])
sizes2 = smaller.groupby(["age", "section"]).size()
print(sizes2)
print("Smallest group now:", sizes2.min())
