#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_custom_errors.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2029/10/03 00:00:00 by                     #+#    #+#            #
#   Updated: 2026/11/30 14:26:53 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, state: str) -> None:
        self.name = name
        self.state = state


class GardenError(Exception):
    pass


class PlantError(GardenError):
    def __init__(self, plant: Plant) -> None:
        self.plant = plant
        super().__init__(f"The {plant.name} plant is wilting!")


class WaterError(GardenError):
    def __init__(self) -> None:
        super().__init__("Not Enough water in the tank!")


def test_custom_errors() -> None:
    print("\nTesting PlantError...")
    try:
        tomato = Plant("tomato", "wilting")
        if (tomato.state == "wilting"):
            raise PlantError(tomato)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print("\nTesting WaterError...")
    try:
        water: int = 0
        if (water <= 0):
            raise WaterError
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print("\nTesting catching all garden errors...")
    try:
        raise PlantError(tomato)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        raise WaterError
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    test_custom_errors()
