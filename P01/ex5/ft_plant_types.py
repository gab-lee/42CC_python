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
        self._height = float(height)
        self._days = age

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name.capitalize()}: "
                  "Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = float(height)
        print(f"Height updated: {self._height}cm")

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name.capitalize()}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._days = age
        print(f"Age updated: {age} days")

    def get_name(self) -> str:
        return (self._name)

    def get_height(self) -> float:
        return (round(self._height, 1))

    def get_age(self) -> int:
        return (self._days)

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {self.get_height()}cm, "
              f"{self.get_age()} days old")

    def grow(self, amount: float) -> None:
        self._height += amount

    def age(self, time: int) -> None:
        self._days += time


class Flower(Plant):
    def __init__(self, name: str, height_cm: float,
                 age_days: int, color: str) -> None:
        super().__init__(name, height_cm, age_days)
        self._color = color
        self._blooming = False

    def bloom(self) -> None:
        self._blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self._blooming):
            print(f" {self.get_name().capitalize()} is blooming beautifully!")
        else:
            print(f" {self.get_name().capitalize()} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height_cm: float,
                 age_days: int, trunk_diameter: float) -> None:
        super().__init__(name, height_cm, age_days)
        self._trunk_diameter = float(trunk_diameter)

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self.get_name().capitalize()} now produces a shade of "
              f"{self.get_height()}cm long and "
              f"{self._trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height_cm: float, age_days: int,
                 harvest_season: str) -> None:
        super().__init__(name, height_cm, age_days)
        self._harvest_season = harvest_season
        self._nutritional_value = 0.0

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {int(self._nutritional_value)}")

    def age(self, time: int) -> None:
        super().age(time)
        self._nutritional_value += 0.5 * time

    def grow(self, amount: float) -> None:
        super().grow(amount)
        self._nutritional_value += 0.5


def test_specialised_plant_type() -> None:
    print("=== Flower")
    rose = Flower("rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow(2.1)
        tomato.age(1)
    tomato.show()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    test_specialised_plant_type()
