runs = int(input("Runs scored? "))
overs = int(input("Overs bowled? "))
balls = overs * 6
rate = runs / overs
print("Balls bowled:", balls)
print("Run rate:", rate, "runs per over")
