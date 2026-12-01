class GardenError(Exception):
    def __init__(self, msg: str) -> None:
        super().__init__(
            msg or "Error occured with the plant."
        )


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def water_plant(plant_name: str):
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(p1: str, p2: str, p3: str):
    print("Opening watering system")
    try:
        water_plant(p1)
        water_plant(p2)
        water_plant(p3)
    except PlantError as err:
        print(f"Caught PlantError: {err}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system\n")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...")
    test_watering_system("Tomato", "Lettuce", "Carrots")
    print("Testing invalid plants...")
    test_watering_system("Tomato", "lettuce", "Carrots")
    print("Cleanup always happens, even with errors!")
