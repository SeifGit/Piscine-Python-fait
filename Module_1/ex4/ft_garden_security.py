class Plant:

    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name = name
        self._height = round(height, 1)
        self._age_days = age_days
        print(f"Plant created : {self.name}: "
              f"{self._height}cm, {self._age_days} days old")

    def get_height(self) -> float:
        return self._height

    def get_age_days(self) -> int:
        return self._age_days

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

    def current_state(self):
        print(f"Current state: {self.name}: "
              f"{self._height}cm, {self._age_days} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 10.0, 20)
    print("\n", end='\r')
    rose.set_height(45.5)
    rose.set_age_days(130)
    print("\n", end='\r')
    rose.set_height(-3.1)
    rose.set_age_days(-30)
    print("\n", end='\r')
    rose.current_state()
