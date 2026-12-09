#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_finally_block.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2029/10/03 00:00:00 by                     #+#    #+#            #
#   Updated: 2026/12/01 10:19:21 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class GardenError(Exception):
    pass


class PlantError(GardenError):
    def __init__(self, plant_name: str) -> None:
        self.plant_name = plant_name
        super().__init__(f"Invalid plant name to water:{plant_name!r}")


def water_plant(plant_name: str) -> None:
    if (not plant_name[:1].isupper()):
        raise PlantError(plant_name)
    print(f"Watering {plant_name}: [OK]")


def test_watering_system(case: int) -> None:
    if (case == 0):
        print("\nTesting valid plants...")
        plants = ["Tomato", "Lettuce", "Carrots"]
    elif (case == -1):
        print("\nTesting invalid plants...")
        plants = ["Tomato", "lettuce"]
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    test_watering_system(0)
    test_watering_system(-1)
    print("\nCleanup always happens, even with errors!")
