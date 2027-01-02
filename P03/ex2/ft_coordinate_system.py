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

PROMPT = "Enter new coordinates as floats in format 'x,y,z': "


def get_player_pos() -> tuple[float, float, float] | None:
    while True:
        try:
            parts = input(PROMPT).split(",")
            x, y, z = parts
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        except ValueError:
            print("Invalid syntax")
            continue
        valid = True
        for part in parts:
            try:
                float(part)
            except ValueError as e:
                print(f"Error on parameter {part!r}: {e}")
                valid = False
                break
        if valid:
            return (float(x), float(y), float(z))


def get_dist_points(
    a: tuple[float, float, float], b: tuple[float, float, float]
) -> float:
    dx = a[0] - b[0]
    dy = a[1] - b[1]
    dz = a[2] - b[2]
    return round(math.sqrt(dx**2 + dy**2 + dz**2), 4)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")

    print("Get a first set of coordinates")
    coord_a = get_player_pos()
    if coord_a is not None:
        print(f"Got a first tuple: {coord_a}")
        print(f"It includes: X={coord_a[0]}, Y={coord_a[1]}, Z={coord_a[2]}")
        print("Distance to center: "
              f"{get_dist_points(coord_a, (0.0, 0.0, 0.0))}\n")
        print("Get a second set of coordinates")
        coord_b = get_player_pos()
        if coord_b is not None:
            print("Distance between the 2 sets of coordinates: "
                  f"{get_dist_points(coord_a, coord_b)}\n")
