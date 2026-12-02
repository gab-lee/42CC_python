#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_coordinate_system.py                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 10:23:02 by gabrlee             #+#    #+#            #
#   Updated: 2026/12/02 16:32:36 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import math


def get_player_pos():
    inputs = [0, 0]
    print("Get a first set of coordinates")
    while (not inputs[0]):
        try:
            coord_a: tuple = tuple(map(float, input(
                "Enter new coordinates as floats in format 'x,y,z': ").split(",")))
        except ValueError:
            print("Invalid syntax")
        else:
            inputs[0] = 1
            print(f"Got a first tuple: {coord_a}")
            print(f"It includes: X={coord_a[0]}, Y={coord_a[1]}, Z={coord_a[2]})")
            print(f"Distance to center: {get_dist_points(coord_a, (0, 0, 0))}\n")
    print("Get a second set of coordinates")
    while (not inputs[1]):
        try:
            coord_b: tuple = tuple(map(float, input(
                "Enter new coordinates as floats in format 'x,y,z': ").split(",")))
        except ValueError:
            print("Invalid syntax")
        else:
            inputs[1] = 1
            print(f"Got a first tuple: {coord_b}")
            print(f"It includes: X={coord_b[0]}, Y={coord_b[1]}, Z={coord_b[2]})")
            print(f"Distance between the 2 sets of coordinates: {get_dist_points(coord_a, coord_b)}\n")


def get_dist_points(a: tuple, b: tuple):
    pairs = tuple(a - b for a, b in zip(a, b))
    sum_of_squares = sum(map(lambda x: x**2, pairs))
    dist = round(math.sqrt(sum_of_squares), 4)
    return (dist)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    get_player_pos()
