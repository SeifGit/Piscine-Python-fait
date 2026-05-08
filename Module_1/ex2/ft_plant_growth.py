class Plant:

    def __init__(self, name: str, height: float, age_days_days: int) -> None:
        self.name = name
        self.height = height
        self.age_days_days = age_days_days

    def show(self) -> None:
        print("{}: {}cm, {} days old".
              format(self.name, round(self.height, 1), self.age_days_days))

    def grow(self) -> float:
        if self.name == "Rose":
            self.height += 0.8
            return 0.8
        elif self.name == "Sunflower":
            self.height += 1.2
            return 1.2
        elif self.name == "Cactus":
            self.height += 0.1
            return 0.1
        return 0.0

    def age_days(self) -> None:
        self.age_days_days += 1


if __name__ == '__main__':
    p1 = Plant("Rose", 25, 30)
    p2 = Plant("Sunflower", 80, 45)
    p3 = Plant("Cactus", 15, 120)
    print("=== Garden Plant Growth ===")
    p1.show()

    total = 0.0
    for i in range(1, 7 + 1):
        print("=== Day {} ===".format(i))
        total += p1.grow()
        p1.age_days()
        p1.show()
    print("Growth this week: {}cm".format(total))
