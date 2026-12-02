# Code 4.1: find the cheapest route on a grid
grid = ["RSR",
        "SBR",
        "RRS"]
price = {"R": 1, "S": 3, "B": 5}
start = (2, 0)
goal = (0, 2)

def name(square):
    row, col = square
    return "ABCDE"[col] + str(row + 1)

cost = {start: 0}
came_from = {}
settled = []
while goal not in settled:
    now = None
    for square in cost:
        if square not in settled:
            if now is None or cost[square] < cost[now]:
                now = square
    settled.append(now)
    print("Settle", name(now), "at cost", cost[now])
    row, col = now
    for r, c in [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]:
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] != "X":
            new = cost[now] + price[grid[r][c]]
            if (r, c) not in cost or new < cost[(r, c)]:
                cost[(r, c)] = new
                came_from[(r, c)] = now

square = goal
while square != start:
    print(name(square), "came from", name(came_from[square]))
    square = came_from[square]
print("Total cost:", cost[goal])
