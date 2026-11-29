#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_plant_types.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/10 13:59:38 by gabrlee           #+#    #+#             #
#    Updated: 2026/11/29 10:04:58 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._days = age

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height
        print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._days = age
        print(f"Age updated: {age}cm")

    def get_name(self) -> str:
        return (self._name)

    def get_height(self) -> float:
        return (round(self._height, 1))

    def get_age(self) -> int:
        return (self._days)

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {self.get_height()}cm, "
              f"{self.get_age()} days old")

    def grow(self, len: float) -> None:
        self._height += len

    def age(self, time: int) -> None:
        self._days += time


class Flower(Plant):
    def __init__(self, name: str, height_cm: float,
                 age_days: int, color: str) -> None:
        super().__init__(name, height_cm, age_days)
        self._color = color
        self._bloom = 0

    def bloom(self) -> None:
        self._bloom = 1
        print(f"[asking the {self.get_name()} to bloom]")

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self._bloom == 1):
            print(f" {self.get_name()} is blooming beautifully!")
        else:
            print(f" {self.get_name()} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height_cm: float,
                 age_days: int, trunk_diameter: float) -> None:
        super().__init__(name, height_cm, age_days)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"[asking the {self.get_name()} to produce shade]")
        print(f"Tree {self.get_name()} now produces a shade of "
              f"{self.get_height()}cm long and "
              f"{self._trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height_cm: float, age_days: int,
                 harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height_cm, age_days)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")

    def age(self, time: int) -> None:
        super().age(time)
        self._nutritional_value += time


if __name__ == "__main__":
    rose = Flower("rose", 25.0, 30, "red")
