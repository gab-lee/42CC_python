#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_plant_growth.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/10 18:02:52 by gabrlee           #+#    #+#             #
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


if __name__ == "__main__":
    days = 7
    growth = 0.8
    rose = Plant("Rose", 25.0, 30)
    h_0 = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(days):
        rose.grow(growth)
        rose.age(1)
        print(f"=== Day {day + 1} ===")
        rose.show()
    print(f"Growth this week: {round(rose.height - h_0, 1)}cm")
