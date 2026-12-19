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
    class _Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def get_stats(self) -> str:
            return (f"Stats: {self._grow} grow, "
                    f"{self._age} age, {self._show} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = float(height)
        self._days = age
        self._stats = Plant._Stats()

    def show_stats(self) -> None:
        print(self._stats.get_stats())

    @staticmethod
    def is_older_one_year(age: int) -> bool:
        if (age > 365):
            return (True)
        return (False)

    @classmethod
    def create_unknown_plant(cls) -> "Plant":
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
        print(f"Age updated: {age} days old")

    def get_name(self) -> str:
        return (self._name)

    def get_height(self) -> float:
        return (round(self._height, 1))

    def get_age(self) -> int:
        return (self._days)

    def show(self) -> None:
        self._stats.add_show()
        print(f"{self._name.capitalize()}: {self.get_height()}cm, "
              f"{self.get_age()} days old")

    def grow(self, len: float) -> None:
        self._height += len
        self._stats.add_grow()

    def age(self, time: int) -> None:
        self._days += time
        self._stats.add_age()


class Flower(Plant):
    def __init__(self, name: str, height_cm: float,
                 age_days: int, color: str) -> None:
        super().__init__(name, height_cm, age_days)
        self._color = color
        self._bloom = 0

    def bloom(self) -> None:
        self._bloom = 1

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self._bloom == 1):
            print(f" {self.get_name().capitalize()} is blooming beautifully!")
        else:
            print(f" {self.get_name().capitalize()} has not bloomed yet")


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def add_shade(self) -> None:
            self._shade += 1

        def get_stats(self) -> str:
            return super().get_stats() + f"\n {self._shade} shade"

    def __init__(self, name: str, height_cm: float,
                 age_days: int, trunk_diameter: float) -> None:
        super().__init__(name, height_cm, age_days)
        self._trunk_diameter = float(trunk_diameter)
        self._tree_stats = Tree._TreeStats()
        self._stats = self._tree_stats

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self.get_name().capitalize()} now produces a shade of "
              f"{self.get_height()}cm long and "
              f"{self._trunk_diameter}cm wide.")
        self._tree_stats.add_shade()


class Seed(Flower):
    def __init__(self, name: str, height_cm: float,
                 age_days: int, color: str, seed_count: int) -> None:
        super().__init__(name, height_cm, age_days, color)
        self._seed_count = seed_count
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = self._seed_count

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seeds}")


def display_stats(plant: Plant) -> None:
    plant.show_stats()


def test_garden_analytics() -> None:
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_one_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_one_year(400)}")
    print("\n=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print("\n=== Tree")
    oak = Tree("oak", 200, 365, 5)
    oak.show()
    print("[statistics for Oak]")
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("sunflower", 80, 45, "yellow", 42)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_stats(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.create_unknown_plant()
    unknown.show()
    print("[statistics for Unknown plant]")
    display_stats(unknown)


if __name__ == "__main__":
    print("=== Garden statistics ===")
    test_garden_analytics()
