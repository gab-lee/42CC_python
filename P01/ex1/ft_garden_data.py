#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_garden_data.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/10 14:26:52 by gabrlee           #+#    #+#             #
#    Updated: 2026/11/29 10:04:58 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = float(height)
        self.age = age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: "
              f"{self.height}cm, {self.age} days old")


class Garden:
    def __init__(self) -> None:
        self.plants: list[Plant] = []

    def add(self, plant: Plant) -> None:
        self.plants.append(plant)

    def show(self) -> None:
        for plant in self.plants:
            plant.show()


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    g = Garden()
    g.add(Plant("rose", 25, 30))
    g.add(Plant("sunflower", 80, 45))
    g.add(Plant("cactus", 15, 120))
    g.show()
