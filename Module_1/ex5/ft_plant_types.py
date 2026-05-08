class Plant:

    def __init__(self, name: str,
                 height: float, age_days: int, growth: float) -> None:
        self.name = name
        self._height = height
        self._age_days = age_days
        self.growth = growth

    def show(self) -> None:
        print("{}: {}cm, {} days old"
              .format(self.name, self._height, self._age_days))

    def age(self) -> None:
        self._age_days += 1

    def grow(self) -> None:
        self._height += self.growth

    def get_age(self) -> int:
        return self._age_days

    def get_height(self) -> float:
        return self._height

    def set_height(self, new_height: float) -> None:
        if not isinstance(new_height, float):
            print(f"{self.name} height must be a decimal value")
            return
        if new_height < 0:
            print(f"{self.name}: Error, height can't be negative\n"
                  "Please set a positive value")
        else:
            self._height = new_height
            print(f"Height updated: {self._height}cm")

    def set_age_days(self, new_age_days: int) -> None:
        if not isinstance(new_age_days, int):
            print(f"{self.name} age_days must be an int value")
            return
        if new_age_days < 0:
            print(f"{self.name}: Error, age_days can't be negative\n"
                  "Please set a positive value")
        else:
            self._age_days = new_age_days
            print(f"age_days updated: {self._age_days} days")


class Flower(Plant):

    def __init__(self, name: str, height: float, age_days: int,
                 growth: float, color: str) -> None:
        super().__init__(name, height, age_days, growth)
        self._color = color
        self.is_bloomed = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self.is_bloomed:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def bloom(self) -> None:
        if not self.is_bloomed:
            self.is_bloomed = True


class Tree(Plant):

    def __init__(self, name: str, height: float, age_days: int,
                 growth: float, trunk_diameter: float) -> None:
        super().__init__(name, height, age_days, growth)
        self.diameter = round(trunk_diameter, 1)
        self.shade = [0.0, 0.0]

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.diameter}cm")

    def produce_shade(self) -> None:
        self.shade[0] = self._height
        self.shade[1] = self.diameter
        print(f"Tree {self.name} now produces a shade of {self.shade[0]}"
              f" long and {self.shade[1]}cm wide")


class Vegetable(Plant):

    def __init__(self, name: str, height: float, age_days: int,
                 growth: float, harvest_season: str) -> None:
        super().__init__(name, height, age_days, growth)
        self.harvest = harvest_season
        self.nutritionnal = 0

    def age(self) -> None:
        super().age()
        self.nutritionnal += 1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest}\n",
              f"Nutritional value: {self.nutritionnal}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 10.0, 6, 1.0, "blue")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 1.4, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, 5, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
