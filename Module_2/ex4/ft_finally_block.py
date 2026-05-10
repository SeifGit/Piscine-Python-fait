class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        self.message = message
        super().__init__(self.message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:

    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system() -> None:
    print("Testing valid plants")
    print("Opening watering system")
    try:
        plant_names = ["Tomato", "Lettuce", "Carrots"]
        for i in plant_names:
            water_plant(i)
    except PlantError as e:
        print(f"Caught {e.__class__.__name__}: {e}")
    finally:
        print("Closing watering system")

    print("\nTesting invalid plants")
    print("Opening watering system")
    try:
        plant_names_invalid = ["Tomato", "lettuce", "Carrots"]
        for i in plant_names_invalid:
            water_plant(i)
    except PlantError as e:
        print(f"Caught {e.__class__.__name__}: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    test_watering_system()
    print("\nCleanup always happens, even with errors!")
