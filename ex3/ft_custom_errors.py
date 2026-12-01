class GardenError(Exception):
    def __init__(self, msg: str) -> None:
        super().__init__(
            msg or "Error occured with the plant."
        )


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def planterrortest(name: str, height: int) -> None:
    if height < 0:
        raise PlantError(f"The {name} plant is wilting!")
    else:
        return


def watererrortest(water: int) -> None:
    if water > 100:
        raise WaterError("Not enough water in the tank!")
    else:
        return


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    try:
        planterrortest("tomato", -1)
    except PlantError as err:
        print(f"Caught PlantError: {err}\n")
    print("Testing WaterError...")
    try:
        watererrortest(101)
    except WaterError as err:
        print(f"Caught WaterError: {err}\n")
    print("Testing catching all garden errors...")
    try:
        planterrortest("tomato", -1)
        watererrortest(101)
    except GardenError as err:
        print(f"Caught GardenError: {err}")
    try:
        watererrortest(101)
    except GardenError as err:
        print(f"Caught GardenError: {err}\n")
    print("all custom error types work correctly!")
