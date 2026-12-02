class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def add_points(self, points):
        self.score = self.score + points

    def level(self):
        return self.score // 100 + 1


p1 = Player("Alizeh")
p2 = Player("Umar")
p1.add_points(60)
p1.add_points(70)
p2.add_points(40)
print(p1.name, p1.score, p1.level())
print(p2.name, p2.score, p2.level())
