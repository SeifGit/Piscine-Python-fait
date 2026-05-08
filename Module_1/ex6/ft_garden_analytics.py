class Plant:

    @staticmethod
    def is_older_a_year(days: int) -> bool:
        if days < 0:
            print("Error: days can't be less than 0")
            return False
        if days < 365:
            return False
        else:
            return True

    @classmethod
    def anonymous_plant(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)

    def __init__(self, name: str,
                 height: float, age_days: int, growth: float) -> None:
        self.name = name
        self._height = height
        self._age_days = age_days
        self.growth = growth
        self.stats = self.Stats()

    class Stats:
        def __init__(self) -> None:
            self._age_count = 0
            self._grow_count = 0
            self._show_count = 0
            self._shade_count = 0

        def get_age_count(self) -> int:
            return self._age_count

        def get_grow_count(self) -> int:
            return self._grow_count

        def get_show_count(self) -> int:
            return self._show_count

        def get_shade_count(self) -> int:
            return self._shade_count

        def incr_age_count(self) -> None:
            self._age_count += 1

        def incr_grow_count(self) -> None:
            self._grow_count += 1

        def incr_show_count(self) -> None:
            self._show_count += 1

        def incr_shade_count(self) -> None:
            self._shade_count += 1

        def display_stats(self) -> None:
            print(f"Stats: {self._grow_count} grow, "
                  f"{self._age_count} age, {self._show_count} show")

        def display_stats_shade(self) -> None:
            print(f"Stats: {self._grow_count} grow, {self._age_count} age, "
                  f"{self._show_count} show\n {self._shade_count} shade")

    def show(self) -> None:
        print("{}: {}cm, {} days old"
              .format(self.name, self._height, self._age_days))
        self.stats.incr_show_count()

    def age(self, age: int = 1) -> None:
        self._age_days += age
        self.stats.incr_age_count()

    def grow(self) -> None:
        self._height += self.growth
        self.stats.incr_grow_count()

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


class Seed(Flower):

    def __init__(self, name: str, height: float, age_days: int,
                 growth: float, color: str) -> None:
        super().__init__(name, height, age_days, growth, color)
        self.seed = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seed}")

    def bloom(self) -> None:
        self.seed = 42
        super().bloom()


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
        self.stats.incr_shade_count()
        print(f"Tree {self.name} now produces a shade of {self.shade[0]}"
              f" long and {self.shade[1]}cm wide")


def display_plant_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    if isinstance(plant, Tree):
        plant.stats.display_stats_shade()
    else:
        plant.stats.display_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_a_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_a_year(400)}")
    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, 8, "rose")
    rose.show()
    display_plant_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.bloom()
    rose.grow()
    rose.show()
    display_plant_stats(rose)
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 10, 5.0)
    oak.show()
    display_plant_stats(oak)
    print("[asking the Oak to shade]")
    oak.produce_shade()
    display_plant_stats(oak)
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, 30, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.age(20)
    sunflower.grow()
    sunflower.bloom()
    sunflower.show()
    display_plant_stats(sunflower)
    print("\n=== Anonymous")
    anonymous = Plant.anonymous_plant()
    anonymous.show()
    display_plant_stats(anonymous)
