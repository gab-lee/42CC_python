#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_garden_security.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/13 16:07:00 by gabrlee           #+#    #+#             #
#    Updated: 2026/11/29 10:04:58 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._days = 0
        if height < 0:
            print(f"{name.capitalize()}: Error, height can't be negative")
        else:
            self._height = float(height)
        if age < 0:
            print(f"{name.capitalize()}: Error, age can't be negative")
        else:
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
        print(f"Age updated: {age} days old")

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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("rose", 15, 10)
    print("Plant created: ", end="")
    rose.show()
    print("")
    rose.set_height(25)
    rose.set_age(30)
    print("")
    rose.set_height(-1)
    rose.set_age(-2)
    print("")
    print("Current state: ", end="")
    rose.show()
