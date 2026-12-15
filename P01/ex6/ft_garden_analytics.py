#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_garden_analytics.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/10 13:59:49 by gabrlee           #+#    #+#             #
#    Updated: 2026/11/29 10:04:58 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._days = age

    @staticmethod
    def isOlderOneYear(age: int) -> bool:
        if (age > 365):
            return (True)
        return (False)

    @classmethod
    def createUnknownPlant(cls) -> "Plant":
        return cls(name="unknown plant", height=0, age=0)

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


class Seed(Flower):
    def __init__(self, name: str, height_cm: float,
                 age_days: int, color: str) -> None:
        super().__init__(name, height_cm, age_days, color)


def test_garden_analytics() -> None:
    print("=== Check year-old")
    # print the two "Is 30/400 days more than a year? -> ..." lines
    # using your static method

    print("\n=== Flower")
    rose = Flower("rose", 15, 10)
    rose.show()
    print("[statistics for Rose]")
    # rose stats
    print("[asking the rose to grow and bloom]")
    # rose.grow(...), rose.bloom(), rose.show()
    print("[statistics for Rose]")
    # rose stats

    print("\n=== Tree")
    # create oak, oak.show()
    print("[statistics for Oak]")
    # oak stats
    print("[asking the oak to produce shade]")
    # oak.produce_shade()
    print("[statistics for Oak]")
    # oak stats

    print("\n=== Seed")
    # create sunflower, sunflower.show()
    print("[make sunflower grow, age and bloom]")
    # sunflower.grow(...), .age(...), .bloom(), .show()
    print("[statistics for Sunflower]")
    # sunflower stats

    print("\n=== Anonymous")
    # create the unknown plant (class method), show()
    print("[statistics for Unknown plant]")
    # unknown plant stats


if __name__ == "__main__":
    print("=== Garden statistics ===")
    test_garden_analytics()
