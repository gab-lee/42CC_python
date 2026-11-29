#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_plant_factory.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/10 13:58:34 by gabrlee           #+#    #+#             #
#    Updated: 2026/11/29 10:04:58 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.days = age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: "
              f"{round(self.height, 1)}cm, {self.days} days old")

    def grow(self, len: float) -> None:
        self.height += len

    def age(self, time: int) -> None:
        self.days += time


class Garden:
    def __init__(self) -> None:
        self.plants: list[Plant] = []

    def add(self, plant: Plant) -> None:
        self.plants.append(plant)

    def show(self) -> None:
        for plant in self.plants:
            plant.show()


if __name__ == "__main__":
    g = Garden()
    g.add(Plant("rose", 25.0, 30))
    g.add(Plant("oak", 200.0, 365))
    g.add(Plant("cactus", 5.0, 90))
    g.add(Plant("sunflower", 80.0, 45))
    g.add(Plant("fern", 15.0, 1200))
    print("=== Plant Factory Output ===")
    g.show()
