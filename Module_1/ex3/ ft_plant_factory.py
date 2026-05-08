class Plant:

    def __init__(self, name: str) -> None:
        self.name = name
        if self.name == "Rose":
            self.height = 25.0
            self.age_days_days = 30
            self.growth = 0.8
        elif self.name == "Oak":
            self.height = 200.0
            self.age_days_days = 365
            self.growth = 2.0
        elif self.name == "Cactus":
            self.height = 5.0
            self.age_days_days = 90
            self.growth = 0.1
        elif self.name == "Sunflower":
            self.height = 80.0
            self.age_days_days = 45
            self.growth = 1.2
        elif self.name == "Fern":
            self.height = 15.0
            self.age_days_days = 120
            self.growth = 0.6

    def show(self) -> None:
        print("{}: {}cm, {} days old".
              format(self.name, round(self.height, 1), self.age_days_days))

    def grow(self) -> None:
        self.height += self.growth

    def age_days(self) -> None:
        self.age_days_days += 1


if __name__ == '__main__':
    print("=== Plant Factory Output ===")
    rose = Plant("Rose")
    print("Created:", end=' ')
    rose.show()

    sunflower = Plant("Sunflower")
    print("Created:", end=' ')
    sunflower.show()

    cactus = Plant("Cactus")
    print("Created:", end=' ')
    cactus.show()

    oak = Plant("Oak")
    print("Created:", end=' ')
    oak.show()

    fern = Plant("Fern")
    print("Created:", end=' ')
    fern.show()
