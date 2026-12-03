# Code 4.3: Find the share of the class that chose each role
import pandas as pd

choices = pd.read_csv("class_roles.csv")
print("Students:", len(choices))
counts = choices["role"].value_counts()
shares = counts / len(choices)
print(shares.round(2))
print("Shares add up to:", round(shares.sum(), 2))
